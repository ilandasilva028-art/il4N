/* Aperçu « votre logo sur la Page Blanche » pour un commerçant (à montrer sur téléphone, NON publié).
   Usage : NODE_PATH=$(npm root -g) node apercu_commerce.cjs logo.png "Nom du commerce" [zone 1-41] [sortie.png]
   Le logo est utilisé tel quel (jamais modifié). Une mention « Aperçu · non publié » est ajoutée sur l'image. */
const { chromium } = require('playwright'); const http = require('http'), fs = require('fs'), path = require('path');
const [logo, nom, zone = '12', sortie = 'apercu.png'] = process.argv.slice(2);
if (!logo || !nom || !fs.existsSync(logo)) { console.error('Usage : node apercu_commerce.cjs logo.png "Nom" [zone] [sortie.png]'); process.exit(1) }
const root = path.join(__dirname, '..', 'PAGE-BLANCHE-WEB');
const types = { '.html': 'text/html', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml' };
const srv = http.createServer((q, r) => {
  const u = q.url.split('?')[0];
  if (u === '/annonceurs.json') { r.writeHead(200, { 'content-type': 'application/json' }); return r.end(JSON.stringify({ annonceurs: [{ id: 'apercu', zone: +zone, nom, logo: 'apercu-logo' + path.extname(logo), lien: 'https://exemple.invalid/', fondateur: false, une: false }] })) }
  if (u.startsWith('/apercu-logo')) { r.writeHead(200, { 'content-type': types[path.extname(logo)] || 'image/png' }); return r.end(fs.readFileSync(logo)) }
  const p = path.join(root, u === '/' ? 'index.html' : u); if (!fs.existsSync(p)) { r.writeHead(404); return r.end() }
  r.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); r.end(fs.readFileSync(p));
}).listen(0, async () => {
  const b = await chromium.launch(); const c = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
  const p = await c.newPage(); await p.goto(`http://localhost:${srv.address().port}/`); await p.waitForTimeout(700);
  const ok = await p.evaluate(async (z) => { const el = ZONES[z - 1]?.el; if (!el) return false; el.scrollIntoView({ block: 'center', behavior: 'instant' }); return true }, +zone);
  if (!ok) { console.error('Zone inconnue (1 à 41)'); process.exit(1) }
  await p.waitForTimeout(1800);
  await p.evaluate((z) => { ZONES[z - 1].el.querySelector('a.pris').style.boxShadow = '0 0 0 3px #b860ff, 0 0 24px #b860ff';
    const d = document.createElement('div'); d.textContent = 'Aperçu · non publié'; d.style.cssText = 'position:fixed;left:50%;bottom:12px;transform:translateX(-50%);background:#07060a;color:#d6a96a;font:800 13px Inter,sans-serif;padding:8px 14px;border-radius:99px;z-index:99'; document.body.appendChild(d);
    document.getElementById('barre-fixe').style.display = 'none' }, +zone);
  await p.screenshot({ path: sortie }); console.log('→ ' + sortie); await b.close(); srv.close();
});
