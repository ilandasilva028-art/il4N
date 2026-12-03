// Contrôle d'une démo : captures ordinateur (1280) et téléphone (390), erreurs JS,
// texte < 16 px, cibles tactiles < 44 px, débordement horizontal.
// Usage : node demos/outils/controle.mjs demos/bistrot   (depuis la racine du dépôt)
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import path from 'node:path';
const dir = path.resolve(process.argv[2]);
const url = 'file://' + path.join(dir, 'index.html');
const browser = await chromium.launch();
let problemes = 0;
for (const [nom, w, h] of [['desktop', 1280, 800], ['mobile', 390, 844]]) {
  const page = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
  const erreurs = [];
  page.on('pageerror', e => erreurs.push(e.message));
  page.on('console', m => { if (m.type() === 'error') erreurs.push(m.text()); });
  await page.goto(url);
  await page.evaluate(() => document.fonts.ready);
  await page.addStyleTag({ content: 'html{scroll-behavior:auto!important}' });
  // déclencher les apparitions au défilement
  await page.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 300) { scrollTo(0, y); await new Promise(r => setTimeout(r, 40)); } scrollTo(0, 0); });
  await page.waitForTimeout(900);
  const r = await page.evaluate(() => {
    const petits = new Set(), cibles = new Set();
    for (const el of document.querySelectorAll('body *')) {
      const cs = getComputedStyle(el);
      if (cs.display === 'none' || cs.visibility === 'hidden') continue;
      const txt = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
      if (txt && parseFloat(cs.fontSize) < 15.5 && !el.closest('svg')) petits.add(`${el.tagName.toLowerCase()}.${el.className} ${cs.fontSize} « ${el.textContent.trim().slice(0, 30)} »`);
      if (el.matches('a,button,input,select') && !el.closest('nav')) { const b = el.getBoundingClientRect(); if (b.width && (b.height < 44 || b.width < 44)) cibles.add(`${el.tagName.toLowerCase()} ${Math.round(b.width)}×${Math.round(b.height)} « ${el.textContent.trim().slice(0, 24)} »`); }
    }
    return { petits: [...petits], cibles: [...cibles], deborde: document.documentElement.scrollWidth > innerWidth };
  });
  await page.screenshot({ path: path.join(dir, `capture-${nom}.png`), fullPage: true });
  await page.screenshot({ path: path.join(dir, `capture-${nom}-ecran.png`) });
  const n = erreurs.length + r.petits.length + r.cibles.length + (r.deborde ? 1 : 0);
  problemes += n;
  console.log(`${path.basename(dir)} ${nom} : ${n ? n + ' point(s)' : 'OK'}`);
  erreurs.forEach(e => console.log('  erreur JS :', e));
  r.petits.forEach(e => console.log('  texte < 16 px :', e));
  r.cibles.forEach(e => console.log('  cible < 44 px :', e));
  if (r.deborde) console.log('  débordement horizontal');
  await page.close();
}
await browser.close();
process.exit(problemes ? 1 : 0);
