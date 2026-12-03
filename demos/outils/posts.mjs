// Visuels de post 1080×1350 « exemple de site » à partir des vraies pages.
// 1) capture chaque site (ordinateur 1280×800, téléphone 390×844 en ×3), 2) compose le post, 3) exporte demos/post-<site>.png
// Usage (racine du dépôt) : NODE_PATH=$(npm root -g) node demos/outils/posts.mjs
import { createRequire } from 'node:module';
import path from 'node:path';
import fs from 'node:fs';
const { chromium } = createRequire(import.meta.url)('playwright');
const D = path.resolve('demos');
const SITES = [
  { k: 'bistrot', metier: 'Restaurant', nom: 'Le Petit Bistrot', ac: '#b4452c', titre: 'Votre carte,<br>sur le téléphone<br>de vos <em>clients.</em>', plus: 'Carte en onglets · plat du jour · réservation' },
  { k: 'coiffeur', metier: 'Salon de coiffure', nom: 'Atelier Ondine', ac: '#c9a46a', titre: 'Vos rendez-vous,<br>pris en ligne,<br><em>même la nuit.</em>', plus: 'Tarifs clairs · choix du créneau · avant / après' },
  { k: 'macon', metier: 'Artisan du bâtiment', nom: 'Maçonnerie Marin', ac: '#e8731c', titre: 'Vos chantiers<br>en vitrine, le devis<br><em>en un clic.</em>', plus: 'Réalisations · 4 étapes · devis guidé' },
];
const browser = await chromium.launch();
async function shoot(file, w, h, scale, out) {
  const p = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: scale });
  await p.goto('file://' + file);
  await p.evaluate(() => document.fonts.ready);
  await p.addStyleTag({ content: '.rv{opacity:1!important;transform:none!important;transition:none!important}' });
  await p.waitForTimeout(300);
  await p.screenshot({ path: out });
  await p.close();
}
for (const s of SITES) {
  const dir = path.join(D, s.k), tmp = path.join(D, 'outils', 'posts');
  fs.mkdirSync(tmp, { recursive: true });
  await shoot(path.join(dir, 'index.html'), 1280, 800, 1, path.join(tmp, `${s.k}-desktop.png`));
  await shoot(path.join(dir, 'index.html'), 390, 844, 3, path.join(tmp, `${s.k}-mobile.png`));
  const html = `<!doctype html><meta charset="utf-8"><style>
@font-face{font-family:Inter;font-weight:500;src:url(../fonts/inter-latin-500-normal.woff2)}
@font-face{font-family:Inter;font-weight:700;src:url(../fonts/inter-latin-700-normal.woff2)}
@font-face{font-family:Inter;font-weight:800;src:url(../fonts/inter-latin-800-normal.woff2)}
@font-face{font-family:Inter;font-weight:900;src:url(../fonts/inter-latin-900-normal.woff2)}
@font-face{font-family:Gelasio;font-style:italic;font-weight:500;src:url(../fonts/gelasio-latin-500-italic.woff2)}
*{box-sizing:border-box;margin:0}
body{width:1080px;height:1350px;background:#111018;color:#f4f0e8;font-family:Inter;position:relative;overflow:hidden}
.halo{position:absolute;width:980px;height:980px;border-radius:50%;background:radial-gradient(circle,${s.ac}55,transparent 65%);right:-330px;top:300px}
.tag{position:absolute;left:72px;top:70px;font:800 24px Inter;letter-spacing:.18em;text-transform:uppercase;color:#d6a96a}
h1{position:absolute;left:72px;top:120px;font:900 70px/1.04 Inter;letter-spacing:-.02em}
h1 em{font:italic 500 74px Gelasio;color:#d6a96a;letter-spacing:0}
.plus{position:absolute;left:72px;top:385px;font:700 27px Inter;color:#f4f0e8b3}
.browser{position:absolute;left:72px;top:470px;width:700px;border-radius:16px;overflow:hidden;background:#fff;box-shadow:0 40px 80px -20px #000}
.bar{height:40px;background:#e6e2dc;display:flex;align-items:center;gap:8px;padding:0 16px}.bar i{width:12px;height:12px;border-radius:50%;background:#bbb}
.browser img{display:block;width:100%}
.phone{position:absolute;right:64px;top:450px;width:330px;border-radius:52px;background:#0b0a0e;padding:13px;box-shadow:0 40px 90px -10px #000,0 0 0 2px #ffffff22}
.phone img{display:block;width:100%;border-radius:40px}
.ex{position:absolute;left:72px;top:965px;font:800 22px Inter;letter-spacing:.12em;text-transform:uppercase;border:2px solid #f4f0e866;padding:10px 20px;border-radius:50px}
.nom{position:absolute;left:72px;top:1030px;max-width:610px;font:700 27px/1.3 Inter;color:#f4f0e8cc}
.cta{position:absolute;left:64px;right:64px;bottom:60px;background:#d6a96a;color:#111018;border-radius:26px;padding:28px 34px;display:flex;justify-content:space-between;align-items:center}
.cta b{font:900 40px/1.05 Inter;letter-spacing:-.01em}.cta b small{display:block;font:700 24px Inter;margin-top:6px}
.cta span{font:800 28px Inter;background:#111018;color:#f4f0e8;border-radius:18px;padding:18px 22px}
</style><body><div class="halo"></div>
<p class="tag">Exemple de site · ${s.metier}</p><h1>${s.titre}</h1><p class="plus">${s.plus}</p>
<div class="browser"><div class="bar"><i></i><i></i><i></i></div><img src="${s.k}-desktop.png"></div>
<div class="phone"><img src="${s.k}-mobile.png"></div>
<p class="ex">Exemple · commerce imaginaire</p><p class="nom">« ${s.nom} » · maquette il4n Studio</p>
<div class="cta"><b>Votre site dès 261 €<small>jusqu'au 31/12 · vous validez avant de payer</small></b><span>Écrivez-moi ↗</span></div>
</body>`;
  const f = path.join(tmp, `post-${s.k}.html`);
  fs.writeFileSync(f, html);
  const p = await browser.newPage({ viewport: { width: 1080, height: 1350 } });
  await p.goto('file://' + f); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
  await p.screenshot({ path: path.join(D, `post-${s.k}.png`) });
  await p.close();
  console.log('post', s.k, 'ok');
}
await browser.close();
