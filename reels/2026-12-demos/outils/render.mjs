// Rend un film image par image. Usage (dans reels/2026-12-demos) :
//   NODE_PATH=$(npm root -g) node outils/render.mjs <bistrot|coiffeur|macon|bonus> --planche   → planche contact (1 image toutes les 0,5 s) + evenements.json
//   NODE_PATH=$(npm root -g) node outils/render.mjs <film>                                 → toutes les images à 60 i/s dans <film>/images/
import { createRequire } from 'node:module';
import fs from 'node:fs';
import path from 'node:path';
import http from 'node:http';
const { chromium } = createRequire(import.meta.url)('playwright');
const film = process.argv[2], planche = process.argv.includes('--planche');
const ROOT = path.resolve('.');
// petit serveur local (fetch du piste.json)
const types = { '.html': 'text/html', '.json': 'application/json', '.jpg': 'image/jpeg', '.woff2': 'font/woff2', '.png': 'image/png' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); }); }).listen(0);
const port = srv.address().port;
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
const erreurs = []; page.on('pageerror', e => erreurs.push(e.message));
await page.goto(`http://localhost:${port}/outils/film.html?film=${film}`);
await page.evaluate(() => window.pret);
const duree = await page.evaluate(() => window.DUREE);
const dir = path.join(ROOT, film === 'bonus' ? 'bonus' : film);
fs.mkdirSync(dir, { recursive: true });
fs.writeFileSync(path.join(dir, 'evenements.json'), JSON.stringify(await page.evaluate(() => window.evenements())));
if (planche) {
  const out = path.join(dir, 'planche'); fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out);
  for (let t = 0; t < duree; t += 0.5) { await page.evaluate(x => window.render(x), t); await page.screenshot({ path: path.join(out, `t${t.toFixed(1).padStart(4, '0')}.jpg`), type: 'jpeg', quality: 80 }); }
  // images de bout : première et dernière (boucle)
  await page.evaluate(x => window.render(x), duree - 1 / 60); await page.screenshot({ path: path.join(out, 'zz_derniere.jpg'), type: 'jpeg', quality: 80 });
} else {
  const out = path.join(dir, 'images'); fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out);
  const N = Math.round(duree * 60);
  for (let i = 0; i < N; i++) { await page.evaluate(x => window.render(x), i / 60); await page.screenshot({ path: path.join(out, `f${String(i).padStart(4, '0')}.jpg`), type: 'jpeg', quality: 93 }); if (i % 120 === 0) process.stdout.write(`${film} ${i}/${N}\n`); }
}
console.log(film, planche ? 'planche' : 'images', 'ok', erreurs.length ? 'ERREURS ' + erreurs.join(' | ') : 'sans erreur JS');
await browser.close(); srv.close();
