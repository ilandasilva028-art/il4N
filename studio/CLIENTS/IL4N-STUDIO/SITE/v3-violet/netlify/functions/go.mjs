/* /go/<id> : compte un clic puis redirige vers le lien de l'annonceur (liste fermée : annonceurs.json). */
import { getStore } from '@netlify/blobs';
import { trouver, estRobot, compter, avecUtm } from './lib/compteur.mjs';

export default async (req, context) => {
  const origin = new URL(req.url).origin;
  let annonceurs = [];
  try { annonceurs = (await (await fetch(`${origin}/annonceurs.json`)).json()).annonceurs; } catch (_) {}
  const a = trouver(annonceurs, context.params.id);
  if (!a) return Response.redirect(origin + '/page-blanche', 302);
  if (!estRobot(req.headers.get('user-agent'))) {
    try { await compter(getStore('clics'), a.id); } catch (_) { /* un compteur en panne ne doit jamais bloquer le clic */ }
  }
  return Response.redirect(avecUtm(a.lien), 302);
};
export const config = { path: '/go/:id' };
