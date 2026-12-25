// Contrôle automatique d'un flyer / affiche / carte / post HTML, avant de l'envoyer à Ilan.
// Usage : NODE_PATH=$(npm root -g) node verif_visuel.cjs page.html print 154 216 [dossier_sortie]
//         (print = format AVEC fond perdu en mm ; --bleed et --safe sont lus dans la page, sinon 3 et 4 mm)
//         NODE_PATH=$(npm root -g) node verif_visuel.cjs post.html post [dossier_sortie]      (1080×1350)
//         ajouter  --story  pour 1080×1920
// Contrôle : texte hors page / hors zone de sécurité, texte coupé, texte recouvert par un décor ou une image,
// texte trop petit, contraste texte/fond, résolution des images, + « test du plissement d'yeux » (flou + miniature).
// Sortie : rapport en français, note /100, images de contrôle. Code retour 1 s'il y a des erreurs.
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs'), cp = require('child_process');

const args = process.argv.slice(2).filter(a => !a.startsWith('--'));
const story = process.argv.includes('--story');
const file = args[0], mode = args[1] || 'print';
if (!file) { console.error('Usage : node verif_visuel.cjs page.html print 154 216 | post [dossier]'); process.exit(2); }
let W, H, out;
if (mode === 'print') { const mm = v => Math.round(v / 25.4 * 96); W = mm(+args[2]); H = mm(+args[3]); out = args[4]; }
else { W = 1080; H = story ? 1920 : 1350; out = args[2]; }
out = path.resolve(out || path.join(path.dirname(file), '_controle'));
fs.mkdirSync(out, { recursive: true });
const res = [];
const add = (n, t) => res.push([n, t]);

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + path.resolve(file));
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  await p.evaluate(() => document.documentElement.classList.remove('guides'));

  // 1. Capture sans texte (pour mesurer le contraste réel du fond)
  await p.screenshot({ path: path.join(out, 'rendu.png') });
  const info = await p.evaluate(({ mode }) => {
    const root = getComputedStyle(document.documentElement);
    const mmv = n => parseFloat(root.getPropertyValue(n)) || 0;
    const pxmm = 96 / 25.4;
    const bleed = (mmv('--bleed') || 3) * pxmm, safe = (mmv('--safe') || 4) * pxmm;
    const leaves = [...document.querySelectorAll('body *')].filter(e => {
      if (['SCRIPT', 'STYLE', 'SVG', 'PATH', 'DEFS'].includes(e.tagName.toUpperCase())) return false;
      const t = [...e.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim()).map(n => n.textContent.trim()).join(' ');
      if (!t) return false;
      const cs = getComputedStyle(e), r = e.getBoundingClientRect();
      return r.width > 1 && r.height > 1 && cs.visibility !== 'hidden' && cs.display !== 'none' && +cs.opacity > 0.05 && !e.closest('[aria-hidden=true]');
    });
    const items = leaves.map((e, i) => {
      // rectangle réel du texte (et non de la boîte)
      const rg = document.createRange(); rg.selectNodeContents(e); const rr = rg.getBoundingClientRect();
      const cs = getComputedStyle(e);
      const t = [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent.trim()).join(' ').slice(0, 40);
      e.dataset.vv = i;
      return { i, t, x: rr.left, y: rr.top, w: rr.width, h: rr.height, fs: parseFloat(cs.fontSize), fw: +cs.fontWeight, col: e.closest('svg') ? cs.fill : cs.color,
        clip: (e.scrollWidth > e.clientWidth + 2 || e.scrollHeight > e.clientHeight + 2) && /hidden|clip/.test(cs.overflow + cs.overflowX + cs.overflowY) && cs.display !== 'inline' };
    });
    // recouvrement : l'élément tout en haut à 5 points du texte est-il autre chose que le texte lui-même ?
    items.forEach(it => {
      const pts = [[.15, .5], [.5, .5], [.85, .5], [.5, .25], [.5, .75]];
      let couvert = 0, qui = '';
      pts.forEach(([a, c]) => {
        const x = it.x + it.w * a, y = it.y + it.h * c;
        if (x < 0 || y < 0 || x >= innerWidth || y >= innerHeight) return;
        const top = document.elementFromPoint(x, y), me = document.querySelector('[data-vv="' + it.i + '"]');
        if (top && me && !(top === me || me.contains(top) || top.contains(me)) && !(top.parentElement === me.parentElement && (top.textContent || '').trim() === (me.textContent || '').trim()) && !(top.closest('[data-vv]') && (top.closest('[data-vv]').textContent || '').trim() === (me.textContent || '').trim())) {
          const cs = getComputedStyle(top);
          const bgc = (cs.backgroundColor.match(/[\d.]+/g) || [0, 0, 0, 0]); const bga = bgc.length > 3 ? +bgc[3] : (cs.backgroundColor === 'transparent' ? 0 : 1);
          const peint = /^(img|svg|canvas|video|picture)$/i.test(top.tagName) || top.closest('svg') || bga > .1 || cs.backgroundImage !== 'none';
          if (peint && +cs.opacity > .05 && cs.visibility !== 'hidden') { couvert++; qui = (top.tagName + '.' + [...top.classList].join('.')).toLowerCase().slice(0, 40); }
        }
      });
      it.couvert = couvert; it.qui = qui;
    });
    const imgs = [...document.querySelectorAll('img')].filter(e => e.complete && e.naturalWidth).map(e => {
      if (/\.svg(\?|$)/i.test(e.currentSrc || e.src)) return null; const r = e.getBoundingClientRect(); return { src: (e.currentSrc || e.src).split('/').pop().slice(0, 40), nw: e.naturalWidth, w: r.width, h: r.height };
    }).filter(i => i && i.w > 20);
    return { bleed, safe, items, imgs, pxmm };
  }, { mode });

  await p.addStyleTag({ content: 'svg text,svg text *{fill:transparent!important;stroke:none!important}*{color:transparent!important;text-shadow:none!important;-webkit-text-stroke:0!important}' });
  const fond = await p.screenshot();
  // 2. Contrastes (couleur du texte vs fond mesuré sur la capture sans texte, lue via un canvas)
  const cp2 = await b.newPage();
  const contrastes = await cp2.evaluate(async ({ b64, items }) => {
    const img = new Image(); img.src = 'data:image/png;base64,' + b64; await img.decode();
    const c = document.createElement('canvas'); c.width = img.width; c.height = img.height;
    const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(img, 0, 0);
    const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4) };
    const lum = (r, gg, bl) => .2126 * f(r) + .7152 * f(gg) + .0722 * f(bl);
    return items.map(it => {
      const m = (it.col.match(/[\d.]+/g) || [0, 0, 0]).map(Number); const a = m.length > 3 ? m[3] : 1; if (a < .3) return null;
      const lt = lum(m[0], m[1], m[2]), vals = [];
      const x0 = Math.max(0, Math.floor(it.x)), y0 = Math.max(0, Math.floor(it.y)), x1 = Math.min(c.width - 1, Math.ceil(it.x + it.w)), y1 = Math.min(c.height - 1, Math.ceil(it.y + it.h));
      if (x1 <= x0 || y1 <= y0) return null;
      const d = g.getImageData(x0, y0, x1 - x0 + 1, y1 - y0 + 1).data, w = x1 - x0 + 1;
      const sx = Math.max(1, Math.floor((x1 - x0) / 14)), sy = Math.max(1, Math.floor((y1 - y0) / 6));
      for (let y = 0; y <= y1 - y0; y += sy) for (let x = 0; x < w; x += sx) { const k = (y * w + x) * 4; const lb = lum(d[k], d[k + 1], d[k + 2]); const hi = Math.max(lt, lb), lo = Math.min(lt, lb); vals.push((hi + .05) / (lo + .05)); }
      vals.sort((p, q) => p - q); return vals[Math.floor(vals.length * .15)];
    });
  }, { b64: fond.toString('base64'), items: info.items });
  await cp2.close();
  info.items.forEach((it, k) => it.contr = contrastes[k]);
  const { items, imgs, bleed, safe, pxmm } = info;
  const pt = px => px * 72 / 96;
  // --- Page
  if (errs.length) add('err', `erreur JavaScript : ${errs[0]}`); else add('ok', 'page sans erreur');
  // --- Hors page / hors sécurité
  const horsPage = [], horsSecu = [], coupes = [], couverts = [], petits = [], faibles = [];
  items.forEach(it => {
    const m = 1;
    if (it.x < -m || it.y < -m || it.x + it.w > W + m || it.y + it.h > H + m) horsPage.push(it.t);
    else if (mode === 'print' && (it.x < bleed + safe - 2 || it.y < bleed + safe - 2 || it.x + it.w > W - bleed - safe + 2 || it.y + it.h > H - bleed - safe + 2)) horsSecu.push(it.t);
    if (it.clip) coupes.push(it.t);
    if (it.couvert >= 2) couverts.push(`${it.t} (sous ${it.qui})`);
    const sz = mode === 'print' ? pt(it.fs) : it.fs;
    if (mode === 'print' ? sz < 6.5 : sz < 24) petits.push(`${it.t} (${mode === 'print' ? sz.toFixed(1) + ' pt' : Math.round(sz) + ' px'})`);
    const c = it.contr;
    if (c !== null && c !== undefined) {
      const grand = (mode === 'print' ? pt(it.fs) >= 18 : it.fs >= 36) || ((mode === 'print' ? pt(it.fs) >= 14 : it.fs >= 28) && it.fw >= 700);
      const seuil = grand ? 3 : 4.5;
      if (c < seuil) faibles.push({ t: it.t, c, grave: c < (grand ? 2 : 3) });
    }
  });
  horsPage.length ? add('err', `${horsPage.length} texte(s) qui sort de la page : ${horsPage.slice(0, 4).join(' · ')}`) : add('ok', 'aucun texte hors de la page');
  if (mode === 'print') horsSecu.length ? add('att', `${horsSecu.length} texte(s) trop près du bord de coupe (hors zone de sécurité) : ${horsSecu.slice(0, 4).join(' · ')}`) : add('ok', 'tous les textes sont dans la zone de sécurité');
  coupes.length ? add('err', `${coupes.length} texte(s) coupé(s) par sa boîte : ${coupes.slice(0, 4).join(' · ')}`) : add('ok', 'aucun texte coupé');
  couverts.length ? add('err', `${couverts.length} texte(s) recouvert(s) par un décor ou une image : ${couverts.slice(0, 4).join(' · ')}`) : add('ok', 'aucun texte recouvert par un décor');
  petits.length ? add('att', `${petits.length} texte(s) trop petit(s) : ${petits.slice(0, 4).join(' · ')}`) : add('ok', mode === 'print' ? 'textes ≥ 6,5 pt' : 'textes lisibles sur téléphone');
  const graves = faibles.filter(f => f.grave), moyens = faibles.filter(f => !f.grave);
  graves.length ? add('err', `${graves.length} texte(s) quasi illisible(s) (contraste faible) : ${graves.slice(0, 4).map(f => `${f.t} ${f.c.toFixed(1)}:1`).join(' · ')}`) : add('ok', 'aucun texte illisible');
  moyens.length && add('att', `${moyens.length} texte(s) peu contrasté(s) : ${moyens.slice(0, 4).map(f => `${f.t} ${f.c.toFixed(1)}:1`).join(' · ')}`);
  // --- Images
  const pixel = [], justes = [];
  imgs.forEach(i => {
    const ppp = mode === 'print' ? i.nw / (i.w / 96) : i.nw / i.w * 96; // ppp réels (print) ou ratio ×96 (post)
    if (mode === 'print') { if (ppp < 130) pixel.push(`${i.src} ${Math.round(ppp)} ppp`); else if (ppp < 200) justes.push(`${i.src} ${Math.round(ppp)} ppp`); }
    else if (i.nw < i.w * .9) pixel.push(`${i.src} (${i.nw}px pour ${Math.round(i.w)}px)`);
  });
  pixel.length ? add('err', `${pixel.length} image(s) trop pixelisée(s) : ${pixel.slice(0, 3).join(' · ')}`) : add('ok', imgs.length ? 'images assez nettes' : 'pas d’image bitmap (vectoriel)');
  justes.length && add('info', `images justes mais acceptables : ${justes.slice(0, 3).join(' · ')}`);

  // 3. Test du plissement d'yeux : net · flou · miniature côte à côte (PIL)
  const png = path.join(out, 'rendu.png');
  try { cp.execFileSync('python3', ['-c', `
import sys
from PIL import Image, ImageFilter
src,dst,W=sys.argv[1],sys.argv[2],int(sys.argv[3])
im=Image.open(src).convert('RGB')
fl=im.filter(ImageFilter.GaussianBlur(max(8,W/70)))
mini=im.resize((max(40,int(im.width*.2)),max(40,int(im.height*.2))),Image.LANCZOS)
hh=520
def r(i): return i.resize((int(i.width*hh/i.height),hh),Image.LANCZOS)
ps=[r(im),r(fl),r(mini)]
tot=sum(p.width+24 for p in ps)+24
c=Image.new('RGB',(tot,hh+48),(43,43,43));x=24
for p in ps: c.paste(p,(x,24)); x+=p.width+24
c.save(dst,quality=88)
`, png, path.join(out, 'test-plissement.jpg'), String(W)]); } catch (e) { add('att', 'test du plissement non généré (PIL manquant)'); }
  add('info', 'test du plissement d’yeux : regarder `test-plissement.jpg` (net · flou · miniature). Le titre et l’action doivent encore ressortir flous.');

  await b.close();
  // Note
  const e = res.filter(r => r[0] === 'err').length, a = res.filter(r => r[0] === 'att').length;
  const note = Math.max(0, 100 - 15 * e - 4 * a);
  const ic = { ok: '✅', att: '⚠️ ', err: '❌', info: 'ℹ️ ' };
  const rap = [`# Contrôle visuel · ${path.basename(file)} (${mode}${mode === 'print' ? ` ${args[2]}×${args[3]} mm` : story ? ' story' : ' post'})`, '',
    `**Note : ${note}/100** · ${e} erreur(s) · ${a} point(s) d'attention`, '', ...res.map(r => `- ${ic[r[0]]} ${r[1]}`), '',
    `Verdict : ${e ? 'À CORRIGER avant envoi' : a ? 'correct, avec des points à vérifier' : 'CONFORME'}`].join('\n');
  fs.writeFileSync(path.join(out, 'rapport.md'), rap);
  console.log(rap); console.log('\nImages de contrôle : ' + out);
  process.exit(e ? 1 : 0);
})();
