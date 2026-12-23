// « 18 h. Il faut des fleurs. » : le crayon dessine le site dans le téléphone, les fleurs s'ouvrent. Fleuriste « Pivoine » IMAGINAIRE. Site 290 € + gestion 100 €/an lus sur le site le 23/12/2026.
import { M, C, W, H, E, prog, lerp, homo, prep, trace, kk, crayon, up, hand, pill, cam, pic, off, offre, fin, FONTS, X0, bump, TAU } from '../commun.js';
import { T } from '../assets/traces.js'; import { G } from '../assets/geo.js';
const Q = G.ecran, h = homo(Q), D = prep(T.pivoine_ecran.map((l) => l.map(h))), VERT = '#20402F';
const T1 = 2.9, T2 = 5.5, R = 5.6, P = 7.6, F = 11.1;
function ecran(ctx, im, y0) { const n = 134, sh = 1690 / n; for (let i = 0; i < n; i++) { const a = h([0, i / n]), b = h([1, i / n]), c = h([0, (i + 1) / n]); ctx.drawImage(im, 0, y0 + i * sh, 780, sh, a[0], a[1], b[0] - a[0], c[1] - a[1] + 0.7); } }
function draw(ctx, u, t, I) {
  if (t < P) {
    const z = t < R ? lerp(1.14, 1.0, prog(t, -0.6, 2.6)) + 0.06 * E.inOutSine(prog(t, 2.6, R)) : lerp(1.10, 1.0, E.outCubic(prog(t, R, P)));
    cam(ctx, z, 540, 930, () => {
      pic(ctx, I.avant); if (t > 2.5) { ctx.fillStyle = `rgba(27,29,38,${prog(t, 2.5, 2.8)})`; ctx.beginPath(); Q.forEach((p, i) => ctx[i ? 'lineTo' : 'moveTo'](...p)); ctx.fill(); }
      if (t < R + 0.7) trace(ctx, D, kk(t, T1, T2), 3.6);
      const r = E.inOutCubic(prog(t, R - 0.1, R + 0.9)); if (r > 0) { const [c, g] = off('fl'); pic(g, I.apres); if (r < 1) { g.globalCompositeOperation = 'destination-in'; g.fillStyle = '#000'; g.beginPath(); for (let i = 0; i <= 240; i++) { const a = i / 240 * TAU, q = 1300 * r * (1 + 0.16 * Math.abs(Math.sin(a * 4 + r * 1.5))); g.lineTo(540 + Math.cos(a) * q, 930 + Math.sin(a) * q); } g.fill(); } ctx.drawImage(c, 0, 0); }
      crayon(ctx, D, t, T1, T2);
    });
    if (t > R && t < P) for (let i = 0; i < 9; i++) { const a = i * 0.7 + 0.3, k = E.outCubic(prog(t, R + 0.05, R + 1.5)), d = 150 + k * (620 + 190 * Math.sin(i * 2.3)), s = 0.13 + 0.05 * Math.sin(i * 1.9); ctx.save(); ctx.globalAlpha = Math.min(1, prog(t, R, R + 0.12) * 1.2) * (1 - prog(t, R + 0.8, R + 1.4)); ctx.translate(540 + Math.cos(a) * d, 930 + Math.sin(a) * d * 1.3 + 160 * k * k); ctx.rotate(a + k * 3); ctx.scale(s, s); ctx.drawImage(I.fleur, -450, -450); ctx.restore(); }
    if (t < 2.7) [[880, -0.68, 0.62, 0.9, 640], [900, -0.05, 0.54, -1.1, 420], [935, 0.62, 0.42, 0.8, 0], [915, 1.3, 0.46, -0.9, 0]].forEach(([x, t0, s, r, dr]) => { const d = t - t0, y = -260 + 1050 * d + 260 * d * d; if (d < 0 || y > 2300) return; ctx.save(); ctx.globalAlpha = 1 - prog(t, 2.45, 2.7); ctx.translate(x - dr * E.inOutSine(prog(d, 0.55, 1.15)), y); ctx.rotate(r * d * 1.6); ctx.scale(s, s); ctx.shadowColor = 'rgba(0,0,0,.5)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 50; ctx.drawImage(I.fleur, -450, -450); ctx.restore(); });
    const o = 2.4; up(ctx, '18 h.', X0, 290, 150, '#ffd08a', t, -1, { out: o }); up(ctx, 'Il faut des fleurs', X0, 388, 88, C.creme, t, 0.35, { out: o }); up(ctx, 'pour ce soir.', X0, 478, 88, C.creme, t, 0.5, { out: o }); hand(ctx, 'Et vous, on vous voit ?', X0, 1440, 108, t, 1.25, o);
    hand(ctx, 'Je prends', X0, 310, 150, t, T1 - 0.3, R - 0.15); hand(ctx, 'mon crayon.', X0, 440, 150, t, T1 + 0.1, R - 0.15);
    if (t > R) { ctx.save(); ctx.globalAlpha = prog(t, R + 0.2, R + 0.5); const g = ctx.createLinearGradient(0, 0, 0, 560); g.addColorStop(0, 'rgba(32,18,18,.92)'); g.addColorStop(0.72, 'rgba(32,18,18,.72)'); g.addColorStop(1, 'rgba(32,18,18,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, 560); ctx.restore(); }
    up(ctx, 'Là, on voit', X0, 300, 118, C.creme, t, R + 0.4); up(ctx, 'vos fleurs.', X0, 420, 118, C.creme, t, R + 0.52); if (t > 2.7) pill(ctx, 76, 1404);
  } else if (t < F) {
    const s = lerp(1.0, 1.5, E.inOutCubic(prog(t, P - 0.35, P + 0.45))) + 0.03 * prog(t, P, F), y = 1010 * E.inOutCubic(prog(t, P + 1.5, P + 2.7));
    cam(ctx, s, 540, 530, () => { pic(ctx, I.apres); ctx.save(); ctx.beginPath(); Q.forEach((p, i) => ctx[i ? 'lineTo' : 'moveTo'](...p)); ctx.clip(); ecran(ctx, I.page, y); ctx.restore(); const [bx, by] = h([0.5, 1395 / 1690]), k = prog(t, P + 0.85, P + 1.35); if (k > 0 && k < 1) { ctx.globalAlpha = 1 - k; ctx.strokeStyle = '#C2264F'; ctx.lineWidth = 7; ctx.beginPath(); ctx.arc(bx, by, 16 + 74 * k, 0, TAU); ctx.stroke(); ctx.globalAlpha = 1; } }, -20, 20);
    offre(ctx, t, P, { fond: VERT, h: 510, nom: 'Site internet', prix: '290 €', detail: ['Gestion en option', '100 €/an'], taille: 116 }); pill(ctx, 76, 1404);
  } else fin(ctx, t, F, I.apres, 'Vous validez avant de payer');
}
M.film({ fonts: FONTS, images: { avant: '../assets/tel_avant.jpg', apres: '../assets/tel_apres.jpg', page: '../assets/pivoine.png', fleur: '../assets/fleur.png' }, hits: [], samples: () => 2, draw });
