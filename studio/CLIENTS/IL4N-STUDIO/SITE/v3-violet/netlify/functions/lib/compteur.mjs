/* Logique pure du compteur de clics (testable sans Netlify). */
const ROBOTS = /bot|crawl|spider|preview|facebookexternalhit|slurp|curl|wget|python|headless/i;

export const moisCourant = (d = new Date()) => d.toISOString().slice(0, 7); // ex. 2027-01

/* Trouve l'annonceur ; renvoie null si inconnu ou si le lien n'est pas un vrai http(s) (pas de redirection ouverte). */
export function trouver(annonceurs, id) {
  const a = (annonceurs || []).find(x => x.id === id);
  if (!a || !/^https:\/\//i.test(a.lien || '')) return null;
  return a;
}

/* Ajoute les repères de campagne : l'annonceur voit les visites venant de la page dans ses propres statistiques. */
export function avecUtm(lien) {
  const u = new URL(lien);
  u.searchParams.set('utm_source', 'il4nstudio');
  u.searchParams.set('utm_medium', 'page-blanche');
  return u.toString();
}

export const estRobot = ua => !ua || ROBOTS.test(ua);

/* +1 sur la clé « id:mois », avec nouvel essai si deux clics arrivent en même temps. */
export async function compter(store, id, mois = moisCourant()) {
  const cle = `${id}:${mois}`;
  for (let essai = 0; essai < 4; essai++) {
    const cur = await store.getWithMetadata(cle);
    const n = cur ? parseInt(cur.data, 10) || 0 : 0;
    const r = cur
      ? await store.set(cle, String(n + 1), { onlyIfMatch: cur.etag })
      : await store.set(cle, '1', { onlyIfNew: true });
    if (r.modified) return n + 1;
  }
  return null;
}

/* Résultat de store.list() + get → { id: { 'AAAA-MM': n } } */
export async function totaux(store) {
  const { blobs } = await store.list();
  const out = {};
  for (const b of blobs) {
    const [id, mois] = b.key.split(':');
    const v = parseInt(await store.get(b.key), 10) || 0;
    (out[id] ||= {})[mois] = v;
  }
  return out;
}
