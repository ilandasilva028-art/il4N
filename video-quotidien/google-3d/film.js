// « Un client vous cherche » : la recherche Google. Geste = LA LUMIÈRE DU CLIENT part de la recherche, hésite devant votre fiche éteinte et file chez le concurrent.
// Tout le décor vient de docs/blender_recherche.py (30 i/s) ; ici : titres, sous-titres, bouton. Commerces inventés.
import { W, H, prog, clamp, font, M } from './lib/kit.js';
import * as C from './lib/cosmos.js';
import { SUBS } from './subs.js';
import { K } from './temps.js';
const { N, AR } = C, T = K.T, NI = K.images, ECR = T[5];
const TITRES = [['Un client', 216, 122, -9, T[1] - 0.2], ['vous cherche', 340, 122, -9, T[1] - 0.2, N.sable], ['Prêt à acheter', 250, 116, K.pret, T[2] - 0.14], ['Il appelle', 216, 118, K.concurrent, T[3] - 0.2], ['le concurrent', 340, 118, K.concurrent + 0.1, T[3] - 0.2, N.sable], ['Pas de site', 250, 128, K.site, K.photos - 0.17], ['Pas de photos', 250, 122, K.photos, K.horaires - 0.15], ['Horaires faux', 250, 122, K.horaires, T[4] - 0.2], ['On corrige ça', 216, 116, T[4], ECR - 0.02], ['ensemble ?', 340, 118, T[4] + 0.3, ECR - 0.02, N.sable]];
let IM = {}, pt;
function draw(ctx, u, t) {
  const im = IM[`f${clamp(Math.round(t * 30), 0, NI - 1)}`]; ctx.fillStyle = '#050609'; ctx.fillRect(0, 0, W, H); if (im) ctx.drawImage(im, 0, 0, W, H);
  { pt ||= Object.assign(document.createElement('canvas'), { width: 216, height: 384 }); const q = pt.getContext('2d'); q.filter = 'brightness(.6) contrast(3) blur(4px)'; q.drawImage(ctx.canvas, 0, 0, 216, 384); ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = 0.09; ctx.drawImage(pt, 0, 0, W, H); ctx.restore(); } // halo léger
  const jour = 1 - 0.9 * prog(t, ECR - 0.1, ECR + 0.2);
  let g = ctx.createLinearGradient(0, 0, 0, 580); g.addColorStop(0, `rgba(5,6,10,${0.9 * jour})`); g.addColorStop(0.62, `rgba(5,6,10,${0.74 * jour})`); g.addColorStop(1, 'rgba(5,6,10,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, 580);
  const vc = Math.max(0, Math.min(1, (t - K.concurrent + 0.1) / 0.25, (T[3] + 0.05 - t) / 0.25)); if (vc > 0) { g = ctx.createLinearGradient(0, 0, 0, 640); g.addColorStop(0, `rgba(5,6,10,${0.96 * vc})`); g.addColorStop(0.66, `rgba(5,6,10,${0.94 * vc})`); g.addColorStop(1, 'rgba(5,6,10,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, 640); }
  g = ctx.createLinearGradient(0, 1340, 0, H); g.addColorStop(0, 'rgba(4,4,7,0)'); g.addColorStop(0.35, 'rgba(4,4,7,.6)'); g.addColorStop(1, 'rgba(4,4,7,.82)'); ctx.fillStyle = g; ctx.fillRect(0, 1340, W, H - 1340);
  if (t < ECR + 0.2) C.titres(ctx, t, TITRES, jour);
  const fin = t > ECR; C.mention(ctx, 'Exemple · commerce imaginaire', fin ? 1700 : 1672); C.appel(ctx, t, ECR, 'Écrivez-moi en privé', 1405); if (!fin) C.legende(ctx, t, SUBS, 1580); C.signature(ctx, t, ECR + 0.2, 1555);
}
await M.film({ fonts: [font(100, 600, 'Int'), AR(100)], images: Object.fromEntries(Array.from({ length: NI }, (_, i) => [`f${i}`, `img/f_${String(i).padStart(3, '0')}.jpg`])), hits: [], samples: () => 1, init: async (_, im) => { IM = im; }, draw });
