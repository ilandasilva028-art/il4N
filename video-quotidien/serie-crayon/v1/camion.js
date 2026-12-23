// « Feu rouge » : un camion blanc ne dit rien, le crayon l'habille. Commerce « Tuyau & Fils » IMAGINAIRE. Pack Artisan 129 € lu sur le site le 23/12/2026.
import { M, C, W, H, E, prog, lerp, homo, prep, trace, kk, crayon, up, hand, pill, cam, pic, balai, offre, fin, FONTS, X0, bump } from '../commun.js';
import { T } from '../assets/traces.js'; import { G } from '../assets/geo.js';
const BLEU = '#1B3FCB', D = prep([...T.porte_g.map((l) => l.map(homo(G.porte_g))), ...T.porte_d.map((l) => l.map(homo(G.porte_d)))]);
const T1 = 3.1, T2 = 5.9, R = 6.0, P = 8.0, F = 11.1;
function feu(ctx, x, y, c) { ctx.save(); ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = `rgb(${c})`; ctx.beginPath(); ctx.arc(x, y, 27, 0, 7); ctx.fill(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(x, y, 6, x, y, 150); g.addColorStop(0, `rgba(${c},.55)`); g.addColorStop(1, `rgba(${c},0)`); ctx.fillStyle = g; ctx.fillRect(x - 150, y - 150, 300, 300); ctx.restore(); }
function draw(ctx, u, t, I) {
  if (t < P) {
    const vib = t < R + 0.3 ? 1 : 1 - prog(t, R + 0.3, R + 1), z = t < R ? lerp(1.09, 1.0, E.outCubic(prog(t, -0.7, 2.6))) + 0.05 * E.inOutSine(prog(t, 2.6, R)) : lerp(1.10, 1.0, E.outCubic(prog(t, R, P + 0.4)));
    cam(ctx, z, 1000, 1040, () => { pic(ctx, I.avant); const r = E.inOutCubic(prog(t, R - 0.1, R + 0.5)); if (t < R + 0.6) trace(ctx, D, kk(t, T1, T2), 4.5, BLEU); balai(ctx, I.apres, r); hand(ctx, 'Rien.', 330, 1110, 250, t, 1.55, 2.65, '#2b2a33'); feu(ctx, 1029, t < R + 0.42 ? 373 : 511, t < R + 0.42 ? '255,28,12' : '20,220,96'); crayon(ctx, D, t, T1, T2, BLEU); }, 0, vib * 2.2 * Math.sin(t * 58));
    const o = 2.65; up(ctx, 'Feu rouge.', X0, 300, 128, C.encre, t, -1, { out: o }); up(ctx, 'Vous lisez quoi ?', X0, 420, 92, C.encre, t, 0.6, { out: o });
    hand(ctx, 'Je prends', X0, 310, 150, t, T1 - 0.2, R - 0.15, C.encre); hand(ctx, 'mon crayon.', X0, 440, 150, t, T1 + 0.2, R - 0.15, C.encre);
    up(ctx, 'Là, on sait', X0, 300, 118, C.encre, t, R + 0.35); up(ctx, 'qui appeler.', X0, 420, 118, C.encre, t, R + 0.47); pill(ctx, 76, 1384);
  } else if (t < F) {
    const k = prog(t, P, F); cam(ctx, lerp(1.22, 1.12, E.outQuint(prog(t, P, P + 0.7))) + 0.07 * k, 520, 860, () => pic(ctx, I.pack), -20, 140);
    offre(ctx, t, P, { fond: '#0F1D5C', nom: 'Pack Artisan', prix: '129 €', detail: ['Logo, cartes', 'et plaquette'], taille: 116 }); pill(ctx, 76, 1404);
  } else fin(ctx, t, F, I.apres, 'Pose sur véhicule non comprise');
}
M.film({ fonts: FONTS, images: { avant: '../assets/van_avant.jpg', apres: '../assets/van_apres.jpg', pack: '../assets/pack.jpg' }, hits: [], samples: () => 2, draw });
