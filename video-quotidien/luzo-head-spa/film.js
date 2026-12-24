// LUZO Head Spa — « 50 minutes rien que pour vous ». Fonction pure du temps, 75 bpm, 20 temps (16 s).
// Textes, durées, prix, logo, photo et couleurs repris du dépliant de la cliente. Aucune promesse de santé.
import * as M from './lib/motion.js';
const { W, H, E, prog, lerp, clamp, font, layout, glyph, text, fill, rrect, TAU } = M;
const C = { cream: '#fdf9f8', ink: '#26222b', soft: '#6b6472', plum: '#76508f', lilac: '#e9e0ef', lilac2: '#c4a3dd', sage: '#b5ccb5', sage2: '#e6efe2', green: '#44704a', grey: '#e4dde3', white: '#ffffff' };
const T = 'Titre', S = 'Script', L = 'Texte', X0 = 130;
const TL = { s2: 4, s3: 11, s4: 14.8, end: 20 };
const ease = (u, a, d = 1.1) => E.outCubic(prog(u, a, a + d));

// ---- texte qui se pose lettre à lettre, sans rebond
function rise(ctx, str, x, y, f, color, u, u0, { st = 0.035, d = 0.9, drop = 34, track = 0, align = 'left' } = {}) {
  const Lx = layout(ctx, str, f, track); const ox = align === 'center' ? x - Lx.width / 2 : x;
  Lx.glyphs.forEach((g, j) => { const k = ease(u, u0 + j * st, d); if (k <= 0) return; ctx.save(); ctx.globalAlpha *= k; glyph(ctx, g.ch, ox + g.cx, y + (1 - k) * drop, f, color); ctx.restore(); });
  return Lx.width;
}
// l'écriture manuscrite se dévoile de gauche à droite (lettres liées : on ne les sépare pas)
function script(ctx, str, x, y, size, color, u, u0, d, align = 'left') {
  const f = font(size, 400, S); ctx.font = f; const w = ctx.measureText(str).width, ox = align === 'center' ? x - w / 2 : x;
  const p = E.inOutSine ? E.inOutSine(prog(u, u0, u0 + d)) : prog(u, u0, u0 + d); if (p <= 0) return w;
  const c = off(ctx, w + 160, size * 2), g = c.getContext('2d'); g.clearRect(0, 0, c.width, c.height);
  g.globalCompositeOperation = 'source-over'; text(g, str, 60, size * 1.25, f, color);
  const e = -60 + p * (w + 280), gr = g.createLinearGradient(e - 90, 0, e, 0); gr.addColorStop(0, '#000'); gr.addColorStop(1, 'rgba(0,0,0,0)');
  g.globalCompositeOperation = 'destination-in'; g.fillStyle = gr; g.fillRect(0, 0, c.width, c.height);
  ctx.drawImage(c, ox - 60, y - size * 1.25); return w;
}
const pool = {}; function off(_, w, h) { const k = `${Math.ceil(w)}x${Math.ceil(h)}`; if (!pool[k]) { const c = document.createElement('canvas'); c.width = Math.ceil(w); c.height = Math.ceil(h); pool[k] = c; } return pool[k]; }
// tache organique, comme sur le dépliant
function blob(ctx, x, y, rx, ry, color, t, seed, a = 1, rot = 0) {
  ctx.save(); ctx.globalAlpha *= a; ctx.translate(x, y); ctx.rotate(rot); ctx.beginPath(); const n = 72;
  for (let i = 0; i <= n; i++) { const q = i / n * TAU, r = 1 + 0.055 * Math.sin(2 * q + seed + t * 0.5) + 0.04 * Math.sin(3 * q - seed * 2 + t * 0.37); ctx.lineTo(Math.cos(q) * rx * r, Math.sin(q) * ry * r); }
  ctx.closePath(); ctx.fillStyle = color; ctx.fill(); ctx.restore();
}
// photo 1800×1080 dont l'eau coule (boucle de 2 s, 120 images)
function photo(ctx, IMG, t, s, px, py, X, Y) {   // le point (px,py) de la photo se place en (X,Y)
  ctx.save(); ctx.translate(X - px * s, Y - py * s); ctx.scale(s, s); ctx.imageSmoothingQuality = 'high';
  ctx.drawImage(IMG.photo, 0, 0); const i = Math.floor(t * 60 + 1e-6) % 120;
  ctx.drawImage(IMG.eau, (i % 12) * 500, Math.floor(i / 12) * 350, 500, 350, 640, 730, 500, 350); ctx.restore();
}

// ---- 1. l'arche de pluie
function s1(ctx, u, t, IMG) {
  fill(ctx, '#07060c');
  const s = lerp(1.32, 1.5, E.outSine ? E.outSine(prog(u, 0, 5)) : prog(u, 0, 5));
  photo(ctx, IMG, t, s, 880, 560, 540, 1250);
  let g = ctx.createLinearGradient(0, 430, 0, 830); g.addColorStop(0, '#07060c'); g.addColorStop(1, 'rgba(7,6,12,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, 830);
  g = ctx.createLinearGradient(0, 1500, 0, 1920); g.addColorStop(0, 'rgba(7,6,12,0)'); g.addColorStop(1, 'rgba(7,6,12,.55)'); ctx.fillStyle = g; ctx.fillRect(0, 1500, W, 420);
  // fines gouttes de lumière qui descendent
  for (let i = 0; i < 26; i++) { const v = 0.10 + 0.07 * M.hash01(i, 5), p = (M.hash01(i, 2) + t * v) % 1, x = 90 + 900 * M.hash01(i, 3); ctx.globalAlpha = 0.45 * Math.sin(p * Math.PI) * (0.4 + 0.6 * M.hash01(i, 9)); ctx.beginPath(); ctx.arc(x + 14 * Math.sin(t + i), 640 + p * 760, 1.6 + 2.6 * M.hash01(i, 4), 0, TAU); ctx.fillStyle = '#efe2ff'; ctx.fill(); }
  ctx.globalAlpha = 1;
  rise(ctx, '50 minutes', 540, 340, font(168, 400, T), C.white, u, -1.6, { track: -2, align: 'center' });
  script(ctx, 'rien que pour vous', 540, 490, 146, '#dcc3f2', u, -1.5, 1.8, 'center');
}

// ---- fond clair du dépliant
function ground(ctx, t, a = 1) {
  fill(ctx, C.cream);
  blob(ctx, 985, 130, 330, 290, C.lilac, t, 1.2, a, 0.3); blob(ctx, 40, 1660, 330, 280, C.sage2, t, 4.1, a); blob(ctx, 1010, 1560, 250, 270, C.lilac, t, 2.6, a);
}

// ---- 2. les étapes du rituel
const STEPS = ['Gommage', 'Shampooing', 'Massage shiatsu', 'Arche de pluie', 'Bain vapeur', 'Brushing'];
const Y0 = 500, DYs = 150, at = (i) => TL.s2 + 0.6 + i * 1.0;
const strandX = (y) => 230 + 20 * Math.sin(y / 118 + 0.6);
const BC = [C.lilac2, C.sage, C.grey, C.lilac2, C.sage, C.grey];
function icon(ctx, i, x, y, k, t) {
  ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.strokeStyle = C.ink; ctx.fillStyle = C.ink; ctx.lineWidth = 3.6; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  const c = (a, b, r, f) => { ctx.beginPath(); ctx.arc(a, b, r, 0, TAU); f ? ctx.fill() : ctx.stroke(); };
  if (i === 0) for (let j = 0; j < 11; j++) { const q = j * 2.4 + t * 0.9, r = 5 + j * 2.3; c(Math.cos(q) * r, Math.sin(q) * r, 2.2 + (j % 3) * 0.9, 1); }
  if (i === 1) { const b = Math.sin(t * 2.2) * 3; c(-9, 7 + b * 0.4, 14); c(13, -4 - b, 9); c(-4, -19 + b, 5.5); }
  if (i === 2) { ctx.beginPath(); for (let j = 0; j <= 80; j++) { const q = j / 80 * TAU * 2.4 + t * 1.2, r = 3 + j * 0.31; ctx.lineTo(Math.cos(q) * r, Math.sin(q) * r); } ctx.stroke(); }
  if (i === 3) { ctx.beginPath(); ctx.arc(0, 6, 26, Math.PI, 0); ctx.stroke(); for (let j = -2; j <= 2; j++) { const p = (t * 1.1 + j * 0.37 + 2) % 1, top = 6 - Math.sqrt(26 * 26 - (j * 9) ** 2) + 9; ctx.globalAlpha = Math.sin(p * Math.PI); ctx.beginPath(); ctx.moveTo(j * 9, top + p * 24); ctx.lineTo(j * 9, top + p * 24 + 7); ctx.stroke(); } }
  if (i === 4) for (let j = -1; j <= 1; j++) { ctx.beginPath(); for (let q = 0; q <= 20; q++) ctx.lineTo(j * 15 + 5 * Math.sin(q / 20 * TAU - t * 2.4 + j), 23 - q * 2.3); ctx.stroke(); }
  if (i === 5) { ctx.rotate(-0.35 + 0.08 * Math.sin(t * 3)); ctx.beginPath(); ctx.moveTo(-26, -10); ctx.lineTo(26, -10); ctx.stroke(); for (let j = 0; j < 8; j++) { ctx.beginPath(); ctx.moveTo(-24 + j * 6.9, -10); ctx.lineTo(-24 + j * 6.9, 16); ctx.stroke(); } }
  ctx.restore();
}
function s2(ctx, u, t) {
  ground(ctx, t);
  rise(ctx, 'LE RITUEL', 540, 262, font(76, 400, T), C.ink, u, TL.s2 - 0.25, { track: 6, st: 0.03, align: 'center' });
  script(ctx, 'découverte', 540, 390, 150, C.plum, u, TL.s2 - 0.05, 1.1, 'center');
  // le trait du logo relie les étapes
  const yEnd = lerp(Y0 - 60, Y0 + DYs * 5 + 60, prog(u, at(0) - 0.35, at(5) + 0.5));
  ctx.strokeStyle = C.ink; ctx.lineWidth = 4; ctx.lineCap = 'round'; ctx.beginPath(); for (let y = Y0 - 60; y <= yEnd; y += 4) ctx.lineTo(strandX(y), y); ctx.stroke();
  STEPS.forEach((w, i) => {
    const y = Y0 + i * DYs, k = ease(u, at(i) - 0.12, 0.8); if (k <= 0) return; const x = strandX(y);
    const now = i === 5 ? 1 : 1 - ease(u, at(i + 1) - 0.1, 0.6);
    blob(ctx, x, y, 58 * k, 55 * k, C.cream, t, i, 1); blob(ctx, x, y, 54 * k, 51 * k, BC[i], t, i, 1); icon(ctx, i, x, y, k, t);
    rise(ctx, w, 346, y + 25, font(lerp(70, 80, now), 400, T), M.mix(C.soft, C.ink, now), u, at(i), { st: 0.022, d: 0.7, drop: 22 });
  });
}

// ---- 3. le prix du dépliant
function leafPath(ctx, x, y, w, h) { ctx.beginPath(); ctx.roundRect(x, y, w, h, [w * 0.29, 48, w * 0.29, 48]); }
function s3(ctx, u, t, IMG) {
  ground(ctx, t);
  const k = ease(u, TL.s3 - 0.1, 1.3), y = 200 + (1 - k) * 60;
  ctx.save(); ctx.globalAlpha = k; leafPath(ctx, 84, y, 912, 560); ctx.clip(); photo(ctx, IMG, t, lerp(1.0, 1.1, prog(u, TL.s3, TL.s4 + 1)), 880, 432, 540, y + 285); ctx.restore();
  rise(ctx, 'RITUEL DÉCOUVERTE', 540, 862, font(66, 400, T), C.ink, u, TL.s3 + 0.35, { track: 2, st: 0.018, align: 'center' });
  const l = ease(u, TL.s3 + 0.5, 1); ctx.fillStyle = '#d9d0da'; ctx.fillRect(X0, 896, 820 * l, 2.5);
  rise(ctx, '50 min', X0, 1030, font(92, 400, T), C.green, u, TL.s3 + 0.6, { st: 0.03 });
  rise(ctx, '75 €', 650, 1036, font(150, 400, T), C.plum, u, TL.s3 + 0.8, { st: 0.06 });
  const c = ease(u, TL.s3 + 1.5, 0.9);
  if (c > 0) { ctx.save(); ctx.globalAlpha = c; ctx.translate(0, (1 - c) * 40); rrect(ctx, X0, 1120, 820, 190, 34); ctx.fillStyle = C.lilac; ctx.fill();
    text(ctx, 'À S’OFFRIR OU À OFFRIR', X0 + 42, 1182, font(32, 700, L), C.plum, 'left', 5);
    text(ctx, 'En carte', X0 + 42, 1268, font(70, 400, T), C.ink); ctx.restore();
    ctx.font = font(70, 400, T); const w = ctx.measureText('En carte ').width; script(ctx, 'cadeau', X0 + 48 + w, 1270 + (1 - c) * 40, 104, C.plum, u, TL.s3 + 1.8, 0.9); }
}

// ---- 4. le logo se dessine
const LW = 900, LS = LW / 1682, LX = 90, LY = 215;
function s4(ctx, u, t, IMG) {
  const m = E.inOutCubic(prog(u, TL.s4, TL.s4 + 1.15));
  fill(ctx, C.cream);
  blob(ctx, 40, 1660, 330, 280, C.sage2, t, 4.1); blob(ctx, 1010, 1560, 250, 270, C.lilac, t, 2.6);
  const p = (cx, cy, rx, ry, ax, ay, arx, ary, col, sd) => { const a = 1 - prog(u, TL.s4 + 1.0, TL.s4 + 1.35); if (a > 0) blob(ctx, lerp(ax, LX + cx * LS, m), lerp(ay, LY + cy * LS, m), lerp(arx, rx * LS, m), lerp(ary, ry * LS, m), col, t * (1 - m), sd, a * Math.min(1, prog(u, TL.s4, TL.s4 + 0.3) * 1.2)); };
  p(940, 636, 312, 205, -200, 1500, 500, 420, C.sage, 4.1); p(540, 208, 197, 165, 985, 130, 330, 290, C.grey, 1.2); p(343, 462, 145, 147, 1200, 1100, 420, 420, C.lilac2, 2.6);
  const im = prog(u, TL.s4 + 0.95, TL.s4 + 1.35); ctx.save(); ctx.globalAlpha = im; ctx.drawImage(IMG.taches, LX, LY, LW, 1031 * LS); ctx.restore();
  const w = prog(u, TL.s4 + 0.55, TL.s4 + 2.2);
  if (w > 0) { const cw = 1682, c = off(ctx, cw, 1031), g = c.getContext('2d'); g.globalCompositeOperation = 'source-over'; g.clearRect(0, 0, cw, 1031); g.drawImage(IMG.logo, 0, 0);
    const e = -40 + E.inOutSine(w) * (cw + 420), gr = g.createLinearGradient(e - 340, 0, e, 60); gr.addColorStop(0, '#000'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.globalCompositeOperation = 'destination-in'; g.fillStyle = gr; g.fillRect(0, 0, cw, 1031);
    ctx.drawImage(c, LX, LY, LW, 1031 * LS); }
  script(ctx, 'Ça commence à la racine', 540, 905, 112, C.plum, u, TL.s4 + 1.15, 1.3, 'center');
  const b = ease(u, TL.s4 + 1.7, 0.9);
  if (b > 0) { ctx.save(); ctx.globalAlpha = b; ctx.translate(0, (1 - b) * 36); const br = 1 + 0.018 * Math.sin((u - 17) * Math.PI / 2) * prog(u, 17, 17.5); ctx.translate(540, 1050); ctx.scale(br, br);
    rrect(ctx, -390, -66, 780, 132, 66); ctx.fillStyle = C.plum; ctx.fill(); text(ctx, 'Réservez en message privé', 0, 18, font(56, 700, L), C.white, 'center'); ctx.restore(); }
  const n = ease(u, TL.s4 + 2.0, 0.9); ctx.save(); ctx.globalAlpha = n;
  text(ctx, '@luzoheadspa', 540, 1212, font(60, 400, T), C.ink, 'center'); text(ctx, 'Noves · sur rendez-vous', 540, 1284, font(44, 400, L), C.soft, 'center'); ctx.restore();
}

function draw(ctx, u, t, IMG) {
  if (u < TL.s2 + 0.9) {
    s1(ctx, u, t, IMG); const k = E.inOutCubic(prog(u, TL.s2 - 0.55, TL.s2 + 0.75));
    if (k > 0) { ctx.save(); ctx.beginPath(); const R = 1750 * k; for (let i = 0; i <= 90; i++) { const q = i / 90 * TAU, r = R * (1 + 0.07 * Math.sin(3 * q + t) + 0.05 * Math.sin(2 * q - t * 1.3)); ctx.lineTo(540 + Math.cos(q) * r, 1330 + Math.sin(q) * r); } ctx.clip(); s2(ctx, u, t); ctx.restore(); }
    return;
  }
  if (u < TL.s3 + 0.5) { s2(ctx, u, t); const k = prog(u, TL.s3 - 0.25, TL.s3 + 0.45); if (k > 0) { const c = off(ctx, W, H), g = c.getContext('2d'); g.save(); s3(g, u, t, IMG); g.restore(); ctx.globalAlpha = k; ctx.drawImage(c, 0, 0); ctx.globalAlpha = 1; } return; }
  if (u < TL.s4 + 0.6) { s3(ctx, u, t, IMG); const k = prog(u, TL.s4, TL.s4 + 0.6); if (k > 0) { const c = off(ctx, W, H), g = c.getContext('2d'); g.save(); s4(g, u, t, IMG); g.restore(); ctx.globalAlpha = k; ctx.drawImage(c, 0, 0); ctx.globalAlpha = 1; } return; }
  s4(ctx, u, t, IMG);
}
M.film({
  fonts: [font(100, 400, T), font(100, 400, S), font(100, 400, L), font(100, 700, L)],
  images: { photo: 'assets/photo.jpg', eau: 'assets/eau.jpg', logo: 'assets/logo.png', taches: 'assets/taches.png' },
  hits: [], samples: (t) => { const u = M.U(t); return (u > 3.4 && u < 4.9) || (u > 14.7 && u < 16.2) ? 6 : 2; }, draw,
});
