// Rendu du film image par image (Playwright + ffmpeg), 30 images par seconde ; la taille et la durée sont lues dans la page (horizontale ou verticale).
//   node rendu.js images <film.html> <dossier> 1.5 12 40.2      → images fixes de contrôle
//   node rendu.js film   <film.html> <sortie.mp4> <musique.wav> <dossier des morceaux> [« 30-34,150-156 » : secondes à refaire]
// Le film est rendu par morceaux de 4 s, gardés d'une fois sur l'autre : après une retouche, on ne refait que les secondes touchées.
// Flou de mouvement : 1 à 16 sous-images par image selon la vitesse à l'écran (obturateur ouvert une demi-image).
const { chromium } = require('playwright');
const { spawn, execFileSync } = require('child_process');
const fs = require('fs'), path = require('path');
const IPS = 30, OUVRIERS = 4, PAS = 120;

async function page(html) {
  const nav = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const [, width, height] = fs.readFileSync(html, 'utf8').match(/html,body\{width:(\d+)px;height:(\d+)px/).map(Number);
  const p = await nav.newPage({ viewport: { width, height }, deviceScaleFactor: 1 });
  p.on('pageerror', e => { console.error('ERREUR PAGE', e.message); process.exitCode = 1; });
  await p.goto('file://' + path.resolve(html));
  await p.evaluate(() => window.pret);
  return p;
}
const cliche = async (p, t) => {
  await p.evaluate(x => new Promise(r => { aller(x); requestAnimationFrame(() => r()); }), t);
  return p.screenshot({ type: 'jpeg', quality: 95 });
};
const encode = (f, SOUS) => spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', IPS * SOUS, '-c:v', 'mjpeg', '-i', '-',
  '-vf', `tmix=frames=${SOUS},select='eq(mod(n\\,${SOUS})\\,${SOUS - 1})',setpts=N/${IPS}/TB,scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int+bicubic,noise=c0s=2:c0f=t+u`, '-r', IPS,
  '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-maxrate', '28M', '-bufsize', '56M', '-pix_fmt', 'yuv420p', '-g', '60', '-threads', '2',
  '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', f], { stdio: ['pipe', 'inherit', 'inherit'] });

(async () => {
  const [mode, html, sortie, ...reste] = process.argv.slice(2);
  if (mode === 'images') {
    fs.mkdirSync(sortie, { recursive: true });
    const p = await page(html);
    for (const t of reste.map(Number)) fs.writeFileSync(path.join(sortie, t.toFixed(2).padStart(6, '0') + '.jpg'), await cliche(p, t));
    return p.context().browser().close();
  }
  const [musique, dossier, refaire = ''] = reste, d0 = Date.now();
  fs.mkdirSync(dossier, { recursive: true });
  const p0 = await page(html), TOTAL = Math.floor(await p0.evaluate(() => DUREE) * IPS + 1e-6);
  await p0.context().browser().close();
  const plages = refaire.split(',').filter(Boolean).map(r => r.split('-').map(x => x * IPS));
  const morceaux = Array.from({ length: Math.ceil(TOTAL / PAS) }, (_, n) => ({ a: n * PAS, b: Math.min(TOTAL, (n + 1) * PAS), f: path.join(path.resolve(dossier), `m${String(n).padStart(3, '0')}.mp4`) }));
  const file = morceaux.filter(m => !fs.existsSync(m.f) || plages.some(([a, b]) => m.a < b && m.b > a)), prevus = file.length;
  let vues = 0, clich = 0;
  await Promise.all(Array.from({ length: Math.min(OUVRIERS, prevus) }, async () => {
    const p = await page(html);
    for (let m; (m = file.shift());) {
      const ks = await p.evaluate(([a, b, ips]) => { const r = []; for (let i = a; i < b; i++) r.push(sousImages(i / ips, .5 / ips)); return r; }, [m.a, m.b, IPS]);
      const tmp = m.f.replace('.mp4', '.tmp.mp4'), SOUS = Math.max(8, ...ks), ff = encode(tmp, SOUS);
      for (let i = m.a; i < m.b; i++) for (let j = 0, k = ks[i - m.a]; j < k; j++) {
        const im = await cliche(p, (i + .5 * j / k) / IPS); clich++;
        for (let q = 0; q < SOUS / k; q++) if (!ff.stdin.write(im)) await new Promise(r => ff.stdin.once('drain', r));
      }
      ff.stdin.end();
      await new Promise((r, x) => ff.on('close', c => c ? x(new Error('ffmpeg ' + c)) : r()));
      fs.renameSync(tmp, m.f);
      console.log(`morceau ${++vues}/${prevus} · ${clich} clichés · ${((Date.now() - d0) / 1000).toFixed(0)} s`);
    }
    await p.context().browser().close();
  }));
  const liste = path.join(dossier, 'liste.txt');
  fs.writeFileSync(liste, morceaux.map(m => `file '${m.f}'`).join('\n'));
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', liste, '-i', musique, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-t', String(TOTAL / IPS), '-movflags', '+faststart', sortie], { stdio: 'inherit' });
  console.log('terminé', sortie, `${((Date.now() - d0) / 1000).toFixed(0)} s`);
})().catch(e => { console.error(e); process.exit(1); });
