#!/usr/bin/env node
// Génère, pour chaque entreprise du fichier de suivi, le premier message, 2 relances et le canal conseillé.
// Usage : node generer_messages.mjs mon-profil.json ../../reports/suivi-clermont.csv [sortie.md]
// Le premier message ne cite que des faits issus du registre officiel (nom, adresse, date d'ouverture) :
// il ne contient aucune affirmation à vérifier sur le site du commerce.
import { readFile, writeFile } from 'node:fs/promises';

const [, , fProfil, fSuivi, sortie = 'messages-clermont.md'] = process.argv;
if (!fProfil || !fSuivi) {
  console.log('Usage : node generer_messages.mjs mon-profil.json suivi.csv [sortie.md]');
  process.exit(1);
}
const p = JSON.parse(await readFile(fProfil, 'utf8'));
const requis = ['prenom', 'telephone', 'siret', 'lien_resto', 'lien_coiffure', 'prix_site', 'prix_mensuel'];
const manque = requis.filter((k) => !p[k] || (k === 'siret' && /^0+$/.test(String(p[k]).replace(/\s/g, ''))));
if (manque.length || /exemple/.test(p.lien_resto + p.lien_coiffure)) {
  console.error('Profil incomplet ou encore en exemple : renseigne ' + (manque.join(', ') || 'lien_resto et lien_coiffure (vrais liens)') + '.');
  process.exit(1);
}

const lire = (t) => {
  const [e, ...l] = t.trim().split(/\r?\n/);
  const c = e.split(';');
  return l.filter(Boolean).map((x) => Object.fromEntries(x.split(';').map((v, i) => [c[i], v])));
};
const lignes = lire(await readFile(fSuivi, 'utf8'));

const SECTEUR = {
  'restauration traditionnelle': { metier: 'restaurants', lien: p.lien_resto, plus: 'la carte, les horaires et un bouton pour réserver par téléphone' },
  'restauration rapide': { metier: 'restaurants', lien: p.lien_resto, plus: 'la carte, les horaires et un bouton d’appel pour les commandes' },
  'bar / café': { metier: 'bars et cafés', lien: p.lien_resto, plus: 'les horaires, la carte et les événements' },
  coiffure: { metier: 'salons de coiffure', lien: p.lien_coiffure, plus: 'les tarifs, les horaires et un bouton pour prendre rendez-vous' },
  'soins de beauté': { metier: 'instituts de beauté', lien: p.lien_coiffure, plus: 'les soins, les tarifs et un bouton pour prendre rendez-vous' },
};

const nettoyer = (nom) => {
  const m = nom.match(/^(.*?)\s*\((.*)\)\s*$/);
  if (!m) return nom.trim();
  const ens = m[2].trim();
  return ens && ens.toUpperCase() !== m[1].trim().toUpperCase() ? ens : m[1].trim();
};
const titre = (s) => s.toLowerCase().replace(/(^|[\s'-])\p{L}/gu, (m) => m.toUpperCase());
const rue = (adr) => titre(adr.replace(/\s*\d{5}.*$/, '').replace(/^.*?\bCHEZ\b.*?(?=\d)/i, '')).replace(/\b(Rue|Avenue|Boulevard|Place|Impasse|Cours|Allée|Chemin|Quai|Passage|Des|De|Du|La|Le|Les|Et|D'|L')\b/g, (m, w, o) => (o === 0 && !/^\d/.test(m) ? m : m.toLowerCase()));
const mois = ['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre'];
const dateFr = (iso) => { const [y, m] = iso.split('-'); return `${mois[Number(m) - 1]} ${y}`; };

const sortieMd = [`# Messages Clermont-Ferrand — générés le ${new Date().toISOString().slice(0, 10)}\n`,
  'Règles : un seul message par entreprise, 2 relances maximum, arrêt immédiat au premier « non » ou « stop ». Le premier message ne contient que des faits du registre officiel.\n',
  '**Canal :** passer en personne est toujours possible (lieu ouvert au public). Pour un nom de personne (entreprise individuelle), n’écris qu’à une adresse professionnelle publique, ou utilise le courrier.\n', '---\n'];
let n = 0;
for (const l of lignes) {
  const s = SECTEUR[l.activite];
  if (!s) continue;
  n++;
  const nom = titre(nettoyer(l.nom));
  const ind = /\(/.test(l.nom) || /^[A-ZÉÈ'-]+ [A-ZÉÈ'-]+$/.test(l.nom);
  const canal = ind ? 'visite en personne ou courrier (nom de personne)' : 'visite en personne, ou e-mail professionnel public';
  const msg = `Bonjour, je suis ${p.prenom}, je crée des sites pour les ${s.metier} de Clermont-Ferrand. J'ai vu que ${nom} a ouvert au ${rue(l.adresse)} (${dateFr(l.date_creation)}). Je propose un site avec ${s.plus} : ${p.prix_site} €, livré en 7 jours, maquette gratuite avant de payer, le site et le nom de domaine sont à vous. Exemple : ${s.lien} — Je peux en préparer une pour ${nom} ? ${p.prenom}, ${p.telephone}. Pour ne plus être contacté : répondez « stop ».`;
  sortieMd.push(`## ${n}. ${nom}
- **Activité :** ${l.activite} · **Adresse :** ${l.adresse} · **Canal conseillé :** ${canal}

**Message 1**
> ${msg}

**Relance 1 (jour 3 à 5)**
> Bonjour, j'ai préparé une idée de page d'accueil pour ${nom}. Je vous l'envoie ? — ${p.prenom}, ${p.telephone}

**Relance 2 (jour 10 à 14)**
> Un conseil gratuit : sur votre fiche Google, ajoutez vos horaires et 5 photos, cela attire plus de clients. Si vous voulez un site qui reprend tout, je suis disponible à ${p.prix_site} €. — ${p.prenom}

---
`);
}
sortieMd.push(`\n**Entreprise d'édition :** ${p.prenom}, micro-entrepreneur, SIRET ${p.siret}. Option Tranquillité : ${p.prix_mensuel} €/mois, sans engagement.\n`);
await writeFile(sortie, sortieMd.join('\n'));
console.log(`${n} jeu(x) de messages écrit(s) dans ${sortie}`);
