#!/usr/bin/env node
// Usage : node prospect.mjs sites.txt [resultat.csv]
// sites.txt : une adresse de site par ligne (celles que tu as trouvées toi-même sur Google Maps/Google).
// Pour chaque site : constats vérifiables + score + coordonnées publiées par l'entreprise sur son site.
import { readFile, writeFile } from 'node:fs/promises';
import { extraireContacts, evaluerSite, lienContact } from './lib/prospect.mjs';

const [, , entree, sortie = 'prospects.csv'] = process.argv;
if (!entree) {
  console.log('Usage : node prospect.mjs sites.txt [resultat.csv]');
  process.exit(1);
}

async function charger(url) {
  const r = await fetch(url, {
    headers: { 'user-agent': 'Mozilla/5.0 (compatible; verification-site-pro)' },
    redirect: 'follow',
    signal: AbortSignal.timeout(15000),
  });
  if (!r.ok) throw new Error('HTTP ' + r.status);
  return { html: await r.text(), url: r.url };
}

const csv = (v) => `"${String(v ?? '').replace(/"/g, '""')}"`;
const urls = (await readFile(entree, 'utf8'))
  .split(/\r?\n/)
  .map((l) => l.trim())
  .filter(Boolean)
  .map((u) => (/^https?:/i.test(u) ? u : 'https://' + u));

const lignes = [['site', 'score', 'constats', 'emails', 'telephones', 'erreur'].join(';')];
for (const u of urls) {
  try {
    const accueil = await charger(u);
    const { score, constats } = evaluerSite(accueil.html, accueil.url);
    const emails = new Set();
    const tels = new Set();
    let pages = [accueil.html];
    for (const l of lienContact(accueil.html, accueil.url)) {
      try {
        pages.push((await charger(l)).html);
      } catch {}
    }
    for (const h of pages) {
      const c = extraireContacts(h);
      c.emails.forEach((e) => emails.add(e));
      c.telephones.forEach((t) => tels.add(t));
    }
    lignes.push([csv(accueil.url), score, csv(constats.join(', ')), csv([...emails].join(' ')), csv([...tels].join(' ')), ''].join(';'));
    console.log(`${accueil.url} → score ${score}`);
  } catch (e) {
    lignes.push([csv(u), '', '', '', '', csv(e.message)].join(';'));
    console.log(`${u} → erreur ${e.message}`);
  }
  await new Promise((r) => setTimeout(r, 1500));
}
await writeFile(sortie, lignes.join('\n'));
console.log(`Résultat dans ${sortie} (trie par score décroissant dans ton tableur).`);
