/* /stats?cle=… : clics par annonceur et par mois (réservé à Ilan : variable STATS_KEY dans Netlify). */
import { getStore } from '@netlify/blobs';
import { totaux } from './lib/compteur.mjs';

export default async (req) => {
  const cle = new URL(req.url).searchParams.get('cle');
  if (!process.env.STATS_KEY || cle !== process.env.STATS_KEY) return new Response('Non autorisé', { status: 401 });
  return Response.json(await totaux(getStore('clics')), { headers: { 'cache-control': 'no-store' } });
};
export const config = { path: '/stats' };
