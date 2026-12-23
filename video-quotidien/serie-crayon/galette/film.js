// « Vos galettes sont prêtes » : la galette se pose sur la vitrine, le crayon dessine l'affiche autour. Boulangerie IMAGINAIRE. Affiche 39 € lue sur le site le 23/12/2026.
import { M, C, W, H, E, prog, lerp, homo, prep, trace, kk, crayon, up, hand, pill, cam, pic, balai, offre, fin, FONTS, X0, bump, rrect, font, text, TI } from '../commun.js';
import { T } from '../assets/traces.js'; import { G } from '../assets/geo.js';
const h = homo(G.rois), D = prep(T.rois.map((l) => l.map(h))), CT = h([0.5, 916 / 1414]), LG = h([0.86, 916 / 1414])[0] - h([0.14, 916 / 1414])[0];
const S0 = 2.2, S1 = 3.0, T1 = 3.2, T2 = 5.5, R = 5.7, P = 7.7, F = 10.6;
function draw(ctx, u, t, I) {
  if (t < P) {
    const k = E.inOutCubic(prog(t, S0, S1)), z = t < R ? 1 + 0.05 * E.inOutSine(prog(t, S1, R)) : lerp(1.08, 1.0, E.outCubic(prog(t, R, P + 0.3)));
    cam(ctx, z, 540, 1000, () => {
      pic(ctx, I.avant); ctx.fillStyle = `rgba(17,16,24,${0.42 * prog(t, S1 - 0.3, S1)})`; ctx.fillRect(-60, -60, W + 120, H + 120); trace(ctx, D, kk(t, T1, T2), 4, C.craie);
      if (t < S1) { ctx.globalAlpha = 1 - E.inOutSine(prog(t, S0 + 0.1, S1 - 0.1)); const g = ctx.createRadialGradient(480, 1000, 100, 480, 1000, 1200); g.addColorStop(0, '#C62A4C'); g.addColorStop(1, '#7A1230'); ctx.fillStyle = g; ctx.fillRect(-60, -60, W + 120, H + 120); ctx.globalAlpha = 1; }
      if (t < R + 0.6) { const x = lerp(500, CT[0], k), y = lerp(1010, CT[1], k), s = lerp(lerp(1130, 1010, E.outCubic(prog(t, -0.5, 1.6))), LG, k) * (1 + 0.05 * bump(t, 1.1, 0.35)) / I.gal.width; ctx.save(); ctx.translate(x, y); ctx.rotate(lerp(-0.55, 0, E.outCubic(prog(t, -0.4, S1)))); ctx.scale(s, s); ctx.shadowColor = 'rgba(30,0,10,.55)'; ctx.shadowBlur = 60 * s; ctx.shadowOffsetY = 40 * s; ctx.drawImage(I.gal, -I.gal.width / 2, -I.gal.height / 2); ctx.restore(); }
      balai(ctx, I.apres, E.inOutCubic(prog(t, R - 0.1, R + 0.5))); crayon(ctx, D, t, T1, T2);
    });
    up(ctx, 'Vos galettes', X0, 270, 124, C.creme, t, -1, { out: S0 }); up(ctx, 'sont prêtes.', X0, 392, 124, C.creme, t, -1, { out: S0 }); const ba = E.outBack(prog(t, 1.0, 1.35)) * (1 - E.inCubic(prog(t, S0, S0 + 0.2))); if (ba > 0) { ctx.save(); ctx.translate(500, 1300); ctx.rotate(-0.05); ctx.scale(ba, ba); rrect(ctx, -440, -104, 880, 208, 104); ctx.fillStyle = '#fffdf8'; ctx.fill(); text(ctx, 'Votre affiche ?', 0, 40, font(112, 900, TI), '#7A1230', 'center', -5); ctx.restore(); }
    hand(ctx, 'Je prends', X0, 270, 150, t, S1, R - 0.15); hand(ctx, 'mon crayon.', X0, 400, 150, t, S1 + 0.35, R - 0.15);
    up(ctx, 'Là, on pousse', X0, 270, 112, C.creme, t, R + 0.35); up(ctx, 'la porte.', X0, 388, 112, C.creme, t, R + 0.47);
    if (t > S1) pill(ctx, 76, 1404);
  } else if (t < F) {
    cam(ctx, lerp(1.10, 1.0, E.outQuint(prog(t, P, P + 0.7))) + 0.05 * prog(t, P, F), 560, 900, () => pic(ctx, I.gros), -20, 330);
    offre(ctx, t, P, { fond: '#5E1024', h: 510, nom: 'Affiche A3 ou A2', prix: '39 €', detail: ['Fichier prêt', 'à imprimer'], taille: 100 }); pill(ctx, 76, 1404);
  } else fin(ctx, t, F, I.apres, 'Affiches, menus, flyers');
}
M.film({ fonts: FONTS, images: { avant: '../assets/boul_avant.jpg', apres: '../assets/boul_apres.jpg', gros: '../assets/gros_apres.jpg', gal: '../assets/galette_hd.png' }, hits: [], samples: () => 2, draw });
