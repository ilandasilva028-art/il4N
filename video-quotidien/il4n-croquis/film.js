// il4n Studio — « Votre vitrine ne le dit pas ». Croquis au crayon sur la photo, puis résultat réel. 120 bpm, 34 temps (17 s).
// Commerce « Pois Chiche » IMAGINAIRE (étiqueté à l'écran). Tarifs lus sur il4nstudio.netlify.app le 23/12/2026.
import * as M from './lib/motion.js';
import { T as TR, P, E as SIGN } from './assets/traces.js';
const { W, H, E, prog, lerp, clamp, font, text, fill, rrect, bump, springU, SPRING, TAU } = M;
const C = { nuit: '#111018', creme: '#fffdf8', or: '#d6a96a', encre: '#17131d', craie: '#fffaf0' };
const TI = 'Titre', S = 'Texte', MA = 'Main', X0 = 76;
const TL = { b: 5, c: 13, d: 17, d2: 20, e: 23, e2: 25.2, f: 28.4 };
const pool = {}; const off = (k) => { if (!pool[k]) { const c = document.createElement('canvas'); c.width = W; c.height = H; pool[k] = c; } const g = pool[k].getContext('2d'); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1; g.clearRect(0, 0, W, H); return [pool[k], g]; };
// ---- tracés : homographie du visuel à plat vers l'image
function homo(q) { const [[x0, y0], [x1, y1], [x2, y2], [x3, y3]] = q, dx1 = x1 - x2, dx2 = x3 - x2, dx3 = x0 - x1 + x2 - x3, dy1 = y1 - y2, dy2 = y3 - y2, dy3 = y0 - y1 + y2 - y3, d = dx1 * dy2 - dx2 * dy1, g = (dx3 * dy2 - dx2 * dy3) / d, h = (dx1 * dy3 - dx3 * dy1) / d, a = x1 - x0 + g * x1, b = x3 - x0 + h * x3, c = y1 - y0 + g * y1, e = y3 - y0 + h * y3; return ([u, v]) => { const w = g * u + h * v + 1; return [(a * u + b * v + x0) / w, (c * u + e * v + y0) / w]; }; }
function prep(lines) { const L = []; let tot = 0; lines.forEach((l, k) => { const p = l.map(([x, y], i) => [x + 0.9 * Math.sin(i * 1.7 + k * 2.1), y + 0.9 * Math.sin(i * 2.3 + k)]), s = [0]; for (let i = 1; i < p.length; i++) s.push(s[i - 1] + Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1])); L.push({ p, s, a: tot, n: s[s.length - 1] }); tot += s[s.length - 1]; }); return { L, tot }; }
const EL = { enseigne: prep(SIGN) }; for (const k of ['affiche', 'rond', 'menu', 'site', 'carte', 'carte2']) EL[k] = prep(TR[k].map((l) => l.map(homo(P[k]))));
function at(o, d) { const l = o.L.find((q) => d <= q.a + q.n) || o.L[o.L.length - 1], r = clamp(d - l.a, 0, l.n); let i = 1; while (i < l.s.length - 1 && l.s[i] < r) i++; const f = (r - l.s[i - 1]) / Math.max(1e-6, l.s[i] - l.s[i - 1]); return [lerp(l.p[i - 1][0], l.p[i][0], f), lerp(l.p[i - 1][1], l.p[i][1], f), l, i]; }
function draw1(g, o, k, w) { if (k <= 0) return; const D = o.tot * k; g.strokeStyle = C.craie; g.lineJoin = g.lineCap = 'round'; for (const [a, lw, dx] of [[1, w, 0], [0.35, w * 0.6, 2.2]]) { g.globalAlpha = a; g.lineWidth = lw; g.beginPath(); for (const l of o.L) { if (l.a >= D) break; g.moveTo(l.p[0][0] + dx, l.p[0][1] - dx); const full = D >= l.a + l.n, e = full ? null : at(o, D), n = full ? l.p.length : e[3]; for (let i = 1; i < n; i++) g.lineTo(l.p[i][0] + dx, l.p[i][1] - dx); if (e) g.lineTo(e[0] + dx, e[1] - dx); } g.stroke(); } g.globalAlpha = 1; }
const B = [['enseigne', 5.6, 8.0, 4.5], ['affiche', 7.9, 9.7, 3], ['rond', 9.6, 10.6, 3], ['menu', 10.5, 12.3, 3]], B2 = [['site', 23.2, 24.3, 3], ['carte', 24.1, 24.7, 3], ['carte2', 24.6, 25.15, 3]];
const kk = (b, u) => E.inOutSine(prog(u, b[1], b[2]));
function tip(BB, u) { let x = 0, y = 0, n = 0; for (let j = -7; j <= 7; j++) { const v = u + j * 0.035, b = BB.filter((q) => v >= q[1]).pop() || BB[0], p = at(EL[b[0]], EL[b[0]].tot * kk(b, v)); x += p[0]; y += p[1]; n++; } return [x / n, y / n]; }
function pencil(ctx, x, y, a = 1) {
  if (a <= 0) return; ctx.save(); ctx.globalAlpha = a; ctx.translate(x, y); ctx.rotate(0.62); ctx.shadowColor = 'rgba(0,0,0,.5)'; ctx.shadowBlur = 26; ctx.shadowOffsetX = 16; ctx.shadowOffsetY = 22;
  ctx.fillStyle = '#e9cfa4'; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(-27, -78); ctx.lineTo(27, -78); ctx.closePath(); ctx.fill(); ctx.fillRect(-27, -640, 54, 570); ctx.shadowColor = 'transparent';
  const g = ctx.createLinearGradient(-27, 0, 27, 0);[[0, '#8f6533'], [0.32, '#a87a40'], [0.33, '#e0b679'], [0.68, '#d6a96a'], [0.69, '#a5773f'], [1, '#7d572b']].forEach(([o, c]) => g.addColorStop(o, c)); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-27, -640); ctx.lineTo(-27, -80); ctx.quadraticCurveTo(-18, -66, -9, -80); ctx.quadraticCurveTo(0, -66, 9, -80); ctx.quadraticCurveTo(18, -66, 27, -80); ctx.lineTo(27, -640); ctx.closePath(); ctx.fill();
  ctx.fillStyle = C.craie; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(-9, -26); ctx.lineTo(9, -26); ctx.closePath(); ctx.fill(); ctx.save(); ctx.translate(9, -330); ctx.rotate(-Math.PI / 2); text(ctx, 'il4n.', 0, 0, font(34, 900, TI), C.encre, 'center', -2); ctx.restore(); ctx.restore();
}
// ---- textes
function up(ctx, str, x, y, size, col, u, u0, { fam = TI, w = 900, track, d = 0.8, out, align = 'left' } = {}) { if (x === X0) { x = 540; align = 'center'; } const k = E.outQuint(prog(u, u0, u0 + d)), o = out ? E.inCubic(prog(u, out, out + 0.45)) : 0; if (k <= 0 || o >= 1) return; ctx.save(); ctx.beginPath(); ctx.rect(0, y - size * 1.05, W, size * 1.4); ctx.clip(); ctx.globalAlpha = 1 - o; text(ctx, str, x, y + (1 - k) * size * 1.3 - o * 30, font(size, w, fam), col, align, track ?? (fam === TI ? -size * 0.045 : 0)); ctx.restore(); }
function hand(ctx, str, x, y, size, u, u0, u1, col = C.craie) { const k = prog(u, u0, u0 + 0.9), o = u1 ? prog(u, u1, u1 + 0.35) : 0; if (k <= 0 || o >= 1) return; ctx.save(); ctx.font = font(size, 400, MA); const w = ctx.measureText(str).width; if (x === X0) x = 540 - w / 2; ctx.beginPath(); ctx.rect(x - 20, y - size * 1.1, (w + 50) * k, size * 1.6); ctx.clip(); ctx.globalAlpha = 1 - o; text(ctx, str, x, y, font(size, 400, MA), col); ctx.restore(); }
function shade(ctx, y0, y1, a0, a1) { const g = ctx.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, `rgba(17,16,24,${a0})`); g.addColorStop(1, `rgba(17,16,24,${a1})`); ctx.fillStyle = g; ctx.fillRect(0, Math.min(y0, y1), W, Math.abs(y1 - y0)); }
function pill(ctx, X0, Y0, a = 1) { ctx.save(); ctx.globalAlpha = a; ctx.font = font(30, 600, S); const s = 'Exemple · commerce imaginaire', w = ctx.measureText(s).width; X0 = 540 - (w + 44) / 2; rrect(ctx, X0, Y0, w + 44, 58, 29); ctx.fillStyle = 'rgba(17,16,24,.82)'; ctx.fill(); text(ctx, s, X0 + 22, Y0 + 40, font(30, 600, S), C.creme); ctx.restore(); }
function cam(ctx, s, px, py, fn) { ctx.save(); ctx.translate(px, py); ctx.scale(s, s); ctx.translate(-px, -py); fn(); ctx.restore(); }
const pic = (ctx, im) => { ctx.imageSmoothingQuality = 'high'; ctx.drawImage(im, 0, 0, W, H); };
// ---- la boutique : avant, croquis, après
function boutique(ctx, u, I) {
  const z = u < TL.c ? lerp(1.10, 1.0, E.outCubic(prog(u, -1.5, 6.5))) : lerp(1.0, 1.06, prog(u, TL.c, TL.d + 1)) + 0.02 * bump(u, TL.c, 0.6), dim = 0.5 * E.inOutSine(prog(u, TL.b - 0.2, TL.b + 0.9)), r = E.inOutCubic(prog(u, TL.c - 0.25, TL.c + 0.95));
  cam(ctx, z, 500, 980, () => {
    pic(ctx, I.avant); ctx.fillStyle = `rgba(17,16,24,${dim})`; ctx.fillRect(-60, -60, W + 120, H + 120); B.forEach((b) => draw1(ctx, EL[b[0]], kk(b, u), b[3]));
    if (r > 0) { const [c, g] = off('ap'); pic(g, I.apres); if (r < 1) { g.globalCompositeOperation = 'destination-in'; const x = lerp(-420, W + 420, r), q = g.createLinearGradient(x - 260, 0, x + 60, 90); q.addColorStop(0, '#000'); q.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = q; g.fillRect(0, 0, W, H); } ctx.drawImage(c, 0, 0);
      if (r < 1) { ctx.globalCompositeOperation = 'lighter'; const x = lerp(-420, W + 420, r), q = ctx.createLinearGradient(x - 200, 0, x + 120, 90); q.addColorStop(0, 'rgba(255,205,130,0)'); q.addColorStop(0.6, 'rgba(255,205,130,.5)'); q.addColorStop(1, 'rgba(255,205,130,0)'); ctx.fillStyle = q; ctx.fillRect(0, 0, W, H); ctx.globalCompositeOperation = 'source-over'; } }
    if (u > TL.b && u < TL.c) { const [x, y] = tip(B, u), i = E.outCubic(prog(u, TL.b, 5.7)), o = E.inCubic(prog(u, 12.35, 12.95)); pencil(ctx, x + (1 - i) * 700 + o * 800, y - (1 - i) * 500 - o * 500); }
  });
  text(ctx, 'Votre travail est bon.', 540, 262, font(84, 900, TI), `rgba(23,19,29,${1 - prog(u, TL.b - 0.35, TL.b)})`, 'center', -3.8);
  up(ctx, 'Votre vitrine', X0, 374, 104, C.encre, u, 0.7, { out: TL.b - 0.35 }); up(ctx, 'ne le dit pas.', X0, 482, 104, C.encre, u, 0.95, { out: TL.b - 0.35 });
  hand(ctx, 'Alors je prends', X0, 350, 142, u, TL.b + 0.3, TL.c - 0.5); hand(ctx, 'mon crayon.', X0, 482, 142, u, TL.b + 1.0, TL.c - 0.5);
  up(ctx, 'Là, on a envie', X0, 350, 112, C.encre, u, TL.c + 0.6); up(ctx, 'd’entrer.', X0, 468, 112, C.encre, u, TL.c + 0.85);
}
function prix(ctx, nom, p, u, a) { up(ctx, nom, X0, 262, 118, C.creme, u, a + 0.05, { d: 0.6 }); const z = springU(u, a + 0.45, SPRING.snappy); if (z > 0.01) { ctx.save(); ctx.translate(540, 412); ctx.scale(z, z); text(ctx, p, 0, 0, font(150, 900, TI), C.or, 'center', -7); ctx.restore(); } }
function gros(ctx, u, a, b, im, nom, p, m) { const q = prog(u, a, b), k = E.outQuint(prog(u, a, a + 0.8)); cam(ctx, lerp(1.13, 1.06, k) + 0.05 * q, m[0], m[1], () => { ctx.translate(0, 44); pic(ctx, im); }); shade(ctx, 0, 760, 0.9, 0); prix(ctx, nom, p, u, a); }
function table(ctx, u, I) {
  const r = E.inOutCubic(prog(u, TL.e2 - 0.1, TL.e2 + 0.7)), z = lerp(1.09, 1.0, E.outCubic(prog(u, TL.e, TL.f)));
  cam(ctx, z, 480, 900, () => { pic(ctx, I.vide); ctx.fillStyle = `rgba(17,16,24,${0.4 * E.outCubic(prog(u, TL.e, TL.e + 0.4))})`; ctx.fillRect(-60, -60, W + 120, H + 120); B2.forEach((b) => draw1(ctx, EL[b[0]], kk(b, u), b[3]));
    if (r > 0) { ctx.globalAlpha = r; pic(ctx, I.table); ctx.globalAlpha = 1; } if (u < TL.e2 + 0.5) { const [x, y] = tip(B2, u), o = E.inCubic(prog(u, 25.05, 25.6)); pencil(ctx, x + o * 800, y - o * 500); } });
  shade(ctx, 0, 620, 0.8, 0); hand(ctx, 'Et en ligne aussi.', X0, 340, 132, u, TL.e + 0.15, TL.e2 - 0.15);
  up(ctx, 'Site internet', X0, 236, 96, C.creme, u, TL.e2 + 0.25); up(ctx, 'Carte de visite', X0, 332, 72, C.creme, u, TL.e2 + 0.7); const z2 = springU(u, TL.e2 + 1.0, SPRING.snappy); if (z2 > 0.01) { ctx.save(); ctx.translate(540, 440); ctx.scale(z2, z2); text(ctx, '25 €', 0, 0, font(96, 900, TI), C.or, 'center', -4); ctx.restore(); }
}
function fin(ctx, u, I) {
  const a = TL.f; cam(ctx, 1.25 + 0.03 * prog(u, a, 34), 540, 700, () => { ctx.filter = 'blur(26px)'; pic(ctx, I.apres); ctx.filter = 'none'; }); ctx.fillStyle = 'rgba(17,16,24,.88)'; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.font = font(300, 900, TI); ctx.textAlign = 'left'; ctx.letterSpacing = '-24px'; const w = ctx.measureText('il4n').width, x = 540 - (w + 78) / 2, y = 640, k = E.inOutSine(prog(u, a, a + 1.5)), f = E.outCubic(prog(u, a + 1.3, a + 1.9));
  ctx.strokeStyle = C.craie; ctx.lineWidth = 5; ctx.lineJoin = 'round'; if (f < 1) { ctx.setLineDash([1500 * k, 3000]); ctx.strokeText('il4n', x, y); ctx.setLineDash([]); } ctx.globalAlpha = f; ctx.fillStyle = C.creme; ctx.fillText('il4n', x, y); ctx.restore();
  const z = springU(u, a + 1.5, SPRING.snappy); if (z > 0.01) { ctx.fillStyle = C.or; ctx.beginPath(); ctx.arc(x + w + 46, y - 31, 31 * z, 0, TAU); ctx.fill(); }
  up(ctx, 'Graphiste et sites internet', 540, 770, 54, C.creme, u, a + 1.5, { align: 'center', track: -1.5 }); up(ctx, 'Sarrians, Vaucluse', 540, 842, 46, C.or, u, a + 1.7, { align: 'center', fam: S, w: 600 });
  const b = E.outQuint(prog(u, a + 1.9, a + 2.7)); if (b > 0) { const q = 1 + 0.025 * bump(u, 32, 0.7); ctx.save(); ctx.globalAlpha = b; ctx.translate(540, 1030 + (1 - b) * 60); ctx.scale(q, q); rrect(ctx, -385, -76, 770, 152, 76); ctx.fillStyle = C.or; ctx.fill(); text(ctx, 'Écrivez-moi en privé', 0, 22, font(64, 900, TI), C.encre, 'center', -2.6); ctx.restore(); }
  const n = E.outCubic(prog(u, a + 2.4, a + 3)); ctx.save(); ctx.globalAlpha = n; text(ctx, 'Fichiers prêts à imprimer', 540, 1190, font(38, 600, S), 'rgba(255,253,248,.8)', 'center'); ctx.restore();
}
function draw(ctx, u, t, I) {
  if (u < TL.d) boutique(ctx, u, I); else if (u < TL.d2) gros(ctx, u, TL.d, TL.d2, I.affiche, 'Affiche', '39 €', [420, 1000]); else if (u < TL.e) gros(ctx, u, TL.d2, TL.e, I.menu, 'Menu', '39 €', [480, 1000]); else if (u < TL.f) table(ctx, u, I); else return fin(ctx, u, I);
  u < TL.d ? pill(ctx, 400, 1352) : u < TL.e ? pill(ctx, 76, 1480) : pill(ctx, 440, 1376);
}
M.film({ fonts: [font(100, 900, TI), font(100, 600, S), font(100, 400, MA)], images: { avant: 'assets/avant.jpg', apres: 'assets/apres.jpg', affiche: 'assets/plan_affiche.jpg', menu: 'assets/plan_menu.jpg', table: 'assets/table.jpg', vide: 'assets/tablevide.jpg' }, hits: [], samples: () => 2, draw });
