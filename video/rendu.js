// Rendu du film image par image (Playwright + ffmpeg).
//   node rendu.js images <film.html> <dossier> 1.5 12 40.2      → images fixes de contrôle
//   node rendu.js film   <film.html> <sortie.mp4> <musique.wav> → film complet, 1920x1080, 30 i/s
const { chromium } = require('playwright');
const { spawn, execFileSync } = require('child_process');
const fs = require('fs'), path = require('path');
const IPS = 30, FIN = 216 * .96, OUVRIERS = 4;

async function page(nav, html) {
  const p = await nav.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  p.on('pageerror', e => { console.error('ERREUR PAGE', e.message); process.exitCode = 1; });
  await p.goto('file://' + path.resolve(html));
  await p.evaluate(() => window.pret);
  return p;
}
const cliche = async (p, t) => {
  await p.evaluate(x => new Promise(r => { aller(x); requestAnimationFrame(() => r()); }), t);
  return p.screenshot({ type: 'jpeg', quality: 94 });
};

(async () => {
  const [mode, html, sortie, ...reste] = process.argv.slice(2);
  const nav = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  if (mode === 'images') {
    fs.mkdirSync(sortie, { recursive: true });
    const p = await page(nav, html);
    for (const t of reste.map(Number)) fs.writeFileSync(path.join(sortie, t.toFixed(2).padStart(6, '0') + '.jpg'), await cliche(p, t));
    return nav.close();
  }
  const total = Math.floor(FIN * IPS), part = Math.ceil(total / OUVRIERS), bouts = [];
  let faits = 0; const d0 = Date.now();
  await Promise.all(Array.from({ length: OUVRIERS }, async (_, k) => {
    const n = k === 0 ? nav : await chromium.launch({ args: ['--allow-file-access-from-files'] });
    const p = await page(n, html), f = `${sortie}.part${k}.mp4`; bouts[k] = f;
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', IPS, '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-g', '60', '-threads', '2', f], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let i = k * part; i < Math.min(total, (k + 1) * part); i++) {
      if (!ff.stdin.write(await cliche(p, i / IPS))) await new Promise(r => ff.stdin.once('drain', r));
      if (++faits % 300 === 0) console.log(`${faits}/${total} images, ${((Date.now() - d0) / 1000).toFixed(0)} s`);
    }
    ff.stdin.end();
    await new Promise((r, x) => ff.on('close', c => c ? x(new Error('ffmpeg ' + c)) : r()));
    if (k) await n.close();
  }));
  await nav.close();
  const liste = sortie + '.txt';
  fs.writeFileSync(liste, bouts.map(b => `file '${path.resolve(b)}'`).join('\n'));
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', liste, '-i', reste[0], '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-t', String(FIN), '-movflags', '+faststart', sortie], { stdio: 'inherit' });
  [...bouts, liste].forEach(b => fs.unlinkSync(b));
  console.log('terminé', sortie);
})().catch(e => { console.error(e); process.exit(1); });
