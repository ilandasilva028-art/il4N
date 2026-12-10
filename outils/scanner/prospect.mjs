#!/usr/bin/env node
// Usage : node prospect.mjs sites.txt [prospects.csv] [--min-score N] [--avec-contact] [--simultane N]
// sites.txt : une adresse par ligne (trouvées par toi). Génère un CSV trié par pertinence
// et un fichier .md avec un message suggéré par entreprise (fondé sur les constats relevés).
import { readFile, writeFile } from 'node:fs/promises';
import { extraireContacts, evaluerSite, lienContact, typeSite, detailsTechniques, proposition } from './lib/prospect.mjs';
import { analyserRobots, cheminAutorise } from './lib/robots.mjs';

const args = process.argv.slice(2);
const opt = (nom, def) => { const i = args.indexOf(nom); if (i < 0) return def; const v = args[i + 1]; args.splice(i, 2); return v; };
const flag = (nom) => { const i = args.indexOf(nom); if (i < 0) return false; args.splice(i, 1); return true; };
const minScore = Number(opt('--min-score', 0));
const simultane = Number(opt('--simultane', 3));
const avecContact = flag('--avec-contact');
const [entree, sortie = 'prospects.csv'] = args;
if (!entree) {
  console.log('Usage : node prospect.mjs sites.txt [prospects.csv] [--min-score N] [--avec-contact] [--simultane N]');
  process.exit(1);
}

const UA = 'Mozilla/5.0 (compatible; verification-site-pro)';
async function charger(url) {
  const t0 = Date.now();
  const r = await fetch(url, { headers: { 'user-agent': UA }, redirect: 'follow', signal: AbortSignal.timeout(15000) });
  if (!r.ok) throw new Error('HTTP ' + r.status);
  return { html: await r.text(), url: r.url, temps: Date.now() - t0 };
}
async function robotsOk(url) {
  try {
    const u = new URL(url);
    const r = await fetch(u.origin + '/robots.txt', { headers: { 'user-agent': UA }, signal: AbortSignal.timeout(8000) });
    if (!r.ok) return true;
    return cheminAutorise(analyserRobots(await r.text()), u.pathname || '/');
  } catch { return true; }
}

const normalise = (u) => (/^https?:/i.test(u) ? u : 'https://' + u);
const vus = new Set();
const urls = (await readFile(entree, 'utf8')).split(/\r?\n/).map((l) => l.trim()).filter((l) => l && !l.startsWith('#')).map(normalise)
  .filter((u) => { try { const h = new URL(u).hostname.replace(/^www\./, ''); if (vus.has(h)) return false; vus.add(h); return true; } catch { return false; } });

async function analyser(u) {
  const type = typeSite(u);
  if (type === 'annuaire') return { site: u, type, erreur: 'annuaire : ignoré' };
  if (type === 'reseau_social') {
    const p = proposition(type, 0, []);
    return { site: u, type, score: 8, constats: ['présence uniquement sur un réseau social'], emails: [], tels: [], ...p };
  }
  if (!(await robotsOk(u))) return { site: u, type, erreur: 'exclu par robots.txt' };
  const a = await charger(u);
  const base = evaluerSite(a.html, a.url);
  const tech = detailsTechniques(a.html, a.temps);
  const constats = [...base.constats, ...tech.constats];
  const score = base.score + tech.score + (type === 'gratuit' ? 4 : 0);
  if (type === 'gratuit') constats.push('adresse de site gratuite');
  const emails = new Set(), tels = new Set();
  for (const h of [a.html, ...(await Promise.all(lienContact(a.html, a.url).map((l) => charger(l).then((x) => x.html).catch(() => ''))))]) {
    const c = extraireContacts(h);
    c.emails.forEach((e) => emails.add(e));
    c.telephones.forEach((t) => tels.add(t));
  }
  return { site: a.url, type, score, constats, emails: [...emails], tels: [...tels], ...proposition(type, score, constats) };
}

const resultats = [];
let i = 0;
async function ouvrier() {
  while (i < urls.length) {
    const u = urls[i++];
    try { resultats.push(await analyser(u)); } catch (e) { resultats.push({ site: u, erreur: e.message }); }
    console.log(`[${resultats.length}/${urls.length}] ${u}`);
    await new Promise((r) => setTimeout(r, 1000));
  }
}
await Promise.all(Array.from({ length: Math.max(1, simultane) }, ouvrier));

const gardes = resultats
  .filter((r) => r.erreur || ((r.score ?? 0) >= minScore && (!avecContact || r.emails.length || r.tels.length)))
  .sort((a, b) => (b.score ?? -1) - (a.score ?? -1));
const q = (v) => `"${String(v ?? '').replace(/"/g, '""')}"`;
const csv = ['site;type;score;offre;constats;emails;telephones;erreur', ...gardes.map((r) =>
  [q(r.site), r.type ?? '', r.score ?? '', r.offre ?? '', q((r.constats ?? []).join(', ')), q((r.emails ?? []).join(' ')), q((r.tels ?? []).join(' ')), q(r.erreur)].join(';'))].join('\n');
await writeFile(sortie, csv);

const md = ['# Messages suggérés (à relire et personnaliser avant tout envoi)\n',
  'Chaque message ne cite que des constats relevés par l\'outil. Vérifie-les à la main sur le site avant de les utiliser. Une seule relance, et arrête-toi au premier refus.\n',
  ...gardes.filter((r) => r.message).map((r, n) => `## ${n + 1}. ${r.site} — score ${r.score} — offre : ${r.offre}\n- Contact public : ${[...r.emails, ...r.tels].join(' · ') || 'non trouvé'}\n- Constats : ${r.constats.join(', ') || '—'}\n\n> Bonjour, ${r.message}\n`)].join('\n');
await writeFile(sortie.replace(/\.csv$/i, '') + '.md', md);
console.log(`\n${gardes.length} ligne(s) → ${sortie} et ${sortie.replace(/\.csv$/i, '')}.md`);
