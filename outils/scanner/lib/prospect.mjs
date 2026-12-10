// Analyse rapide d'une page d'accueil pour décider si un site vaut une proposition,
// et extraction des coordonnées PROFESSIONNELLES publiées par l'entreprise sur son propre site.

const EMAIL = /[a-z0-9._%+-]+@[a-z0-9-]+(?:\.[a-z0-9-]+)*\.[a-z]{2,}/gi;
const TEL_FR = /(?:(?:\+|00)33\s?|0)[1-9](?:[\s.-]?\d{2}){4}/g;
const IGNORER = /^(?:noreply|no-reply|donotreply|wordpress|webmaster|sentry|example)@|\.(?:png|jpe?g|gif|svg|webp)$|@(?:sentry|example|wixpress|godaddy)\./i;

export function extraireContacts(html) {
  const emails = new Set();
  const tels = new Set();
  const sansScript = html.replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>/gi, ' ');
  for (const m of sansScript.matchAll(/mailto:([^"'?\s>]+)/gi)) emails.add(decodeURIComponent(m[1]).toLowerCase());
  for (const m of sansScript.matchAll(EMAIL)) emails.add(m[0].toLowerCase());
  for (const m of sansScript.matchAll(/tel:([+\d\s.()-]+)/gi)) tels.add(normaliserTel(m[1]));
  for (const m of sansScript.matchAll(TEL_FR)) tels.add(normaliserTel(m[0]));
  return {
    emails: [...emails].filter((e) => !IGNORER.test(e)),
    telephones: [...tels].filter((t) => t.length >= 10),
  };
}

export function normaliserTel(brut) {
  let t = brut.replace(/[^\d+]/g, '');
  if (t.startsWith('+33')) t = '0' + t.slice(3);
  else if (t.startsWith('0033')) t = '0' + t.slice(4);
  return t;
}

// Retourne des constats vérifiables et un score : plus il est haut, plus la refonte est justifiée.
export function evaluerSite(html, url) {
  const constats = [];
  let score = 0;
  const ajouter = (points, texte) => {
    score += points;
    constats.push(texte);
  };

  if (!/^https:/i.test(url)) ajouter(3, 'pas de HTTPS');
  if (!/<meta[^>]+name=["']viewport["']/i.test(html)) ajouter(3, 'pas adapté au mobile (balise viewport absente)');
  if (!/<title>\s*[^<\s][^<]*<\/title>/i.test(html)) ajouter(2, 'titre de page absent');
  if (!/<meta[^>]+name=["']description["']/i.test(html)) ajouter(1, 'description Google absente');
  if (!/href=["']tel:/i.test(html)) ajouter(2, 'pas de bouton « appeler » cliquable');
  if (!/<form[\s>]/i.test(html)) ajouter(1, 'pas de formulaire de contact ou de devis');
  if (/<(?:font|center|marquee|frameset)[\s>]/i.test(html)) ajouter(2, 'code très ancien (balises obsolètes)');
  const annees = [...html.matchAll(/(?:©|&copy;|copyright)[^<]{0,40}?(20\d{2})/gi)].map((m) => Number(m[1]));
  if (annees.length) {
    const derniere = Math.max(...annees);
    if (derniere <= new Date().getFullYear() - 3) ajouter(2, `pied de page daté (© ${derniere})`);
  }
  if (!/mentions\s+l[ée]gales/i.test(html)) ajouter(1, 'mentions légales introuvables');
  return { score, constats };
}

const RESEAUX = /^(?:[a-z0-9-]+\.)*(?:facebook|instagram|linktr|linkedin|tiktok|youtube)\.[a-z]+$/i;
const GRATUIT = /(?:wixsite\.com|jimdofree\.com|e-monsite\.com|over-blog|sitew\.(?:com|fr)|free\.fr|webnode|weebly\.com|blogspot\.com|googlesites|business\.site|mystrikingly\.com)$/i;
const ANNUAIRES = /(?:pagesjaunes|societe\.com|pappers|infogreffe|verif\.com|mappy|yelp|tripadvisor|doctolib)\./i;

// Catégorie d'hébergement : détermine quelle offre faire.
export function typeSite(url) {
  let h = '';
  try { h = new URL(url).hostname; } catch { return 'inconnu'; }
  if (ANNUAIRES.test(h)) return 'annuaire';
  if (RESEAUX.test(h)) return 'reseau_social';
  if (GRATUIT.test(h)) return 'gratuit';
  return 'domaine_propre';
}

// Détails techniques supplémentaires (CMS, version, poids, temps de réponse).
export function detailsTechniques(html, tempsMs) {
  const constats = [];
  let score = 0;
  const gen = html.match(/<meta[^>]+name=["']generator["'][^>]+content=["']([^"']+)/i);
  if (gen) {
    const wp = gen[1].match(/WordPress\s+(\d+)\.(\d+)/i);
    if (wp && Number(wp[1]) < 6) { score += 2; constats.push(`WordPress ${wp[1]}.${wp[2]} (version ancienne, risque de sécurité)`); }
  }
  if (/jquery[-.]?(?:1\.|2\.)\d/i.test(html)) { score += 1; constats.push('jQuery ancien'); }
  if (html.length > 400000) { score += 1; constats.push('page très lourde'); }
  if (tempsMs > 3000) { score += 2; constats.push(`chargement lent (${(tempsMs / 1000).toFixed(1)} s)`); }
  const imgs = [...html.matchAll(/<img\b[^>]*>/gi)].map((m) => m[0]);
  const sansAlt = imgs.filter((t) => !/\balt=["'][^"']+/i.test(t)).length;
  if (imgs.length >= 3 && sansAlt / imgs.length > 0.5) { score += 1; constats.push('images sans texte alternatif'); }
  if (/<title>\s*(?:accueil|home|index|untitled|sans titre)\s*<\/title>/i.test(html)) { score += 1; constats.push('titre de page générique'); }
  return { score, constats };
}

// Offre à proposer + message prêt à adapter, uniquement fondé sur les constats relevés.
export function proposition(type, score, constats) {
  if (type === 'annuaire') return { offre: 'ignorer', message: '' };
  if (type === 'reseau_social')
    return { offre: 'creation', message: 'Je vois que votre activité est présentée uniquement sur un réseau social. Un site à vous, avec un bouton d\'appel et vos réalisations, vous rendrait visible sur Google. Je peux vous envoyer une maquette gratuite.' };
  if (type === 'gratuit')
    return { offre: 'creation', message: 'Votre site est hébergé sur une adresse gratuite, ce qui rassure moins les clients et ressort mal sur Google. Je peux vous proposer un site à votre nom de domaine, avec maquette gratuite.' };
  if (score >= 6)
    return { offre: 'refonte', message: `En regardant votre site, j'ai relevé : ${constats.slice(0, 3).join(', ')}. Je propose une refonte en 7 jours avec maquette gratuite, sans engagement.` };
  if (score >= 3)
    return { offre: 'tranquillite', message: `Votre site fonctionne, mais j'ai relevé : ${constats.slice(0, 2).join(', ')}. Je peux m'en occuper (mises à jour, sauvegardes, petites modifications) pour un forfait mensuel simple, sans engagement.` };
  return { offre: 'tranquillite_legere', message: 'Votre site est en bon état. Si vous n\'avez pas le temps de le gérer, je peux m\'occuper des mises à jour et des modifications pour un forfait mensuel, sans engagement.' };
}

export function lienContact(html, base) {
  const liens = [];
  for (const m of html.matchAll(/<a[^>]+href=["']([^"'#]+)["'][^>]*>([^<]*)/gi)) {
    if (/contact|mentions|legal|a-propos|qui-sommes/i.test(m[1] + ' ' + m[2])) {
      try {
        liens.push(new URL(m[1], base).href);
      } catch {}
    }
  }
  return [...new Set(liens)].slice(0, 3);
}
