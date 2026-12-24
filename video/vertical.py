"""Recompose le film horizontal (film.html, 1920x1080) en version verticale pour téléphone (1080x1920).
   python3 vertical.py   → écrit film_vertical.html à côté de film.html
Mêmes scènes et mêmes textes : la mise en page change, et le film respire davantage (voir « pauses de lecture » à la fin).
Chaque remplacement doit être trouvé exactement le nombre de fois prévu, sinon le script s'arrête."""
import json, re, pathlib, sys
ici = pathlib.Path(__file__).parent
src = (ici / 'film.html').read_text(encoding='utf-8')
morceaux = re.split(r'(?=/\* ={20,})', src)
fautes = []

def bloc(debut):
    for i, m in enumerate(morceaux):
        if debut in m.split('\n', 1)[0]: return i
    raise SystemExit('bloc introuvable : ' + debut)

def r(nom, *paires):
    i = 0 if nom is None else bloc(nom)
    for p in paires:
        a, b, n = (*p, 1)[:3]
        c = morceaux[i].count(a)
        if c != n: fautes.append(f'{nom} : {c} fois au lieu de {n} : {a[:110]}')
        morceaux[i] = morceaux[i].replace(a, b)

def entre(nom, a, b, neuf):
    i = bloc(nom); m = morceaux[i]; x, y = m.find(a), m.find(b)
    if x < 0 or y < x: fautes.append(f'{nom} : bornes introuvables {a[:60]}'); return
    morceaux[i] = m[:x] + neuf + m[y:]

# ---------------------------------------------------------------- outils communs
r(None,
  ('html,body{width:1920px;height:1080px;', 'html,body{width:1080px;height:1920px;'),
  ('const {x=960,y=540,n=10', 'const {x=540,y=960,n=10'),
  ("transformOrigin:'50% 50% -960px'", "transformOrigin:'50% 50% -540px'"),
  ('left:${i*240}px;right:auto;width:241px', 'left:${i*135}px;right:auto;width:136px'),
  ('<div class="a d3" style="left:960px;top:540px;width:0;height:0"></div></div>`,p),q=w.firstElementChild,l=[];', '<div class="a d3" style="left:540px;top:960px;width:0;height:0"></div></div>`,p),q=w.firstElementChild,l=[];'),
  ('width:${cols*550}px;height:1080px;perspective:1700px', 'width:${cols*550}px;height:1920px;perspective:1700px'),
  ('Array.from({length:7},(_,i)=>MUR[(c*5+i)%MUR.length])', 'Array.from({length:10},(_,i)=>MUR[(c*5+i)%MUR.length])'),
  ('for(let r=0;r<5;r++)for(let c=0;c<C;c++)', 'for(let r=0;r<7;r++)for(let c=0;c<C;c++)'),
  ('(r-2)*368', '(r-3)*368'),
  ('x:c?-20:1940,y:760+g()*200,vx:(c?1:-1)*(350+g()*1150),vy:-(700+g()*1000)', 'x:c?-20:1100,y:1240+g()*320,vx:(c?1:-1)*(200+g()*760),vy:-(900+g()*1500)'),
  ('cf.clearRect(0,0,1920,1080)', 'cf.clearRect(0,0,1080,1920)'),
  ('if(y>1120)continue', 'if(y>1960)continue'),
  ('/* ---------- cercles de la JCI ---------- */', '''/* panoramique : une photo large glisse dans le cadre vertical, pour que tout le monde soit vu */
function glisse(s,t,dur,p0,p1){const e=$('img',$(s));e.style.cssText+=';inset:0 auto 0 0;width:auto;height:100%;max-width:none;object-fit:fill;transform-origin:0 50%;will-change:transform';
  borne(t-.2,t+dur,u=>{const k=lim((u-t)/dur),p=p0+(p1-p0)*(.35*k+.65*doux(k));e.style.transform=`translateX(calc(${(-100*p).toFixed(4)}% + ${(1080*p).toFixed(3)}px))`})}
function pano(s,t,dur,p0,p1,x=50,y=50){vif(t,t+1.05);
  tl.fromTo(s,{clipPath:`circle(0px at ${x}% ${y}%)`},{clipPath:`circle(2250px at ${x}% ${y}%)`,duration:1,ease:'power3.inOut'},t);glisse(s,t,dur,p0,p1)}
const haut=(id,n,h,m=80)=>`<div class="f" id="${id}" style="background:${N}"><div class="a" style="left:0;top:0;width:1080px;height:${h}px;overflow:hidden;-webkit-mask:linear-gradient(#000 ${m}%,transparent)"><img src="ph/${n}.jpg"></div></div>`;
/* ---------- cercles de la JCI ---------- */'''))
# ---------------------------------------------------------------- 0 ouverture
r('0 · OUVERTURE',
  ('left:930px;top:510px', 'left:510px;top:930px', 2),
  ('left:640px;top:212px;width:640px', 'left:200px;top:400px;width:680px'),
  ('left:0;width:1920px;top:640px;text-align:center;font-size:150px">Mandat <span class="j">2026</span>', 'left:0;width:1080px;top:868px;text-align:center;font-size:190px">Mandat<br><span class="j" style="font-size:1.75em;line-height:.92">2026</span>'),
  ('left:0;width:1920px;top:838px;text-align:center;font-size:50px', 'left:0;width:1080px;top:1420px;text-align:center;font-size:56px'),
  ('left:960px;top:540px;width:0;height:0', 'left:540px;top:960px;width:0;height:0'),
  ('x:Math.cos(a)*k*1.35,y:Math.sin(a)*k*.9', 'x:Math.cos(a)*k*.86,y:Math.sin(a)*k*1.4'))
# ---------------------------------------------------------------- 1 la JCI
r('1 · LA JEUNE CHAMBRE',
  ('id="gl" width="1920" height="1080"', 'id="gl" width="1080" height="1920"'),
  ('id="tgk" style="left:114px;top:235px"', 'id="tgk" style="left:82px;top:200px"'),
  ('left:110px;top:295px;width:780px;font-size:104px', 'left:76px;top:262px;width:960px;font-size:108px'),
  ('left:116px;top:650px;width:700px;font-size:44px', 'left:82px;top:560px;width:960px;font-size:58px'),
  ('left:110px;top:${320+i*205}px;font-size:140px', 'left:76px;top:${270+i*160}px;font-size:136px'),
  ('left:566px;top:${320+i*205}px;width:300px;height:150px', 'left:528px;top:${270+i*160}px;width:530px;height:142px'),
  ('style="font-size:40px;line-height:1.22"', 'style="font-size:44px;line-height:1.2"'),
  ('left:0;width:1920px;top:850px;text-align:center;font-size:96px', 'left:0;width:1080px;top:1420px;text-align:center;font-size:132px'),
  ('Au Mali, sur un campus…', 'Au Mali,<br>sur un campus…'), ('Se former pour créer un', 'Se former pour créer<br>un'), ('les débuts, à Saint-Louis', 'les débuts, à<br>Saint-Louis'),
  ('{x:72,y:52,cols:[J,B]}', '{x:50,y:66,cols:[J,B]}'),
  ('{x:1430,y:560,r0:464,g:36,w:18,', '{x:540,y:1290,r0:450,g:32,w:17,'),
  ('x=mx(1430,960,u),y=mx(560,500,u)', 'x=540,y=mx(1290,880,u)'),
  ('c.clearRect(0,0,1920,1080)', 'c.clearRect(0,0,1080,1920)'))
# ---------------------------------------------------------------- 1 bis naissance
r('1 bis · NAISSANCE',
  ('left:0;top:0;width:1130px;height:1080px;background:linear-gradient(90deg,${B} 78%,rgba(0,153,217,0))', 'inset:0;background:linear-gradient(180deg,rgba(0,153,217,0) 30%,${B} 47%)'),
  ('left:106px;top:104px;font-size:146px', 'left:76px;top:930px;font-size:166px'),
  ('left:110px;top:290px;width:900px;font-size:88px', 'left:80px;top:1124px;width:960px;font-size:98px'),
  ('left:100px;top:606px;font-size:236px', 'left:68px;top:1452px;font-size:240px'),
  ('left:434px;top:652px;width:560px;font-size:72px', 'left:410px;top:1500px;width:640px;font-size:78px'),
  ('left:112px;top:896px;font-size:45px', 'left:82px;top:1744px;font-size:51px'),
  ('{x:930,cols:3,rz:-8,rx:14}', '{x:-250,cols:3,rz:-8,rx:14}'))
# ---------------------------------------------------------------- 1 ter anciens présidents
r('1 ter · LES ANCIENS',
  ('left:0;width:1920px;top:76px;text-align:center;font-size:96px', 'left:0;width:1080px;top:150px;text-align:center;font-size:106px'),
  ('left:${70+i*930}px;top:290px;width:420px;height:640px', 'left:${i?576:44}px;top:${356+i*750}px;width:450px;height:680px'),
  ('left:${100+i*930}px;top:260px;width:420px;height:640px', 'left:${i?546:76}px;top:${322+i*750}px;width:450px;height:680px'),
  ('left:${556+i*930}px;top:330px;font-size:150px', 'left:${i?66:572}px;top:${430+i*730}px;font-size:172px'),
  ('left:${562+i*930}px;top:512px;font-size:30px', 'left:${i?74:580}px;top:${640+i*730}px;font-size:32px'),
  ('left:${560+i*930}px;top:572px;width:390px;font-size:60px;line-height:1.08', 'left:${i?72:578}px;top:${700+i*722}px;width:450px;font-size:68px;line-height:${i?1.2:1.08}'),
  ('left:${562+i*930}px;top:${i?790:730}px;width:370px;font-size:36px', 'left:${i?74:580}px;top:${i?1694:806}px;width:440px;font-size:44px'))
# ---------------------------------------------------------------- 2 président 2026
r('2 · PRÉSIDENT 2026',
  ('box(130,170,740,740)', 'box(150,230,780,780)'),
  ('left:1054px;top:190px', 'left:0;width:1080px;text-align:center;top:1160px'),
  ('left:1048px;top:245px;width:820px;font-size:138px', 'left:0;top:1220px;width:1080px;text-align:center;font-size:166px'),
  ('left:1056px;top:568px;width:150px', 'left:450px;top:1590px;width:180px'),
  ('left:1054px;top:620px;width:780px;font-size:50px', 'left:90px;top:1632px;width:900px;text-align:center;font-size:54px'),
  ('{x:26,y:50,cols:[J,B]}', '{x:50,y:32,cols:[J,B]}'),
  ('{x:500,y:540,r0:398,', '{x:540,y:620,r0:420,'),
  ("{scaleX:0,transformOrigin:'0 50%'}", "{scaleX:0,transformOrigin:'50% 50%'}"))
# ---------------------------------------------------------------- 3 un sourire = un espoir
r('3 · 1 SOURIRE',
  ('left:0;width:1920px;top:180px', 'left:0;width:1080px;top:430px'),
  ('right:1120px;top:425px;font-size:176px;white-space:nowrap', 'left:0;width:1080px;text-align:center;top:620px;font-size:210px;white-space:nowrap'),
  ('left:1120px;top:425px;font-size:176px;white-space:nowrap', 'left:0;width:1080px;text-align:center;top:1070px;font-size:210px;white-space:nowrap'),
  ('left:890px;top:450px;width:140px', 'left:470px;top:880px;width:140px'),
  ('width="1920" height="1080"><path id="sr" d="M640 600 Q960 960 1280 600"', 'width="1080" height="1920"><path id="sr" d="M220 1030 Q540 1390 860 1030"'),
  ("${img('aid2','','50% 42%','f','f3d')}", "${haut('f3d','aid2',1330)}"),
  ('left:110px;top:716px', 'left:76px;top:1290px'),
  ('left:110px;top:775px;width:1560px;font-size:86px">Des étudiants restés au campus,<br>loin de leur famille.', 'left:72px;top:1356px;width:970px;font-size:98px">Des étudiants restés<br>au campus, loin<br>de leur famille.'),
  ('left:110px;top:790px;width:1700px;font-size:112px', 'left:72px;top:1390px;width:970px;font-size:116px'),
  ('left:110px;top:842px;width:1700px;font-size:104px', 'left:72px;top:1400px;width:980px;font-size:116px'),
  ('left:116px;top:960px;font-size:42px">Repas de fraternité, avec le CENOU · campus universitaire de Kabala', 'left:80px;top:1548px;width:920px;font-size:50px">Repas de fraternité, avec le CENOU,<br>au campus universitaire de Kabala'),
  ("'#t3a',{x:-1000", "'#t3a',{x:-1100"), ("'#t3b',{x:1000", "'#t3b',{x:1100"),
  ("plein('#f3a',26,3.6,50,55);plein('#f3b',28.6,3.6,30,50,[1.02,1.14]);plein('#f3c',31.4,3.8,70,50);plein('#f3d',34.6,6.6,50,40,[1.12,1.0]);", "pano('#f3a',26,3.4,.03,.52,50,55);pano('#f3b',28.6,3.6,.74,.26,30,50);pano('#f3c',31.4,3.9,.3,.74,70,50);pano('#f3d',34.6,6.9,.03,.97,50,36);"))
# ---------------------------------------------------------------- 4 safe plus
r('4 · SAFE PLUS',
  ('id="rt" width="1920" height="1080"', 'id="rt" width="1080" height="1920"'),
  ('900,585 1020,585 2150,1080 -230,1080', '480,1080 600,1080 1290,1920 -210,1920'),
  ('900,585 893,585 -290,1080 -190,1080', '480,1080 473,1080 -290,1920 -180,1920'),
  ('1020,585 1027,585 2210,1080 2110,1080', '600,1080 607,1080 1370,1920 1260,1920'),
  ('y=z=>585+495/z,w=z=>17/z', 'y=z=>1080+840/z,w=z=>19/z'),
  ('${960-w(z0)},${y(z0)} ${960+w(z0)},${y(z0)} ${960+w(z1)},${y(z1)} ${960-w(z1)},${y(z1)}', '${540-w(z0)},${y(z0)} ${540+w(z0)},${y(z0)} ${540+w(z1)},${y(z1)} ${540-w(z1)},${y(z1)}'),
  ('left:0;width:1920px;top:150px;text-align:center;font-size:250px;white-space:nowrap">SAFE PLUS', 'left:0;width:1080px;top:210px;text-align:center;font-size:318px;line-height:1;white-space:nowrap">SAFE<br>PLUS'),
  ('left:1590px;top:120px;width:130px', 'left:922px;top:150px;width:120px'),
  ('left:0;width:1920px;top:452px;text-align:center;font-size:54px', 'left:0;width:1080px;top:916px;text-align:center;font-size:62px'),
  ('left:0;width:1920px;top:120px;text-align:center">Au Mali en 2025, selon le gouvernement', 'left:0;width:1080px;top:180px;text-align:center">Au Mali en 2025,<br>selon le gouvernement'),
  ('left:140px;width:800px;top:210px;text-align:center;font-size:210px', 'left:0;width:1080px;top:296px;text-align:center;font-size:280px'),
  ('left:140px;width:800px;top:452px;text-align:center;font-size:52px', 'left:0;width:1080px;top:590px;text-align:center;font-size:62px'),
  ('left:980px;width:800px;top:210px;text-align:center;font-size:210px', 'left:0;width:1080px;top:690px;text-align:center;font-size:280px'),
  ('left:980px;width:800px;top:452px;text-align:center;font-size:52px', 'left:0;width:1080px;top:984px;text-align:center;font-size:62px'),
  ('left:0;width:1920px;top:110px;text-align:center">Nous avons', 'left:0;width:1080px;top:190px;text-align:center">Nous avons'),
  ("${i%2?'left:990px':'left:180px'};top:${220+(i>>1)*150}px;width:750px;", "left:80px;top:${290+i*168}px;width:920px;height:138px;border-radius:70px;font-size:54px;padding-left:36px;"),
  ("box(88,84,752,912)+'border:8px solid #fff;','50% 50%'", "box(64,130,952,870)+'border:8px solid #fff;','50% 88%'"),
  ('box(880,84,520,410)', 'box(64,1024,520,350)'),
  ('box(1420,84,412,410)', 'box(610,1024,406,350)'),
  ('left:886px;top:521px;font-size:42px', 'left:72px;top:1406px;font-size:44px'),
  ('left:874px;top:568px;font-size:290px', 'left:56px;top:1450px;font-size:290px'),
  ('left:1262px;top:598px;width:570px;font-size:66px', 'left:446px;top:1484px;width:590px;font-size:68px'),
  ('box(880,880,952,116)', 'box(64,1762,952,116)'))
# ---------------------------------------------------------------- 5 le socle : la pyramide devient une tour
r('5 · LE SOCLE',
  ("const bl=[['f_reseau_a','f_semin','f_presenter','f_business_a'],['doni_groupe','coach_groupe','f_modules_a','f_canva','f_secours','fll_groupe'],['*admin','f_cisse','*digital','f_ba','*emotion','f_yattara','*leader','f_diop']],LB=196,HB=126,PB=176;",
   "const bl=[['f_semin'],['f_reseau_a','f_presenter'],['f_business_a','doni_groupe','coach_groupe'],['f_modules_a','f_canva','f_secours','fll_groupe'],['*admin','f_cisse','*digital','f_ba'],['*emotion','f_yattara','*leader','f_diop']],LB=226,HB=145,PB=196;"),
  ('[2,1,0].forEach(l=>', '[5,4,3,2,1,0].forEach(l=>'), ('en=l===2', 'en=l>3'), ('y:-(2-l)*(HB+5)', 'y:-(5-l)*(HB+5)'),
  ('od=[3,0,6,1,5,7,2,4, 9,12,8,11,13,10, 15,14,17,16]', 'od=[1,3,0,2, 5,7,4,6, 9,11,8,10, 13,12,14, 16,15, 17]'),
  ('perspective-origin:50% 26%', 'perspective-origin:50% 52%'),
  ('left:960px;top:996px;width:0;height:0', 'left:540px;top:1770px;width:0;height:0'),
  ('left:0;width:1920px;top:66px;text-align:center;font-size:112px', 'left:0;width:1080px;top:140px;text-align:center;font-size:124px'),
  ('left:0;width:1920px;top:172px;text-align:center;font-size:226px', 'left:0;width:1080px;top:258px;text-align:center;font-size:186px'),
  ('left:0;width:1920px;top:456px;text-align:center;font-size:56px;font-weight:700"><span class="j">18 formations :</span> 10 en', 'left:0;width:1080px;top:506px;text-align:center;font-size:60px;font-weight:700"><span class="j">18 formations :</span><br>10 en'),
  ('{x:960,y:1036,r0:300,', '{x:540,y:1420,r0:300,'), ('let y=-1350*(1-u*u)', 'let y=-1950*(1-u*u)'))
# ---------------------------------------------------------------- 5 bis présentiel : une hélice verticale
r('5 bis · SIX FORMATIONS',
  ('tx=q=>q[0]>1110&&q[0]<1880&&q[1]>110&&q[1]<650,nd=Array.from({length:40},()=>[60+gn()*1800,50+gn()*980])', 'tx=q=>q[0]<900&&q[1]>962&&q[1]<1196||q[0]<790&&q[1]>1180||q[0]<430&&q[1]<990,nd=Array.from({length:90},()=>[60+gn()*980,884+gn()*460])'),
  ('.slice(0,24),ln=[]', '.slice(0,26),ln=[]'), ('<430&&![.2', '<250&&![.2'),
  ('translateY(${-820*i}px) rotateY(${64*i}deg) translateZ(1900px)', 'translateY(${-1350*i}px) rotateY(${64*i}deg) translateZ(1500px)'),
  ('translateZ(${-1900-900*u+14*lim(d,0,3)}px)', 'translateZ(${-1500-760*u+12*lim(d,0,3)}px)'), ('translateY(${820*p}px)', 'translateY(${1350*p}px)'),
  ('{x:960,y:540,r0:560,', '{x:540,y:960,r0:560,'),
  ("tl.fromTo('#fo5m'+i,{x:-1000}", "tl.fromTo('#fo5m'+i,{x:-1120}"),
  ('Array.from({length:22},(_,i)=>el(`<i class="a" style="left:${i*30}px;', 'Array.from({length:32},(_,i)=>el(`<i class="a" style="left:${i*30}px;'),
  ('(18+126*Math.abs(', '(22+190*Math.abs('))
entre('5 bis · SIX FORMATIONS', ' const st=[', " const s=scene('presentiel'", ''' const st=[
 // 1er février
 `<svg class="a" id="fnet" viewBox="0 0 1080 1920" style="inset:0;width:1080px;height:1920px">${ln.map(q=>`<path d="M${q[0].map(Math.round)}L${q[1].map(Math.round)}" stroke="#fff" stroke-width="4" opacity=".2" pathLength="1" stroke-dasharray="1 1"/>`).join('')}${nd.map((q,i)=>`<circle cx="${Math.round(q[0])}" cy="${Math.round(q[1])}" r="13" fill="${[T,J,B][i%3]}" opacity=".75"/>`).join('')}</svg>
  ${img('f_reseau_a',box(64,130,952,720)+cad,'50% 60%','c','fo0a')}${img('f_reseau_b',box(64,1376,952,440)+cad,'50% 62%','c','fo0b')}
  ${date(0,68,892,'1<span style="font-size:.62em;vertical-align:.45em">er</span> février')}${titre(0,64,984,980,94,'Développer son réseau relationnel')}${par(0,68,1210,'Ahmedou AG MOHAMED')}`,
 // 11 avril
 `${date(1,68,130,'11 avril')}${titre(1,64,226,980,94,'Séminaire de partage d’expérience')}${img('f_semin',box(64,450,952,620)+cad,'50% 55%','c','fo1a')}
  ${[[J,'Le commissaire<br>aux comptes','Asmaou CAMARA','','<path d="M14 8h28l12 12v40H14z"/><path d="M42 8v12h12M24 32h20M24 43h9"/><path d="M38 46l5 5 10-12"/>'],[T,'Protocole<br>et préséance','Cheick Tidiane COULIBALY','Deputy Président National','<path d="M34 8v52M20 60h28"/><path d="M12 20h44"/><path d="M12 20L4 40h16zM56 20l-8 20h16z"/>']].map((q,i)=>`<div class="a" id="fo1m${i}" style="left:64px;top:${1104+i*350}px;width:952px;height:322px;border-radius:32px;background:${q[0]};color:${N}"><div class="a" style="left:44px;top:46px">${ico(q[4])}</div><div class="a h" style="left:184px;top:36px;font-size:62px;line-height:1.06;white-space:nowrap">${q[1]}</div><div class="a" style="left:186px;top:${q[3]?186:200}px;font-weight:800;font-size:49px;letter-spacing:-.02em;white-space:nowrap">${q[2]}</div><div class="a" style="left:186px;top:248px;font-weight:700;font-size:37px;white-space:nowrap">${q[3]}</div></div>`).join('')}`,
 // 16 mai
 `${img('f_presenter',box(64,130,952,750)+cad,'50% 50%','c','fo2a')}
  ${date(2,68,930,'16 mai')}${titre(2,62,1026,980,144,'JCI Presenter')}<div class="a h te" id="fo2s" style="left:68px;top:1196px;font-size:64px;white-space:nowrap">Oser prendre la parole</div>${par(2,68,1320,'Abdoulaye NIANGALY')}<div class="a" id="feq" style="left:68px;top:1560px;width:960px;height:230px"></div>`,
 // 23 mai
 `<svg class="a" viewBox="0 0 1080 1920" style="inset:0;width:1080px;height:1920px">${[0,1,2,3,4,5,6,7].map(i=>`<rect class="fba" x="${10+i*134}" y="${1560-i*190}" width="112" height="${460+i*190}" rx="14" fill="#fff" opacity=".07"/>`).join('')}</svg>
  ${date(3,68,130,'23 mai')}${titre(3,62,226,980,104,'Transformer une idée en business')}
  ${img('f_business_a',box(64,470,952,720)+cad,'50% 62%','c','fo3a')}<div class="a h j" id="fo3s" style="left:66px;top:1220px;font-size:57px;white-space:nowrap">Les clés d’un business plan réussi</div>${par(3,68,1318,'Yaya DIARRASSOUBA')}${img('f_business_b',box(64,1468,952,370)+cad,'50% 17%','c','fo3b')}`,
 // 21 juin
 `${img('coach_1',box(64,130,952,664)+cad,'50% 0%','c','fo4a')}${img('coach_2',box(64,818,464,300)+cad,'50% 70%','c','fo4b')}${img('coach_groupe',box(552,818,464,300)+cad,'50% 38%','c','fo4c')}
  ${date(4,68,1160,'21 juin · Coaching')}${titre(4,62,1254,980,102,'Art oratoire, débat, maîtrise de cérémonie')}${par(4,68,1596,'Abdoulaye DIOP','Vice-Président National')}`,
 // 19 juillet
 `${date(5,68,130,'19 juillet')}${titre(5,62,224,980,128,'Les 3 modules<br>de base')}
  ${['Connaissance du mouvement','Procédure parlementaire','Planification et gestion de projet'].map((m,i)=>`<div class="a" id="fo5m${i}" style="left:64px;top:${522+i*124}px;width:952px;height:106px;border-radius:53px;background:${[J,T,B][i]};color:${N};font-weight:800;font-size:47px;letter-spacing:-.02em;line-height:101px;padding-left:132px;white-space:nowrap"><i class="a" style="left:11px;top:11px;width:84px;height:84px;border-radius:50%;background:${N};color:#fff;font-style:normal;text-align:center;line-height:81px;font-size:50px">${i+1}</i>${m}</div>`).join('')}
  ${par(5,68,916,'Youssouf BONCOUNGOU')}${img('f_modules_a',box(64,1066,952,470)+cad,'50% 74%','c','fo5a')}${img('f_modules_b',box(64,1562,390,280)+cad,'50% 30%','c','fo5b')}${img('form2',box(480,1562,536,280)+cad,'50% 56%','c','fo5c')}`];
''')
# ---------------------------------------------------------------- 5 ter canva
r('5 bis · FORMATION CANVA',
  ('left:-240px;top:640px;width:760px', 'left:-330px;top:1330px;width:760px'),
  ('left:104px;top:236px', 'left:72px;top:170px'),
  ('left:98px;top:296px;width:680px;font-size:126px', 'left:64px;top:230px;width:980px;font-size:156px'),
  ('left:104px;top:590px;width:660px;font-size:47px', 'left:72px;top:574px;width:960px;font-size:53px'),
  ('left:104px;top:762px;width:600px;font-size:38px', 'left:72px;top:736px;width:960px;font-size:41px'),
  ('<div class="a d3" id="cw" style="left:800px;top:100px;width:1040px;height:880px">', '<div class="a" style="left:32px;top:900px;width:0;height:0;transform:scale(.977);transform-origin:0 0"><div class="a d3" id="cw" style="left:0;top:0;width:1040px;height:880px">'),
  ('  </div>`,{bg:`linear-gradient(120deg,${M},${N} 85%)`,x:78,y:46', '  </div></div>`,{bg:`linear-gradient(160deg,${M},${N} 85%)`,x:50,y:64'))
# ---------------------------------------------------------------- 5 quater en ligne
r('5 quater · HUIT FORMATIONS',
  ('left:66px;top:66px;width:44px;height:44px', 'left:66px;top:92px;width:48px;height:48px'),
  ('left:134px;top:38px;font-size:84px', 'left:138px;top:58px;font-size:96px'),
  ('right:64px;top:44px;height:84px;padding:0 40px;border-radius:42px', 'left:64px;top:174px;height:74px;padding:0 34px;border-radius:37px'),
  ('font-size:44px;line-height:81px', 'font-size:41px;line-height:71px'),
  ('`<div class="a d3" id="lt${j}" style="left:${64+j*908}px;top:160px;width:884px;height:800px">${se.map', '`<div class="a d3" style="left:129px;top:${264+j*764}px;width:884px;height:800px;transform:scale(.93);transform-origin:0 0"><div class="a d3" id="lt${j}" style="left:0;top:0;width:884px;height:800px">${se.map'),
  ("</div></div></div></div>`}).join('')}</div>`).join('')}</div></div>", "</div></div></div></div>`}).join('')}</div></div>`).join('')}</div></div>"),
  ('left:${64+i*908}px;top:980px;width:884px;height:80px', 'left:98px;top:1800px;width:884px;height:80px'),
  ('{x:960,y:560,r0:420,', '{x:540,y:960,r0:420,'),
  ("tl.fromTo('#lb',{x:800}", "tl.fromTo('#lb',{x:-800}"),
  ("[0,1].forEach(i=>tl.fromTo('#lp'+i,{y:140},{y:0,duration:.8,ease:'expo.out'},94.3+i*.15));", "tl.fromTo('#lp0',{y:170},{y:0,duration:.8,ease:'expo.out'},94.3);tl.to('#lp0',{y:170,duration:.4,ease:'power3.in'},99.3);tl.fromTo('#lp1',{y:170},{y:0,duration:.8,ease:'expo.out'},99.75);"))
# ---------------------------------------------------------------- 6 doni blon
r('6 · ACADÉMIE DONI BLON',
  ('box(1270,120,560,840)', 'box(130,830,820,960)'),
  ('left:114px;top:210px', 'left:76px;top:180px'),
  ('left:110px;top:275px;font-size:130px', 'left:70px;top:242px;font-size:156px'),
  ('left:104px;top:405px;font-size:234px', 'left:64px;top:392px;font-size:224px'),
  ('left:116px;top:710px;width:1000px;font-size:62px', 'left:78px;top:650px;width:940px;font-size:60px'),
  ('box(100,96,1200,790)', 'box(64,130,952,660)'),
  ('left:1344px;top:92px;font-size:220px', 'left:54px;top:818px;font-size:256px'),
  ('left:1352px;top:322px;width:520px;font-size:46px', 'left:560px;top:850px;width:480px;font-size:51px'),
  ('left:1352px;top:${484+i*83}px;height:70px;padding:0 32px 0 74px;border-radius:40px;', 'left:${64+i*92}px;top:${1114+i*118}px;height:98px;padding:0 50px 0 108px;border-radius:50px;'),
  ('font-size:39px;line-height:66px', 'font-size:58px;line-height:92px'),
  ('left:23px;top:13px;width:35px', 'left:34px;top:18px;width:48px'),
  ('left:1346px;top:${120+i*245}px;font-size:200px', 'left:66px;top:${986+i*236}px;font-size:226px'),
  ('left:1492px;top:${176+i*245}px;width:380px;font-size:44px', 'left:240px;top:${1066+i*236}px;width:800px;font-size:54px'),
  ('box(100,96,1180,430)', 'box(64,130,952,440)'), ('box(100,546,714,340)', 'box(64,596,560,350)'), ('box(834,546,446,340)', 'box(650,596,366,350)'),
  ('left:-20px;top:930px;width:1960px;height:104px', 'left:-20px;top:1742px;width:1120px;height:104px'),
  ('{bg:M,x:82,y:30,', '{bg:M,x:50,y:62,'), ('{x:1500,y:1080,r0:300,', '{x:860,y:1560,r0:300,'),
  ("fromTo('.z6',{x:700}", "fromTo('.z6',{x:1100}"), ("to('.z6',{x:700", "to('.z6',{x:1100"))
# ---------------------------------------------------------------- 7 concours : trois bandes horizontales
r('7 · CONCOURS INTERNE',
  ('id="t7z" style="left:0;width:1920px;top:110px', 'id="t7z" style="left:0;width:1080px;top:110px'),
  ('left:1392px;top:580px', 'left:76px;top:190px'),
  ('box(1390,194,430,330)', 'box(64,1120,952,690)'), ('box(100,194,1230,692)', 'box(64,500,952,590)', 2),
  ('left:1388px;top:640px;width:470px;font-size:64px', 'left:70px;top:252px;width:980px;font-size:99px'),
  ('left:${i*640}px;top:0;width:641px;height:1080px;background:${c[1]}', 'left:0;top:${i*640}px;width:1080px;height:641px;overflow:hidden;background:${c[1]}'),
  ('left:120px;top:230px;width:400px', 'left:76px;top:160px;width:400px'),
  ('left:40px;width:560px;top:640px;text-align:center;font-size:${i<2?92:80}px', 'left:530px;width:540px;top:${[204,250,222][i]}px;font-size:${[118,140,96][i]}px'),
  ("{yPercent:100},{yPercent:0,duration:.8", "{xPercent:i%2?-101:101},{xPercent:0,duration:.8"),
  ("{yPercent:-101,duration:.75", "{xPercent:i%2?101:-101,duration:.75"))
# ---------------------------------------------------------------- 8 retraite, leaders locaux
r('8 · RETRAITE',
  ('left:130px;top:170px;width:740px', 'left:130px;top:220px;width:820px'),
  ('left:1000px;top:270px', 'left:0;width:1080px;text-align:center;top:1120px'),
  ('left:994px;top:330px;width:880px;font-size:128px', 'left:0;top:1184px;width:1080px;text-align:center;font-size:162px'),
  ('left:1000px;top:640px;width:820px;font-size:60px', 'left:90px;top:1554px;width:900px;text-align:center;font-size:62px'),
  ('left:114px;top:250px', 'left:76px;top:170px'),
  ('left:110px;top:310px;width:880px;font-size:108px', 'left:70px;top:232px;width:980px;font-size:126px'),
  ('left:116px;top:600px;width:820px;font-size:54px', 'left:78px;top:512px;width:940px;font-size:53px'),
  ('box(1010,80,830,450)', 'box(64,694,952,560)'), ('box(1010,556,260,444)', 'box(64,1280,300,540)'), ('box(1295,556,260,444)', 'box(390,1280,300,540)'), ('box(1580,556,260,444)', 'box(716,1280,300,540)'),
  ("${img('fll_groupe','','50% 78%','f','p9e')}<div class=\"vo\" id=\"v9\"></div>", "${haut('p9e','fll_groupe',1360)}<div class=\"a\" id=\"v9\"></div>"),
  ('left:110px;top:770px', 'left:76px;top:1396px'), ('left:110px;top:828px;width:1700px;font-size:118px', 'left:70px;top:1462px;width:980px;font-size:128px'), ('Prêts à prendre le relais.', 'Prêts à prendre<br>le relais.'),
  ('{bg:M,x:78,y:50,', '{bg:M,x:50,y:60,'), ('{x:160,y:1080,r0:260,', '{x:160,y:1760,r0:260,'),
  ("plein('#p9e',104.4,6.6,72,50,[1.12,1.0])", "pano('#p9e',104.4,6,.02,.98,72,40)"))
# ---------------------------------------------------------------- 8 bis activités nationales
r('8 bis · ACTIVITÉS NATIONALES',
  ("'20 au 22 novembre, à Bamako'", "'20 au 22 novembre,<br>à Bamako'"),
  ('left:0;width:1920px;top:58px', 'left:0;width:1080px;top:160px'),
  ('left:0;width:1920px;top:104px;text-align:center;font-size:104px">Présents aux activités', 'left:0;width:1080px;top:216px;text-align:center;font-size:110px">Présents aux<br>activités'),
  ('left:520px;top:276px;width:880px;height:660px', 'left:120px;top:510px;width:840px;height:1130px'),
  ("left:0;top:0;width:880px;height:452px;border-radius:0", "left:0;top:0;width:840px;height:'+(i===3?440:800)+'px;border-radius:0"),
  ('<div class="a h" style="left:44px;top:484px;width:800px;font-size:62px;white-space:nowrap">${k[2]}</div><div class="a p" style="left:46px;top:566px;width:800px;font-size:43px;font-weight:700;color:${k[5]};white-space:nowrap">${k[3]}</div>', '<div class="a" style="left:50px;top:${i===3?440:800}px;width:760px;height:${i===3?690:330}px;display:flex;flex-direction:column;justify-content:center"><div class="h" style="font-size:${i===3?146:76}px">${k[2]}</div><div class="p" style="font-size:${i===3?60:45}px;font-weight:700;color:${k[5]};margin-top:${i===3?30:16}px">${k[3]}</div></div>'),
  ('left:-20px;top:984px;width:1960px;height:70px', 'left:-20px;top:1748px;width:1120px;height:88px'),
  ('left:0;top:12px;font-weight:700;font-size:35px', 'left:0;top:15px;font-weight:700;font-size:43px'),
  ('{x:960,y:1080,r0:420,', '{x:540,y:1080,r0:420,'),
  ('${g*(u*760+v*250)}px,${(1-e0)*700}px', '${g*(u*700+v*220)}px,${(1-e0)*1200}px'))
# ---------------------------------------------------------------- 9 voyages : la carte en haut, le texte en bas
r('9 · VOYAGES',
  ('<svg class="a" width="1920" height="1080" style="left:0;top:0"><g id="cam">', '<svg class="a" width="1080" height="1920" style="left:0;top:0"><g id="cam">'),
  ('right:0;top:0;width:1250px;height:1080px;background:linear-gradient(270deg,${N} 74%,rgba(11,9,32,0))', 'left:0;top:600px;width:1080px;height:1320px;background:linear-gradient(0deg,${N} 80%,rgba(11,9,32,0))'),
  ('left:900px;top:110px', 'left:72px;top:884px'), ('left:896px;top:165px;width:980px;font-size:92px', 'left:64px;top:942px;width:1000px;font-size:106px'),
  ('box(900,330,560,430)', 'box(64,1094,570,460)'), ('box(1485,330,345,430)', 'box(660,1094,356,460)'),
  ('left:896px;top:810px;width:980px;font-size:74px', 'left:66px;top:1590px;width:1000px;font-size:84px'), ('left:900px;top:906px;width:950px;font-size:40px', 'left:72px;top:1700px;width:980px;font-size:42px'),
  ('left:860px;top:96px', 'left:72px;top:868px'), ('left:854px;top:150px;font-size:164px', 'left:62px;top:918px;font-size:168px'),
  ('left:862px;top:346px;width:1000px;font-size:42px', 'left:72px;top:1112px;width:980px;font-size:43px'),
  ('box(860,440,560,540)', 'box(64,1204,560,600)'), ('box(1445,440,395,540)', 'box(650,1204,366,600)'),
  ('left:860px;top:250px', 'left:72px;top:980px'), ('left:854px;top:300px;font-size:216px', 'left:60px;top:1032px;font-size:222px'), ('left:864px;top:575px;width:950px;font-size:60px', 'left:74px;top:1296px;width:940px;font-size:64px'),
  ('box(90,80,1130,780)', 'box(64,130,952,690)', 2), ('box(1260,80,570,370)', 'box(64,846,463,340)'), ('box(1260,490,570,370)', 'box(553,846,463,340)'),
  ('left:90px;top:900px;width:1740px;font-size:92px;white-space:nowrap">U Kabala, aux couleurs du Mali', 'left:64px;top:1286px;width:980px;font-size:140px">U Kabala,<br>aux couleurs<br>du Mali'),
  ('left:90px;top:872px;font-size:150px', 'left:58px;top:1222px;font-size:200px'), ('left:290px;top:922px;font-size:54px', 'left:330px;top:1296px;font-size:66px'),
  ('left:712px;top:872px;font-size:150px', 'left:58px;top:1412px;font-size:200px'), ('left:832px;top:922px;font-size:54px', 'left:330px;top:1486px;font-size:66px'),
  ('left:1260px;top:878px;width:620px;font-size:46px', 'left:66px;top:1652px;width:990px;font-size:60px'), ('Notre président nommé <span class="j">Secrétaire', 'Notre président nommé<br><span class="j">Secrétaire'),
  ('{x:30,y:50,cols:[T,J]}', '{x:50,y:26,cols:[T,J]}'),
  ('[[103,K[0],K[1],2.4,420,560],[104.6,(K[0]+V.koutiala[0])/2,K[1],3.6,440,560],[111.7,(K[0]+V.koutiala[0])/2,K[1],3.9,440,560],[113.6,850,690,1.75,440,560],[121.6,860,700,1.85,440,560],[123.6,1080,470,1.0,484,560],[136,1080,466,1.05,484,560]]',
   '[[103,K[0],K[1],2.4,540,960],[104.5,(K[0]+V.koutiala[0])/2,K[1],3.9,540,880],[105.1,(K[0]+V.koutiala[0])/2,K[1],3.9,540,880],[106,(K[0]+V.koutiala[0])/2,K[1],3.9,540,480],[111.4,(K[0]+V.koutiala[0])/2,K[1],4.15,540,480],[112.4,855,650,1.95,540,900],[113.1,855,675,1.95,540,900],[114.1,850,690,1.4,540,490],[121.4,860,700,1.46,540,490],[122.4,1015,440,1.5,540,920],[123.2,1015,440,1.5,540,920],[124.2,1015,440,1.42,540,500],[136,1015,440,1.47,540,500]]'),
  (" entre('#t10k',105.6)", " tl.fromTo('#om',{y:1400},{y:0,duration:.85,ease:'power3.inOut'},105.1);[111.55,121.55].forEach(t=>tl.to('#om',{y:1400,duration:.8,ease:'power3.inOut'},t));[113.1,123.15].forEach(t=>tl.to('#om',{y:0,duration:.85,ease:'power3.inOut'},t));\n entre('#t10k',105.6)"),
  ("'circle(0px at 24% 52%)'", "'circle(0px at 50% 26%)'"), ("'circle(2250px at 24% 52%)'", "'circle(2250px at 50% 26%)'"))
# ---------------------------------------------------------------- 9 bis serment
r('9 bis · PRESTATION',
  ("${img('serment','','50% 40%','f','f18')}<div class=\"a\" style=\"inset:0;background:linear-gradient(180deg,rgba(11,9,32,0) 46%,rgba(11,9,32,.9) 82%)\"></div>", "${haut('f18','serment',1240)}"),
  ('left:104px;top:716px', 'left:76px;top:1212px'), ('left:92px;top:776px;font-size:260px', 'left:54px;top:1262px;font-size:340px'), ('left:440px;top:800px;width:1300px;font-size:104px', 'left:70px;top:1596px;width:1000px;font-size:102px'),
  ("tl.fromTo('#f18 img',{scale:1.16},{scale:1.03,duration:5,ease:'power1.out'},135.6);", "glisse('#f18',135.5,5.1,0,1);"))
# ---------------------------------------------------------------- 10 la vie de l'organisation : quatre cases
r("10 · LA VIE DE L'ORGANISATION",
  ('left:${i*480}px;top:0;width:481px;height:1080px', 'left:${(i%2)*540}px;top:${(i>>1)*960}px;width:541px;height:961px'),
  ('bottom:auto;height:730px', 'bottom:auto;height:680px'),
  ('left:40px;top:760px;width:430px;font-size:66px', 'left:40px;top:640px;width:490px;font-size:76px'), ('left:42px;top:860px;width:410px;font-size:44px', 'left:42px;top:740px;width:470px;font-size:47px'),
  ('{yPercent:i%2?-100:100},{yPercent:0,', '{xPercent:i%2?101:-101},{xPercent:0,'))
# ---------------------------------------------------------------- 10 bis l'écho
r("10 bis · L'ÉCHO",
  ('Visite du Vice-Président National', 'Visite du<br>Vice-Président National'), ('JCI U Conakry Leaders en visite', 'JCI U Conakry<br>Leaders en visite'),
  ('left:0;width:1920px;top:84px', 'left:0;width:1080px;top:110px'),
  ('left:0;width:1920px;top:134px;text-align:center;font-size:108px">3 numéros de l’<span', 'left:0;width:1080px;top:158px;text-align:center;line-height:1.1;font-size:98px">3 numéros<br>de l’<span'),
  ('left:${260+(i-1)*490}px;top:340px;width:420px;height:594px', 'left:${[508,606,508][i-1]}px;top:${476+(i-1)*436}px;width:306px;height:433px'),
  ('left:110px;top:210px;width:200px', 'left:63px;top:150px;width:180px'),
  ('left:0;width:1920px;top:42px;text-align:center;font-size:78px">Et toute l’année, une', 'left:0;width:1080px;top:96px;text-align:center;font-size:84px">Et toute l’année,<br>une'),
  ('left:${52+(i%4)*457}px;top:${164+(i>>2)*268}px;width:445px;height:256px', 'left:${56+(i%2)*490}px;top:${288+(i>>1)*247}px;width:478px;height:237px'),
  ('font-size:${q[1].length>26?26:32}px;line-height:1.1;letter-spacing:-.02em;white-space:nowrap', 'font-size:36px;line-height:1.08;letter-spacing:-.02em;white-space:${q[1].length>26?"normal":"nowrap"}'),
  ('<img src="ph/g_${q[0]}.jpg">', '<img src="ph/g_${q[0]}.jpg" style="object-position:50% ${/conakry|tribune|aines|leader/.test(q[0])?0:50}%">'),
  ('left:-20px;top:984px;width:1960px;height:70px', 'left:-20px;top:1790px;width:1120px;height:88px'), ('left:60px;top:12px;font-weight:700;font-size:35px', 'left:60px;top:15px;font-weight:700;font-size:43px'),
  ('{x:960,y:620,r0:330,', '{x:540,y:1060,r0:330,'),
  ("tl.fromTo(e,{y:1100,", "tl.fromTo(e,{y:1900,"), ("tl.to(e,{y:1150,", "tl.to(e,{y:1950,"),
  ('const c=i%4,l=i>>2,d=1.5', 'const c=i%2,l=i>>1,d=1.5'),
  ('x:470+k*490-(52+c*457)-222,y:637-(164+l*268)-128', 'x:[661,759,661][k]-(56+c*490)-239,y:692+k*436-(288+l*247)-118'))
# ---------------------------------------------------------------- 11 distinctions
r('11 · DISTINCTIONS',
  ('left:-525px;top:-530px;width:2100px', 'left:-510px;top:-370px;width:2100px'),
  ('id="cf" width="1920" height="1080"', 'id="cf" width="1080" height="1920"'), ('ellipse 560px 330px at 1380px 540px', 'ellipse 560px 330px at 540px 1410px'),
  ('left:0;width:1920px;top:330px', 'left:0;width:1080px;top:600px'), ('left:0;width:1920px;top:400px;text-align:center;font-size:170px', 'left:0;width:1080px;top:664px;text-align:center;font-size:174px'), ('e</span> Convention<br>nationale', 'e</span><br>Convention<br>nationale'),
  ('box(130,150,560,690)', 'box(180,190,720,820)'), ('left:500px;top:600px;width:290px', 'left:700px;top:730px;width:310px'),
  ('left:860px;top:270px', 'left:0;width:1080px;text-align:center;top:1130px'), ('left:854px;top:330px;width:980px;font-size:128px', 'left:20px;top:1192px;width:1040px;text-align:center;font-size:136px'),
  ('left:180px;top:640px;width:230px', 'left:195px;top:740px;width:230px'), ('left:410px;top:500px;width:230px', 'left:425px;top:600px;width:230px'), ('left:640px;top:720px;width:230px', 'left:655px;top:820px;width:230px'), ('left:425px;top:270px;width:200px', 'left:440px;top:370px;width:200px'),
  ('left:990px;top:250px;font-size:240px', 'left:0;width:1080px;text-align:center;top:1104px;font-size:290px'), ('left:996px;top:530px;width:860px;font-size:88px', 'left:0;top:1416px;width:1080px;text-align:center;font-size:100px'),
  ('box(170,160,760,760)', 'box(150,250,780,780)'), ('left:1060px;top:220px', 'left:0;width:1080px;text-align:center;top:1166px'), ('left:1054px;top:285px;width:840px;font-size:118px', 'left:0;top:1228px;width:1080px;text-align:center;font-size:126px'),
  ('{x:550,y:540,r0:410,', '{x:540,y:640,r0:420,'), ("tl.to('#tp',{y:-1250", "tl.to('#tp',{y:-1500"), ("tl.to('#pd',{y:1000", "tl.to('#pd',{y:1500"))
# ---------------------------------------------------------------- 12 impact : quatre cartes en carré
r("12 · L'IMPACT",
  ('left:0;width:1920px;top:100px;text-align:center;font-size:118px">Une année d’impact', 'left:0;width:1080px;top:140px;text-align:center;font-size:160px">Une année<br>d’impact'),
  ('left:${90+i*443}px;top:320px;width:411px;height:640px', 'left:${64+(i%2)*490}px;top:${520+(i>>1)*660}px;width:462px;height:632px'),
  ('left:36px;top:60px;font-size:205px', 'left:36px;top:54px;font-size:236px'), ('left:40px;top:340px;width:345px;font-size:45px', 'left:42px;top:322px;width:410px;font-size:54px'),
  ('formations, en présentiel et en ligne', 'formations,<br>en présentiel<br>et en ligne'), ('jeunes réunis à Kabala pour Doni Blon', 'jeunes réunis<br>à Kabala pour<br>Doni Blon'), ('nouveaux membres intronisés en août', 'nouveaux<br>membres<br>intronisés<br>en août'), ('distinctions à la Convention nationale', 'distinctions<br>à la Convention<br>nationale'))
# ---------------------------------------------------------------- 13 partenaires et remerciements
r('13 · PARTENAIRES',
  ('left:0;width:1920px;top:310px;text-align:center;font-size:118px">Former. Protéger. <span', 'left:0;width:1080px;top:560px;text-align:center;font-size:162px">Former.<br>Protéger.<br><span'),
  ('left:0;width:1920px;top:470px;text-align:center;font-size:86px">Demain, écrivons la suite <span', 'left:0;width:1080px;top:1124px;text-align:center;font-size:92px">Demain, écrivons<br>la suite <span'),
  ('left:0;width:1920px;top:260px;text-align:center;font-size:40px', 'left:0;width:1080px;top:392px;text-align:center;font-size:42px'),
  ('left:${120+i*570}px;top:420px;width:540px;height:240px', 'left:160px;top:${500+i*284}px;width:760px;height:256px'), ('line-height:236px;font-size:${i?62:92}px', 'line-height:250px;font-size:${i?88:128}px'),
  ('left:0;width:1920px;top:750px;text-align:center;font-size:56px;font-weight:700">Merci de croire en', 'left:0;width:1080px;top:1400px;text-align:center;font-size:66px;font-weight:700">Merci de croire<br>en'),
  ('left:96px;top:34px;font-size:250px', 'left:60px;top:110px;font-size:280px'), ('left:112px;top:304px;font-size:54px', 'left:78px;top:410px;font-size:57px'),
  ('left:108px;top:${548+i*110}px;height:96px;width:700px', 'left:72px;top:${668+i*114}px;height:100px;width:800px;font-size:46px'),
  ('left:110px;top:908px;font-size:66px', 'left:0;width:1080px;text-align:center;top:1776px;font-size:66px'),
  ('{x:1474,y:508,r0:430,', '{x:540,y:1390,r0:430,'), ('left:1474px;top:508px;width:0;height:0', 'left:540px;top:1390px;width:0;height:0'),
  ('X:Math.cos(a)*d-500,Y:Math.sin(a)*d*.7', 'X:Math.cos(a)*d*.7,Y:Math.sin(a)*d-400'))
# ---------------------------------------------------------------- 14 passation
r('14 · PASSATION',
  ('id="or" width="1920" height="1080"', 'id="or" width="1080" height="1920"'),
  ('box(560,90,800,900)', 'box(110,440,860,1290)'),
  ('left:80px;top:250px;font-size:184px', 'left:60px;top:120px;font-size:180px'), ('left:88px;top:480px;width:440px;font-size:50px', 'left:68px;top:312px;width:440px;font-size:42px'),
  ('right:80px;top:250px;font-size:184px', 'right:60px;top:120px;font-size:180px'), ('right:88px;top:480px;width:440px;font-size:50px', 'right:68px;top:312px;width:480px;font-size:42px'),
  ('left:0;top:760px;width:1920px;height:320px;background:linear-gradient(rgba(11,9,32,0),${N} 62%)', 'left:0;top:1200px;width:1080px;height:720px;background:linear-gradient(rgba(11,9,32,0),${N} 42%)'),
  ('left:0;width:1920px;top:872px;text-align:center;font-size:104px">Le relais se', 'left:0;width:1080px;top:1540px;text-align:center;font-size:140px">Le relais<br>se'),
  ('left:0;width:1920px;top:872px;text-align:center;font-size:92px">JCI U Kabala, <span', 'left:0;width:1080px;top:1550px;text-align:center;font-size:113px">JCI U Kabala,<br><span'),
  ('{x:960,y:520,r0:470,', '{x:540,y:960,r0:470,'),
  (" entre('#t16a',180.6)", " tl.fromTo('#v15',{opacity:0},{opacity:1,duration:.9,ease:'power1.inOut'},179.9);entre('#t16a',180.6)"),
  ('[go()*1920,go()*1240,', '[go()*1080,go()*2080,'), ('co.clearRect(0,0,1920,1080)', 'co.clearRect(0,0,1080,1920)'), ('y=1140-((p[1]+(t-175)*p[2])%1240)', 'y=1980-((p[1]+(t-175)*p[2])%2080)'),
  ('(x-320)/400,(y-400)/250', '(x-280)/320,(y-270)/180'), ('(x-1610)/400,(y-460)/310', '(x-800)/320,(y-270)/180'))
# ---------------------------------------------------------------- 15 final
r('15 · FINAL',
  ('id="cz" width="1920" height="1080"', 'id="cz" width="1080" height="1920"'),
  ('ellipse 860px 230px at 960px 790px', 'ellipse 620px 300px at 540px 1220px'), ('ellipse 660px 125px at 960px 985px', 'ellipse 560px 125px at 540px 1570px'),
  ('left:560px;top:-30px;width:800px', 'left:140px;top:290px;width:800px'), ('left:690px;top:196px;width:540px', 'left:240px;top:515px;width:600px'),
  ('left:0;width:1920px;top:640px;text-align:center;font-size:118px', 'left:0;width:1080px;top:1066px;text-align:center;font-size:138px'), ('Au sommet de <span', 'Au sommet de<br><span'),
  ('left:0;width:1920px;top:818px;text-align:center;letter-spacing:.06em;font-size:52px', 'left:0;width:1080px;top:1392px;text-align:center;letter-spacing:.06em;font-size:62px'),
  ('left:0;width:1920px;top:958px;text-align:center;font-size:44px', 'left:0;width:1080px;top:1536px;text-align:center;font-size:50px'),
  ('{x:960,y:370,r0:400,', '{x:540,y:690,r0:400,'),
  ('q.left<1920&&q.bottom>0&&q.top<1080', 'q.left<1080&&q.bottom>0&&q.top<1920'), ('d>64?16:d>20?8', 'd>20?8'))
# ---------------------------------------------------------------- pauses de lecture
# Sur un téléphone on lit moins vite que devant un grand écran : le film est joué à 126 BPM au lieu de 134,5 et certains
# passages restent plus longtemps. Une pause = [instant du film, durée ajoutée, fenêtre avant, fenêtre après], en temps musical.
# Tout ce qui commence après l'instant est repoussé, les zooms lents s'allongent, les mouvements calculés ralentissent en douceur
# dans la fenêtre ; ce qui « vit » (cercles, voyant, égaliseur, cœur…) suit MT, le temps qui ne s'arrête jamais.
# Total ajouté : 32 s = 16 mesures, pour que la musique garde les mêmes accords à la fin.
PAUSES = [
  [34, 2, 0.6, 0.6],         # président 2026 : le cap du mandat
  [69.95, 2, 0.3, 0.3],      # la formation, notre socle
  [72.6, 1.5, 0.4, 0.4], [75.2, 2.5, 0.5, 0.5], [77.9, 1.5, 0.4, 0.4], [80.45, 2, 0.35, 0.45], [83, 2, 0.4, 0.4], [85.7, 2.5, 0.4, 0.4],  # en présentiel
  [95.6, 3, 0.3, 0.4], [98.5, 3, 0.5, 0.4], [101.5, 3, 0.5, 0.4], [105, 3, 0.3, 0.3],  # en ligne
  [113.9, 2, 0.5, 0.5],      # Doni Blon : les cinq organisations
  [201.6, 2, 0.4, 0.1],      # les trois numéros du magazine
]
r(None,
  ('tout est joué à 134,5 BPM (x 0,8925), musique comprise.', 'tout est joué à 126 BPM (x 0,95), musique comprise.'),
  ('TEMPO=.8925, DUREE=268*TEMPO,', f"TEMPO=.95, INS={json.dumps(PAUSES, separators=(',', ':'))}, DUREE=(268+INS.reduce((s,q)=>s+q[1],0))*TEMPO,"),
  ('let O=0;\n', """let O=0, MT=0;
// D : instant du film → instant joué (pauses comprises) ; G : l'inverse, avec un ralenti doux autour de chaque pause
const D=t=>INS.reduce((s,q)=>t>q[0]?s+q[1]:s,t);
const G=S=>{for(const [p,e,a,b] of INS){const s=S-(p-a),L=.45*Math.min(1,a+b),W=a+b+e;if(s<=0)return S;if(s>=W){S-=e;continue}
  const h=u=>L*(u**3-u**4/2),w=s<L?h(s/L):s<W-L?s-L/2:W-L-h((W-s)/L);return p-a+s-e/(W-L)*w}return S};
const vie=t0=>{const d=D(t0+O);return()=>MT-d}; // temps vécu depuis t0, sans ralenti
"""),
  ('tl[k]=(...a)=>{a[n]=(a[n]||0)+O;return f(...a)}}', 'tl[k]=(...a)=>{const p=(a[n]||0)+O,v=a[n-1];a[n]=D(p);if(v&&v.duration>=3)a[n-1]={...v,duration:D(p+v.duration)-D(p)};return f(...a)}}'),
  ('rotate(${-15*k+t*v*(k%2?-1:1)})', 'rotate(${-15*k+MT*v*(k%2?-1:1)})'))
r('5 · LE SOCLE',
  (' borne(67,72,t=>{p.style.transform=`rotateX(-9deg) rotateY(${-24+27*eo((t-67.2)/4.4)}deg)`;', ' const vs=vie(67.2);borne(67,72,t=>{p.style.transform=`rotateX(-9deg) rotateY(${-27+27*eo((t-67.2)/4.4)+1.7*lim(vs(),0,9)}deg)`;'))
r('5 bis · SIX FORMATIONS',
  (' borne(70,88,t=>{const p=pos(t),', ' const vf=TF.map(t=>vie(t)),dv=p=>{const i=Math.floor(p),f=p-i,q=j=>j<6?13*lim(vf[j](),0,7):0;return q(i)*(1-f)+q(i+1)*f};\n borne(70,88,t=>{const p=pos(t),'),
  (',k=Math.round(p),d=t-TF[k];', ';'),
  ('+12*lim(d,0,3)}px)', '+dv(p)}px)'),
  ('3*Math.sin(t*5+i)', '3*Math.sin(MT*5+i)'),
  ('Math.sin(t*5.5+i*.8)*Math.cos(t*2.3+i*.37)', 'Math.sin(MT*5.5+i*.8)*Math.cos(MT*2.3+i*.37)'))
r('5 quater · HUIT FORMATIONS',
  ('Math.sin(t*3.2)', 'Math.sin(MT*3.2)'), ('7*Math.sin(t*1.5+j*2)', '7*Math.sin(MT*1.5+j*2)'), ("'stroke-dashoffset',-t*70", "'stroke-dashoffset',-MT*70"),
  ('Math.sin(t*5+i*1.6)', 'Math.sin(MT*5+i*1.6)'), ('((t%.5)+.5)%.5/.5', '(MT%.5)/.5'), ('Math.sin(t*4+i*.7)', 'Math.sin(MT*4+i*.7)'))
r('6 · ACADÉMIE DONI BLON',
  (' borne(71,83,t=>{$(\'#bt6\').style.transform=`translateX(${-(t-71)*150}px)`});', ' const vb=vie(71);borne(71,83,t=>{$(\'#bt6\').style.transform=`translateX(${-vb()*150}px)`});'))
r("10 bis · L'ÉCHO",
  ('<div class="a" style="inset:0;perspective:1900px"><div class="a d3" style="inset:0">', '<div class="a" style="inset:0;perspective:1900px"><div class="a d3" id="lvs" style="inset:0">'),
  (' borne(144,151,t=>', ' const vm=vie(142.9);borne(141,146,t=>{const k=lim(vm()/2.8);$(\'#lvs\').style.transform=`translateX(${-170*(1-doux((vm()-1.95)/1.1))}px) rotateY(${9*Math.sin(2*Math.PI*k)*Math.sin(Math.PI*k)}deg)`});\n borne(144,151,t=>'))
r('15 · FINAL',
  ('window.aller=x=>{const t=x/TEMPO;tl.seek(t,false);for(const f of F)f(t)};', 'window.aller=x=>{MT=x/TEMPO;tl.seek(MT,false);const t=G(MT);for(const f of F)f(t)};'),
  ('window.sousImages=(x,dx)=>{const t=x/TEMPO;', 'window.sousImages=(x,dx)=>{const t=G(x/TEMPO);'))
if fautes: sys.exit('\n'.join(fautes))
sortie = ''.join(morceaux).replace('<title>JCI Universitaire Kabala · Le film du mandat 2026</title>', '<title>JCI Universitaire Kabala · Le film du mandat 2026 (vertical)</title>')
reste = re.findall(r'.{0,40}(?:width:19[26]0px|height:1080px|width="1920").{0,40}', sortie)
(ici / 'film_vertical.html').write_text(sortie, encoding='utf-8')
print('film_vertical.html écrit ;', len(reste), 'reste(s) horizontal(aux)', *reste, sep='\n  ')
