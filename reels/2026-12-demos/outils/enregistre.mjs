// Enregistre de vraies interactions sur les pages de démo (téléphone 390×844, ×2), à 30 i/s « virtuelles ».
// Les animations CSS sont ralenties (CDP Animation.setPlaybackRate) pendant la capture, puis le temps est remis à l'échelle :
// le résultat est fidèle à ce qu'un visiteur voit, sans saccade due au temps de capture.
// Usage (racine du dépôt) : NODE_PATH=$(npm root -g) node reels/2026-12-demos/outils/enregistre.mjs bistrot|coiffeur|macon
import { createRequire } from 'node:module';
import fs from 'node:fs';
import path from 'node:path';
const { chromium } = createRequire(import.meta.url)('playwright');
const site = process.argv[2];
const OUT = path.resolve(`reels/2026-12-demos/${site}/capture`);
fs.rmSync(OUT, { recursive: true, force: true }); fs.mkdirSync(OUT, { recursive: true });
const RATE = 0.25, FPS = 30;
const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, hasTouch: true, isMobile: true });
const page = await ctx.newPage();
const erreurs = []; page.on('pageerror', e => erreurs.push(e.message));
await page.goto('file://' + path.resolve(`demos/${site}/index.html`));
await page.evaluate(() => document.fonts.ready);
await page.addStyleTag({ content: 'html{scroll-behavior:auto!important}' });
await page.waitForTimeout(1600); // l'accueil a fini d'apparaître avant la première image
const cdp = await ctx.newCDPSession(page);
await cdp.send('Animation.enable');
await cdp.send('Animation.setPlaybackRate', { playbackRate: RATE });
// les transitions déclenchées par JS (setTimeout) restent en temps réel : aucune dans ces pages

const frames = []; // {vt, file}
const taps = [];   // {t, x, y} en pixels CSS du téléphone
const marques = {}; // repères nommés -> temps
let vt = 0, n = 0;
async function shot() { const f = `r${String(n++).padStart(4, '0')}.jpg`; await page.screenshot({ path: path.join(OUT, f), type: 'jpeg', quality: 90 }); return f; }
// capture en temps réel ralenti pendant `dur` secondes virtuelles
async function vivre(dur) {
  const t0 = vt, r0 = Date.now();
  while (true) { const e = (Date.now() - r0) / 1000 * RATE; if (e >= dur) break; frames.push({ vt: t0 + e, file: await shot() }); }
  vt = t0 + dur;
}
async function tenir(dur) { frames.push({ vt, file: await shot() }); vt += dur; }
const ease = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
async function defiler(y, dur) {
  const y0 = await page.evaluate(() => scrollY), k = Math.round(dur * FPS);
  for (let i = 1; i <= k; i++) { await page.evaluate(v => scrollTo(0, v), y0 + (y - y0) * ease(i / k)); frames.push({ vt: vt + i / FPS, file: await shot() }); }
  vt += dur;
}
async function haut(sel) { return page.evaluate(s => { const el = document.querySelector(s); return el.getBoundingClientRect().top + scrollY; }, sel); }
async function toucher(sel, apres = 0.6) {
  const el = page.locator(sel).first();
  let b = await el.boundingBox();
  if (b.y < 90 || b.y + b.height > 700) { const y0 = await page.evaluate(() => scrollY); await defiler(y0 + b.y - 400, 0.45); b = await el.boundingBox(); }
  taps.push({ t: vt, x: b.x + b.width / 2, y: b.y + b.height / 2 });
  await vivre(0.18);            // le doigt arrive
  try { await el.tap({ timeout: 1500 }); } catch { await el.evaluate(e => e.click()); }
  await vivre(apres);
}
async function taper(sel, texte) { await page.locator(sel).first().tap(); for (const c of texte) { await page.keyboard.type(c); await vivre(0.07); } }
const marque = nom => { marques[nom] = +vt.toFixed(3); };

// ---------- scénarios ----------
const S = {
  async bistrot() {
    marque('accueil'); await vivre(1.2); await tenir(1.4);
    marque('carte'); await defiler((await haut('#carte')) - 60, 0.9); await vivre(0.3);
    await toucher('[data-tab=plats]', 0.7); await toucher('[data-tab=desserts]', 0.6);
    marque('resa'); await defiler((await haut('#form-resa')) + 150, 0.8);
    await toucher('#plus', 0.35); await toucher('#plus', 0.35);
    await toucher('#heures button:nth-of-type(7)', 0.45);
    await defiler((await haut('#envoyer')) - 520, 0.5);
    await toucher('#envoyer', 1.4);
  },
  async coiffeur() {
    marque('accueil'); await vivre(1.2); await tenir(1.4);
    marque('tarifs'); await defiler((await haut('#tarifs')) + 30, 1.0); await vivre(0.6);
    marque('rdv'); await defiler((await haut('#panneau')) - 70, 0.9); await vivre(0.2);
    await toucher('#choix button:nth-child(3)', 0.4); await toucher('#suite1', 0.6);
    await toucher('#jours button:nth-child(3)', 0.4);
    await toucher('#creneaux button:not([disabled]) >> nth=5', 0.4);
    await toucher('#suite2', 1.4);
  },
  async macon() {
    marque('accueil'); await vivre(1.2); await tenir(1.4);
    marque('real'); await defiler((await haut('#realisations')) - 10, 0.9); await vivre(0.2);
    await toucher('[data-f=terrasse]', 0.7);
    marque('devis'); await defiler((await haut('#form')) - 90, 0.9); await vivre(0.2);
    await toucher('#types button:nth-child(1)', 0.35); await toucher('#s1', 0.5);
    // curseur de surface : 20 → 45 m², valeur par valeur comme un doigt qui glisse
    for (let v = 25; v <= 45; v += 5) { await page.evaluate(x => { const r = document.getElementById('surface'); r.value = x; r.dispatchEvent(new Event('input')); }, v); await vivre(0.12); }
    await toucher('#s2', 0.5);
    await taper('#nom', 'Dominique'); await vivre(0.2);
    await toucher('#envoyer', 1.4);
  },
};
await S[site]();
// remise à 30 i/s : image la plus récente pour chaque instant
const total = vt, liste = [];
for (let i = 0, j = 0; i < Math.ceil(total * FPS); i++) { const t = i / FPS; while (j + 1 < frames.length && frames[j + 1].vt <= t) j++; liste.push(frames[j].file); }
fs.writeFileSync(path.join(OUT, 'piste.json'), JSON.stringify({ fps: FPS, duree: +total.toFixed(3), images: liste, taps, marques, largeur: 390, hauteur: 844 }));
console.log(site, 'durée', total.toFixed(2), 's,', frames.length, 'captures,', liste.length, 'images à 30 i/s, repères', JSON.stringify(marques), erreurs.length ? 'ERREURS ' + erreurs : 'sans erreur JS');
await browser.close();
