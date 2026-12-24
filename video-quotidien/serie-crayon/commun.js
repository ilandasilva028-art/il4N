// Série « crayon » d'il4n Studio : outils communs aux trois films. Tous les temps sont en SECONDES.
import * as M from './lib/motion.js';
export { M };
export const { W, H, E, prog, lerp, clamp, font, text, rrect, bump, spring, SPRING, TAU } = M;
export const C = { nuit: '#111018', creme: '#fffdf8', or: '#d6a96a', encre: '#17131d', craie: '#fffaf0' };
export const TI = 'Titre', S = 'Texte', MA = 'Main', X0 = 76;
const pool = {}; export const off = (k) => { if (!pool[k]) { const c = document.createElement('canvas'); c.width = W; c.height = H; pool[k] = c; } const g = pool[k].getContext('2d'); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1; g.clearRect(0, 0, W, H); return [pool[k], g]; };
export function homo(q) { const [[x0, y0], [x1, y1], [x2, y2], [x3, y3]] = q, dx1 = x1 - x2, dx2 = x3 - x2, dx3 = x0 - x1 + x2 - x3, dy1 = y1 - y2, dy2 = y3 - y2, dy3 = y0 - y1 + y2 - y3, d = dx1 * dy2 - dx2 * dy1, g = (dx3 * dy2 - dx2 * dy3) / d, h = (dx1 * dy3 - dx3 * dy1) / d, a = x1 - x0 + g * x1, b = x3 - x0 + h * x3, c = y1 - y0 + g * y1, e = y3 - y0 + h * y3; return ([u, v]) => { const w = g * u + h * v + 1; return [(a * u + b * v + x0) / w, (c * u + e * v + y0) / w]; }; }
export function prep(lines) { const L = []; let tot = 0; lines.forEach((l, k) => { const p = l.map(([x, y], i) => [x + 0.9 * Math.sin(i * 1.7 + k * 2.1), y + 0.9 * Math.sin(i * 2.3 + k)]), s = [0]; for (let i = 1; i < p.length; i++) s.push(s[i - 1] + Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1])); L.push({ p, s, a: tot, n: s[s.length - 1] }); tot += s[s.length - 1]; }); return { L, tot }; }
function at(o, d) { const l = o.L.find((q) => d <= q.a + q.n) || o.L[o.L.length - 1], r = clamp(d - l.a, 0, l.n); let i = 1; while (i < l.s.length - 1 && l.s[i] < r) i++; const f = (r - l.s[i - 1]) / Math.max(1e-6, l.s[i] - l.s[i - 1]); return [lerp(l.p[i - 1][0], l.p[i][0], f), lerp(l.p[i - 1][1], l.p[i][1], f), l, i]; }
export function trace(g, o, k, w, col = C.craie) { if (k <= 0) return; const D = o.tot * k; g.strokeStyle = col; g.lineJoin = g.lineCap = 'round'; for (const [a, lw, dx] of [[1, w, 0], [0.35, w * 0.6, 2.2]]) { g.globalAlpha = a; g.lineWidth = lw; g.beginPath(); for (const l of o.L) { if (l.a >= D) break; g.moveTo(l.p[0][0] + dx, l.p[0][1] - dx); const full = D >= l.a + l.n, e = full ? null : at(o, D), n = full ? l.p.length : e[3]; for (let i = 1; i < n; i++) g.lineTo(l.p[i][0] + dx, l.p[i][1] - dx); if (e) g.lineTo(e[0] + dx, e[1] - dx); } g.stroke(); } g.globalAlpha = 1; }
export const kk = (t, a, b) => E.inOutSine(prog(t, a, b));
export function tip(o, t, a, b) { let x = 0, y = 0, n = 0; for (let j = -9; j <= 9; j++) { const p = at(o, o.tot * kk(t + j * 0.02, a, b)); x += p[0]; y += p[1]; n++; } return [x / n, y / n]; }
export function pencil(ctx, x, y, mine = C.craie) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(0.62); ctx.shadowColor = 'rgba(0,0,0,.45)'; ctx.shadowBlur = 26; ctx.shadowOffsetX = 16; ctx.shadowOffsetY = 22;
  ctx.fillStyle = '#e9cfa4'; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(-27, -78); ctx.lineTo(27, -78); ctx.closePath(); ctx.fill(); ctx.fillRect(-27, -640, 54, 570); ctx.shadowColor = 'transparent';
  const g = ctx.createLinearGradient(-27, 0, 27, 0);[[0, '#8f6533'], [0.32, '#a87a40'], [0.33, '#e0b679'], [0.68, '#d6a96a'], [0.69, '#a5773f'], [1, '#7d572b']].forEach(([o, c]) => g.addColorStop(o, c)); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(-27, -640); ctx.lineTo(-27, -80); ctx.quadraticCurveTo(-18, -66, -9, -80); ctx.quadraticCurveTo(0, -66, 9, -80); ctx.quadraticCurveTo(18, -66, 27, -80); ctx.lineTo(27, -640); ctx.closePath(); ctx.fill();
  ctx.fillStyle = mine; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(-9, -26); ctx.lineTo(9, -26); ctx.closePath(); ctx.fill(); ctx.save(); ctx.translate(9, -330); ctx.rotate(-Math.PI / 2); text(ctx, 'il4n.', 0, 0, font(34, 900, TI), C.encre, 'center', -2); ctx.restore(); ctx.restore();
}
export function crayon(ctx, o, t, a, b, mine) { const [x, y] = tip(o, t, a, b), i = E.outCubic(prog(t, a - 0.35, a)), q = E.inCubic(prog(t, b, b + 0.3)); if (t < a - 0.35 || q >= 1) return; pencil(ctx, x + (1 - i) * 700 + q * 800, y - (1 - i) * 500 - q * 500, mine); }
// X0 = « titre centré » : tout texte posé en X0 est mis au milieu de l'image (demande d'Ilan du 24/12)
export function up(ctx, str, x, y, size, col, t, t0, { fam = TI, w = 900, track, d = 0.4, out, align = 'left' } = {}) { if (x === X0) { x = 540; align = 'center'; } const k = E.outQuint(prog(t, t0, t0 + d)), o = out ? E.inCubic(prog(t, out, out + 0.22)) : 0; if (k <= 0 || o >= 1) return; ctx.save(); ctx.beginPath(); ctx.rect(0, y - size * 1.05, W, size * 1.4); ctx.clip(); ctx.globalAlpha = 1 - o; text(ctx, str, x, y + (1 - k) * size * 1.3 - o * 30, font(size, w, fam), col, align, track ?? (fam === TI ? -size * 0.045 : 0)); ctx.restore(); }
export function hand(ctx, str, x, y, size, t, t0, t1, col = C.craie) { const k = prog(t, t0, t0 + 0.45), o = t1 ? prog(t, t1, t1 + 0.18) : 0; if (k <= 0 || o >= 1) return; ctx.save(); ctx.font = font(size, 400, MA); const w = ctx.measureText(str).width; if (x === X0) x = 540 - w / 2; ctx.beginPath(); ctx.rect(x - 20, y - size * 1.1, (w + 50) * k, size * 1.6); ctx.clip(); ctx.globalAlpha = 1 - o; text(ctx, str, x, y, font(size, 400, MA), col); ctx.restore(); }
export function pill(ctx, x, y) { ctx.save(); ctx.font = font(30, 600, S); const s = 'Exemple · commerce imaginaire', w = ctx.measureText(s).width; x = 540 - (w + 44) / 2; rrect(ctx, x, y, w + 44, 58, 29); ctx.fillStyle = 'rgba(17,16,24,.82)'; ctx.fill(); text(ctx, s, x + 22, y + 40, font(30, 600, S), C.creme); ctx.restore(); }
export function cam(ctx, s, px, py, fn, dx = 0, dy = 0) { ctx.save(); ctx.translate(px + dx, py + dy); ctx.scale(s, s); ctx.translate(-px, -py); fn(); ctx.restore(); }
export const pic = (ctx, im) => { ctx.imageSmoothingQuality = 'high'; ctx.drawImage(im, 0, 0, W, H); };
export function balai(ctx, im, r) { // le résultat arrive derrière une lame de lumière
  if (r <= 0) return; const [c, g] = off('ap'), x = lerp(-420, W + 420, r); pic(g, im); if (r < 1) { g.globalCompositeOperation = 'destination-in'; const q = g.createLinearGradient(x - 260, 0, x + 60, 90); q.addColorStop(0, '#000'); q.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = q; g.fillRect(0, 0, W, H); } ctx.drawImage(c, 0, 0);
  if (r < 1) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; const q = ctx.createLinearGradient(x - 200, 0, x + 120, 90); q.addColorStop(0, 'rgba(255,205,130,0)'); q.addColorStop(0.6, 'rgba(255,205,130,.5)'); q.addColorStop(1, 'rgba(255,205,130,0)'); ctx.fillStyle = q; ctx.fillRect(0, 0, W, H); ctx.restore(); }
}
export function offre(ctx, t, a, { fond, h = 520, nom, prix, detail, taille = 104 }) { // bandeau plein : une offre, un prix
  const k = E.outExpo(prog(t, a, a + 0.5)); ctx.fillStyle = fond; ctx.fillRect(0, 0, W, h * k); up(ctx, nom, X0, 276, taille, C.creme, t, a + 0.15);
  const z = spring(t - a - 0.4, SPRING.snappy); if (z > 0.01) { ctx.save(); ctx.translate(904, 426); ctx.scale(z, z); text(ctx, prix, 0, 0, font(168, 900, TI), '#ffd08a', 'right', -8); ctx.restore(); }
  detail.forEach((s, i) => up(ctx, s, X0, 362 + i * 56, 42, C.creme, t, a + 0.3 + i * 0.12, { fam: S, w: 600 }));
}
export function fin(ctx, t, a, im, ligne) {
  cam(ctx, 1.25 + 0.03 * prog(t, a, a + 3), 540, 700, () => { ctx.filter = 'blur(26px)'; pic(ctx, im); ctx.filter = 'none'; }); ctx.fillStyle = 'rgba(17,16,24,.88)'; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.font = font(300, 900, TI); ctx.textAlign = 'left'; ctx.letterSpacing = '-24px'; const w = ctx.measureText('il4n').width, x = 540 - (w + 78) / 2, y = 640, k = E.inOutSine(prog(t, a - 0.1, a + 0.6)), f = E.outCubic(prog(t, a + 0.5, a + 0.75));
  ctx.strokeStyle = C.craie; ctx.lineWidth = 5; ctx.lineJoin = 'round'; if (f < 1) { ctx.setLineDash([1500 * k, 3000]); ctx.strokeText('il4n', x, y); ctx.setLineDash([]); } ctx.globalAlpha = f; ctx.fillStyle = C.creme; ctx.fillText('il4n', x, y); ctx.restore();
  const z = spring(t - a - 0.6, SPRING.snappy); if (z > 0.01) { ctx.fillStyle = C.or; ctx.beginPath(); ctx.arc(x + w + 46, y - 31, 31 * z, 0, TAU); ctx.fill(); }
  up(ctx, 'Graphiste et sites internet', 540, 770, 54, C.creme, t, a + 0.6, { align: 'center', track: -1.5 }); up(ctx, 'Sarrians, Vaucluse', 540, 842, 46, C.or, t, a + 0.7, { align: 'center', fam: S, w: 600 });
  const b = E.outQuint(prog(t, a + 0.8, a + 1.2)); if (b > 0) { const q = 1 + 0.035 * (bump(t, a + 1.75, 0.35) + bump(t, a + 2.55, 0.4)); ctx.save(); ctx.globalAlpha = b; ctx.translate(540, 1030 + (1 - b) * 60); ctx.scale(q, q); rrect(ctx, -385, -76, 770, 152, 76); ctx.fillStyle = C.or; ctx.fill(); text(ctx, 'Écrivez-moi en privé', 0, 22, font(64, 900, TI), C.encre, 'center', -2.6); ctx.restore(); }
  ctx.save(); ctx.globalAlpha = E.outCubic(prog(t, a + 1.1, a + 1.4)); text(ctx, ligne, 540, 1190, font(38, 600, S), 'rgba(255,253,248,.8)', 'center'); ctx.restore();
}
export const FONTS = [font(100, 900, TI), font(100, 600, S), font(100, 400, MA)];
// ---- lettres animées une par une ; fn(i, n) -> { x, y, r, s, sx, a }
export function lettres(ctx, str, x, y, size, col, fn, { fam = TI, w = 900, track, align = 'left' } = {}) { if (x === X0) { x = 540; align = 'center'; }
  ctx.save(); ctx.font = font(size, w, fam); ctx.letterSpacing = `${track ?? (fam === TI ? -size * 0.045 : 0)}px`; ctx.textAlign = 'left'; ctx.fillStyle = col; const W0 = ctx.measureText(str).width, ox = align === 'center' ? x - W0 / 2 : align === 'right' ? x - W0 : x, n = str.length;
  for (let i = 0; i < n; i++) { const c = str[i]; if (c === ' ') continue; const l = ctx.measureText(c).width, px = ox + ctx.measureText(str.slice(0, i + 1)).width - l, q = { x: 0, y: 0, r: 0, s: 1, sx: 1, a: 1, ...fn(i, n) }; if (q.a <= 0 || q.s <= 0) continue; ctx.save(); ctx.globalAlpha *= Math.min(1, q.a); ctx.translate(px + l / 2 + q.x, y - size * 0.36 + q.y); ctx.rotate(q.r); ctx.scale(q.s * q.sx, q.s); ctx.fillText(c, -l / 2, size * 0.36); ctx.restore(); }
  ctx.restore(); return W0;
}
export const alea = (i) => { const v = Math.sin(i * 127.1 + 11.7) * 43758.5453; return v - Math.floor(v); };
export const saut = (t, t0, cfg = { stiffness: 260, damping: 15 }) => (t <= t0 ? 0 : M.spring(t - t0, cfg));
