// Bil's Hair — « Ce fauteuil vous attend ». Fonction pure du temps, 120 bpm, 28 temps (14 s).
// Prix, horaires, adresse : fiche Planity du salon lue le 21/12/2026. Photos et logo du salon.
import * as M from './lib/motion.js';
const { W, H, E, prog, lerp, clamp, font, text, glyph, layout, fill, rrect, bump, springU, SPRING, TAU } = M;
const C = { noir: '#0b0a09', ivoire: '#f4efe7', pierre: '#b9afa3', encre: '#171310', gris: '#6f665d', bois: '#8a4f2e' };
const T = 'Titre', S = 'Texte', X0 = 130, TL = { s2: 5, s3: 9, s4: 17, s5: 22.2 };
const pool = {}; const off = (k, w = W, h = H) => { if (!pool[k]) { const c = document.createElement('canvas'); c.width = w; c.height = h; pool[k] = c; } const g = pool[k].getContext('2d'); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1; g.clearRect(0, 0, w, h); return [pool[k], g]; };
// photo (repère 1600×1200) : le point (px,py) arrive au centre (cx,cy), échelle s
function cam(ctx, im, s, px, py, cx = 540, cy = 960, rot = 0) { ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s); ctx.imageSmoothingQuality = 'high'; ctx.drawImage(im, -px, -py, 1600, 1200); ctx.restore(); }
function shade(ctx, y0, y1, a0, a1) { const g = ctx.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, `rgba(11,10,9,${a0})`); g.addColorStop(1, `rgba(11,10,9,${a1})`); ctx.fillStyle = g; ctx.fillRect(0, Math.min(y0, y1), W, Math.abs(y1 - y0)); }
// titre qui sort de derrière une ligne, comme coupé net
function cut(ctx, str, x, y, size, color, u, u0, { d = 0.7, track = 0, align = 'left', w = 700, fam = T } = {}) {
  align = 'center'; x = 540; const k = E.outQuint(prog(u, u0, u0 + d)); if (k <= 0) return; ctx.save(); ctx.beginPath(); ctx.rect(0, y - size * 1.12, W, size * 1.4); ctx.clip(); text(ctx, str, x, y + (1 - k) * size * 1.35, font(size, w, fam), color, align, track); ctx.restore();
}
// ---- 1. le salon s'allume
const lum = (u) => u < 0.6 ? 0 : u < 0.72 ? 0.8 : u < 0.95 ? 0.12 : u < 1.05 ? 0.9 : u < 1.5 ? 0.25 : clamp(0.75 + (u - 1.5) * 0.6);
function s1(ctx, u, t, I) {
  const q = E.inOutSine(prog(u, -1, 6)), s = lerp(2.04, 1.88, q), px = lerp(800, 770, q), py = lerp(800, 770, q);
  cam(ctx, I.nuit, s, px, py, 540, 1130); ctx.globalAlpha = lum(u); cam(ctx, I.jour, s, px, py, 540, 1130); ctx.globalAlpha = 1;
  // reflet qui glisse sur le cuir quand la lumière arrive
  const g = prog(u, 1.7, 4.2); if (g > 0 && g < 1) { ctx.save(); ctx.globalCompositeOperation = 'soft-light'; ctx.translate(lerp(-500, 1500, E.inOutSine(g)), 0); ctx.rotate(0.35); const l = ctx.createLinearGradient(-210, 0, 210, 0); l.addColorStop(0, 'rgba(255,240,215,0)'); l.addColorStop(0.5, `rgba(255,240,215,${0.6 * Math.sin(g * Math.PI)})`); l.addColorStop(1, 'rgba(255,240,215,0)'); ctx.fillStyle = l; ctx.fillRect(-210, -700, 420, 3400); ctx.restore(); }
  shade(ctx, 0, 860, 0.86, 0); shade(ctx, 1920, 1450, 0.6, 0);
  text(ctx, 'CE FAUTEUIL', 540, 372, font(188, 700, T), C.ivoire, 'center', -1);
  cut(ctx, 'VOUS ATTEND.', X0 - 4, 580, 188, C.ivoire, u, -0.55, { d: 1.0, track: -1 });
}
// ---- 2. détails, un par service
const DET = [
  { at: 5, end: 6.5, w: 'COUPE', im: 'jour', s: [2.7, 2.95], a: [1385, 640], b: [1372, 700] },
  { at: 6.5, end: 8, w: 'BARBE', im: 'jour', s: [2.75, 2.5], a: [640, 720], b: [700, 760] },
  { at: 8, end: 9.6, w: 'RASAGE', w2: 'À L’ANCIENNE', im: 'salon2', s: [2.1, 2.35], a: [1130, 480], b: [1090, 500] }];
function s2(ctx, u, t, I) {
  const d = DET.find((x) => u < x.end) || DET[2], p = prog(u, d.at, d.end), k = E.outQuint(prog(u, d.at, d.at + 0.7));
  fill(ctx, C.noir); cam(ctx, I[d.im], lerp(d.s[0], d.s[1], p) * lerp(1.14, 1, k), lerp(d.a[0], d.b[0], p), lerp(d.a[1], d.b[1], p), 540, 1010);
  shade(ctx, 0, 980, 0.88, 0.05); shade(ctx, 1920, 1300, 0.7, 0);
  ctx.fillStyle = C.ivoire; ctx.fillRect(X0, 200, 820 * E.outQuint(prog(u, d.at, d.at + 0.9)), 5);
  cut(ctx, d.w, X0 - 6, 470, d.w2 ? 238 : 262, C.ivoire, u, d.at - 0.12, { d: 0.55, track: -1 }); if (d.w2) cut(ctx, d.w2, X0 - 2, 640, 142, C.ivoire, u, d.at + 0.08, { d: 0.55 });
}
// ---- 3. la carte, écrite sur la mousse
const ROWS = [['Coupe, coiffage, shampooing', '30 min', '25 €'], ['La même, avec la barbe', '1 h', '30 €'], ['Rasage à l’ancienne', '', '20 €'], ['Enfant, moins de 10 ans', '30 min', '17 €']];
function edge(x, t) { return 34 * Math.sin(x / 97 + 1) + 24 * Math.sin(x / 41 + 2.2) + 13 * Math.sin(x / 19 + t); }
function foam(g, u, t, I) {   // mousse + prix
  const z0 = 1 + 0.045 * prog(u, TL.s3, TL.s4); g.save(); g.translate(540, 860); g.scale(z0, z0); g.translate(-540, -860); g.drawImage(I.mousse, 0, 0, W, H);
  cut(g, 'LA CARTE', X0 - 4, 372, 176, C.encre, u, TL.s3 + 0.9, { track: -1 });
  ROWS.forEach(([n, m, p], i) => { const y = 560 + i * 205, u0 = TL.s3 + 1.7 + i * 1.0, k = E.outCubic(prog(u, u0, u0 + 0.6)); if (k <= 0) return;
    g.fillStyle = 'rgba(23,19,16,.28)'; g.fillRect(X0, y + 72, 820 * k, 3);
    g.save(); g.globalAlpha = k; text(g, n, X0, y - 4 + (1 - k) * 24, font(43, 600, S), C.encre); if (m) text(g, m, X0, y + 48 + (1 - k) * 24, font(36, 400, S), C.gris); g.restore();
    const z = springU(u, u0 + 0.12, SPRING.snappy); if (z > 0.01) { g.save(); g.translate(950, y + 44); g.scale(z, z); text(g, p, 0, 0, font(118, 700, T), C.encre, 'right', -1); g.restore(); } });
  g.restore();
}
function sFoamIn(ctx, u, t, I) {
  const k = E.inOutCubic(prog(u, TL.s3 - 0.1, TL.s3 + 1.15)); const [c, g] = off('foam'); foam(g, u, t, I);
  if (k < 1) { g.globalCompositeOperation = 'destination-in'; g.beginPath(); const y = lerp(H + 90, -90, k); g.moveTo(0, H); for (let x = 0; x <= W; x += 12) g.lineTo(x, y + edge(x, u * 1.5)); g.lineTo(W, H); g.closePath(); g.fill(); }
  ctx.save(); ctx.shadowColor = 'rgba(0,0,0,.45)'; ctx.shadowBlur = 40; ctx.drawImage(c, 0, 0); ctx.restore();
}
// ---- 4. le rasoir enlève la mousse, le salon apparaît
const NS = 3, SW = W / NS, D0 = 0.84; const st = (u, i) => E.inOutSine(prog(u, TL.s4 + i * 0.8, TL.s4 + i * 0.8 + D0));
function razor(ctx, x, y, dir) {   // rasoir de sûreté vu de face
  ctx.save(); ctx.translate(x, y); ctx.scale(1, dir); ctx.shadowColor = 'rgba(0,0,0,.45)'; ctx.shadowBlur = 34; ctx.shadowOffsetY = 18;
  const m = (x0, x1) => { const g = ctx.createLinearGradient(x0, 0, x1, 0);[[0, '#5d5a57'], [0.18, '#f6f3ee'], [0.34, '#a7a29c'], [0.55, '#ece8e2'], [0.78, '#77726d'], [1, '#3b3835']].forEach(([o, c]) => g.addColorStop(o, c)); return g; };
  ctx.fillStyle = m(-27, 27); rrect(ctx, -26, -660, 52, 610, 24); ctx.fill(); ctx.shadowColor = 'transparent';
  ctx.strokeStyle = 'rgba(20,18,16,.34)'; ctx.lineWidth = 3; for (let j = 0; j < 22; j++) { ctx.beginPath(); ctx.moveTo(-25, -600 + j * 20); ctx.lineTo(25, -584 + j * 20); ctx.stroke(); }
  const g = ctx.createLinearGradient(0, -52, 0, 12);[[0, '#fbf8f3'], [0.35, '#b3aea8'], [0.6, '#e9e5df'], [1, '#57534f']].forEach(([o, c]) => g.addColorStop(o, c)); ctx.fillStyle = g; rrect(ctx, -SW / 2 - 6, -62, SW + 12, 72, 24); ctx.fill();
  ctx.fillStyle = '#2b2826'; ctx.fillRect(-SW / 2 + 6, 6, SW - 12, 5); ctx.restore();
}
function sSalon(ctx, u, t, I) {
  const q = E.inOutSine(prog(u, TL.s4, TL.s5 + 1)), s = lerp(1.72, 1.615, q); cam(ctx, I.jour, s, 640, 0, 540, 0);
  shade(ctx, 0, 90, 0.0, 0.0); shade(ctx, 1920, 700, 0.97, 0);
  cut(ctx, '36 RUE DES FOURBISSEURS', X0 - 2, 1165, 92, C.ivoire, u, TL.s4 + 2.1, { d: 0.6 });
  cut(ctx, 'Avignon', X0, 1250, 56, C.ivoire, u, TL.s4 + 2.3, { d: 0.6, w: 600, fam: S }); cut(ctx, 'Lundi au samedi, 9 h à 19 h', X0, 1325, 48, C.pierre, u, TL.s4 + 2.5, { d: 0.6, w: 400, fam: S });
}
function s4(ctx, u, t, I) {
  sSalon(ctx, u, t, I); if (u > TL.s4 + 2 * 0.8 + D0 + 0.3) return;
  const [c, g] = off('foam'); foam(g, TL.s4, t, I); g.globalCompositeOperation = 'destination-out'; g.fillStyle = '#000';
  for (let i = 0; i < NS; i++) { const p = st(u, i); if (p <= 0) continue; const dn = i % 2 === 0, L = p * (H + 80), x0 = i * SW - (i ? 26 : 4), x1 = (i + 1) * SW + (i === NS - 1 ? 6 : 0);
    g.beginPath(); for (let y = -64; y <= L; y += 16) g.lineTo(x0 + (i ? 5 * Math.sin(y / 31 + i) : -20), dn ? y : H - y); for (let y = L; y >= -64; y -= 16) g.lineTo(x1 + 7 * Math.sin(y / 27 + i * 2) + 2 * Math.sin(y / 17), dn ? y : H - y); g.closePath(); g.fill(); }
  ctx.save(); ctx.shadowColor = 'rgba(0,0,0,.5)'; ctx.shadowBlur = 26; ctx.shadowOffsetX = -5; ctx.shadowOffsetY = 8; ctx.drawImage(c, 0, 0); ctx.restore();
  for (let i = 0; i < NS; i++) { const p = st(u, i); if (p <= 0 || p >= 1) continue; const dn = i % 2 === 0, y = dn ? p * (H + 80) : H - p * (H + 80), x = i * SW + SW / 2;
    // bourrelet de mousse poussé par la lame
    ctx.save(); ctx.fillStyle = '#fbf8f2'; ctx.shadowColor = 'rgba(0,0,0,.35)'; ctx.shadowBlur = 18; for (let j = 0; j < 9; j++) { ctx.beginPath(); ctx.arc(x - SW / 2 + 14 + j * (SW - 28) / 8, y + (dn ? 1 : -1) * (12 + 10 * Math.sin(j * 1.9 + y / 60)), 26 + 8 * Math.sin(j * 2.3 + y / 90), 0, TAU); ctx.fill(); } ctx.restore();
    razor(ctx, x, y, dn ? 1 : -1); }
}
// ---- 5. logo
function s5(ctx, u, t, I) {
  const a = TL.s5; fill(ctx, C.noir); const g = ctx.createRadialGradient(540, 560, 0, 540, 560, 900); g.addColorStop(0, `rgba(150,96,60,${0.30 * prog(u, a, a + 1.5)})`); g.addColorStop(1, 'rgba(11,10,9,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  const k = E.outQuint(prog(u, a + 0.05, a + 1.1)), w = 860 * lerp(1.12, 1, k) * (1 + 0.012 * prog(u, a + 1, 28)), h = w * 740 / 1200; ctx.save(); ctx.globalAlpha = clamp(k * 1.3); ctx.drawImage(I.logo, 520 - w / 2, 530 - h / 2, w, h); ctx.restore();
  const b = E.outQuint(prog(u, a + 0.9, a + 1.8)); if (b > 0) { const z = 1 + 0.02 * bump(u, 26, 0.7); ctx.save(); ctx.globalAlpha = b; ctx.translate(520, 990 + (1 - b) * 50); ctx.scale(z, z); rrect(ctx, -380, -72, 760, 144, 10); ctx.fillStyle = C.ivoire; ctx.fill(); text(ctx, 'RÉSERVEZ SUR PLANITY', 0, 30, font(82, 700, T), C.encre, 'center', 1); ctx.restore(); }
  const n = E.outCubic(prog(u, a + 1.4, a + 2.2)); ctx.save(); ctx.globalAlpha = n; text(ctx, '36 rue des Fourbisseurs, Avignon', 520, 1160, font(47, 600, S), C.ivoire, 'center'); text(ctx, 'Lundi au samedi, 9 h à 19 h', 520, 1230, font(42, 400, S), C.pierre, 'center'); ctx.restore();
}
function draw(ctx, u, t, I) {
  if (u < TL.s2) return s1(ctx, u, t, I);
  if (u < TL.s3 + 1.2) { s2(ctx, u, t, I); if (u > TL.s3 - 0.1) sFoamIn(ctx, u, t, I); return; }
  if (u < TL.s4) { sFoamIn(ctx, u, t, I); return; }
  if (u < TL.s5) return s4(ctx, u, t, I);
  s5(ctx, u, t, I);
}
M.film({ fonts: [font(100, 700, T), font(100, 400, S), font(100, 600, S)], images: { jour: 'assets/jour.jpg', nuit: 'assets/nuit.jpg', salon2: 'assets/salon2.jpg', mousse: 'assets/mousse.jpg', logo: 'assets/logo.png' }, hits: [], samples: (t) => { const u = M.U(t); return u > 16.9 && u < 19.7 ? 10 : u > 8.8 && u < 10.3 ? 6 : 2; }, draw });
