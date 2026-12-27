// « Se lit de loin » : l'affiche du réveillon. Geste = RECULER. Le papier scotché devient illisible, la vraie affiche reste lisible, les vaisseaux s'arrêtent.
// Tout le décor vient de docs/blender_reveillon.py (30 i/s) ; ici : titres, sous-titres, bouton. Restaurant, menu et prix du repas inventés.
import { W, H, E, prog, clamp, font, M } from './lib/kit.js';
import * as C from './lib/cosmos.js';
import { SUBS } from './subs.js';
import { V, MOTS } from './voix.js';
const { N, AR } = C, T = V.map((v) => v[0]), DUR = V.at(-1)[1] + 1.7, dit = (m, d, a = 0) => MOTS.find(([w, t]) => w.startsWith(m) && t >= a - 0.05)?.[1] ?? d;
const ME = dit('menu', T[3] + 0.2, T[3]) - 0.06, HE = dit("l'heure", T[3] + 0.8, T[3]) - 0.06, PR = dit('prix', T[3] + 1.4, T[3]) - 0.06, ECR = dit('écrivez', T[5] + 1.2, T[5]) - 0.1, NI = 372;
const TITRES = [['Votre réveillon', 216, 112, -9, T[1] - 0.2], ['se voit ?', 340, 118, -9, T[1] - 0.2, N.sable], ['Personne', 216, 116, T[1] + 0.25, T[2] - 0.16], ['ne s’arrête', 340, 116, T[1] + 0.35, T[2] - 0.16, N.sable], ['Une affiche', 216, 112, T[2] + 0.05, T[3] - 0.2], ['se lit de loin', 340, 116, T[2] + 0.2, T[3] - 0.2, N.sable], ['Le menu', 250, 128, ME, HE - 0.12], ['L’heure', 250, 128, HE, PR - 0.12], ['Le prix', 250, 128, PR, T[4] - 0.24], ['Affiche A3 ou A2', 216, 92, T[4], T[5] - 0.2], ['prête à imprimer', 326, 96, T[4] + 0.12, T[5] - 0.2, N.sable], ['Une salle', 200, 112, T[5], ECR - 0.02], ['à remplir ?', 324, 116, T[5] + 0.08, ECR - 0.02, N.sable]];
let IM = {}, pt;
function draw(ctx, u, t) {
  const im = IM[`f${clamp(Math.round(t * 30), 0, NI - 1)}`]; ctx.fillStyle = '#050609'; ctx.fillRect(0, 0, W, H); if (im) ctx.drawImage(im, 0, 0, W, H); // halo : les lumières débordent un peu
  { pt ||= Object.assign(document.createElement('canvas'), { width: 216, height: 384 }); const q = pt.getContext('2d'); q.filter = 'brightness(.62) contrast(3) blur(4px)'; q.drawImage(ctx.canvas, 0, 0, 216, 384); ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = 0.1 + 0.05 * prog(t, T[4], T[4] + 0.4); ctx.drawImage(pt, 0, 0, W, H); ctx.restore(); }
  const pres = prog(t, T[3] + 0.1, T[3] + 0.4) * (1 - prog(t, T[4] - 0.2, T[4] + 0.1)); // affiche de près : le haut s'assombrit pour le titre
  const jour = 1 - 0.9 * prog(t, ECR - 0.1, ECR + 0.2); // fin : plus de titre, le néon reprend sa lumière
  let g = ctx.createLinearGradient(0, 0, 0, 560); g.addColorStop(0, `rgba(5,6,10,${(0.72 + 0.2 * pres) * jour})`); g.addColorStop(0.6, `rgba(5,6,10,${(0.42 + 0.42 * pres) * jour})`); g.addColorStop(1, 'rgba(5,6,10,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, 560);
  g = ctx.createLinearGradient(0, 1300, 0, H); g.addColorStop(0, 'rgba(4,4,7,0)'); g.addColorStop(1, 'rgba(4,4,7,.72)'); ctx.fillStyle = g; ctx.fillRect(0, 1300, W, H - 1300);
  if (t < ECR + 0.2) C.titres(ctx, t, TITRES, jour); const fin = t > ECR; C.mention(ctx, 'Exemple · commerce imaginaire', fin ? 1700 : 1672); C.appel(ctx, t, ECR, 'Écrivez-moi en privé', 1405); if (!fin) C.legende(ctx, t, SUBS, 1580); /* à la fin, le bouton dit les mêmes mots */ C.signature(ctx, t, ECR + 0.2, 1555);
}
await M.film({ fonts: [font(100, 600, 'Int'), AR(100)], images: Object.fromEntries(Array.from({ length: NI }, (_, i) => [`f${i}`, `img/f_${String(i).padStart(3, '0')}.jpg`])), hits: [], samples: () => 1, init: async (_, im) => { IM = im; }, draw });
