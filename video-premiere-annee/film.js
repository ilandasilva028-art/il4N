// IL4N — « Ma première année ». Fonction pure du temps : window.seek(t) peint l'image t.
// 128 bpm, 40 beats (18,75 s), 9:16. Univers or / nuit, bokeh, poussière d'or, comète d'étoiles.
// Uniquement du réel : vraie carte client (association), vraies captures d'avis Google, vrai site IL4N, vrai logo.
import * as M from './lib/motion.js';
import { SUBS } from './subs.js';

const { W, H, E, prog, lerp, clamp, springU, SPRING, wobble, font, layout, glyph, text, fill, rrect, mix, bump, hash01, crop } = M;
const C = { night: '#0e0c14', night2: '#1a1626', white: '#fffdf8', gold: '#d6a96a', goldL: '#f6dca6', goldD: '#8a5f2e', muted: '#a49eaa', ink: '#17131d' };
const D = 'Display', A = 'Accent';
const X0 = 84;

export const HITS = [
  [0, '2026', 'impact'],
  [1.2, 'reflet or', 'swell', { len: 1.2 }],
  [2.4, 'première', 'bell', { pitch: 'E6' }],
  [5.6, 'whip', 'whoosh', { len: 0.4, from: 2400, to: 600 }],
  [6.1, 'carte client', 'thud'],
  [7.4, 'étiquette', 'tick'],
  [11.6, 'whip', 'whoosh', { len: 0.4, from: 600, to: 2600, pan: -0.3 }],
  [12.3, 'étoile 1', 'blip', { pitch: 'A5' }],
  [12.7, 'étoile 2', 'blip', { pitch: 'C#6' }],
  [13.1, 'étoile 3', 'blip', { pitch: 'E6' }],
  [13.5, 'étoile 4', 'blip', { pitch: 'G#6' }],
  [13.9, 'étoile 5', 'bell', { pitch: 'A6' }],
  [15.2, 'avis 1', 'thud'],
  [17.2, 'avis 2', 'thud'],
  [19.7, 'volet', 'whoosh', { len: 0.35, from: 400, to: 1800 }],
  [20.3, 'téléphone', 'thud'],
  [22, 'défilement', 'riser', { len: 1.4 }],
  [26.7, 'comète', 'whoosh', { len: 0.6, from: 800, to: 3200 }],
  [27.4, '2027', 'impact'],
  [29.4, 'votre projet', 'bell', { pitch: 'A6' }],
  [32.6, 'cadre', 'swell', { len: 0.8 }],
  [33.2, 'logo', 'bell', { pitch: 'E6' }],
  [33.3, 'pastille', 'pop', { pitch: 'A6' }],
  [36.4, 'respiration', 'tick'],
  [38.4, 'respiration', 'tick'],
];

// ---------------------------------------------------------------- matières
const box = (ctx, x, y, w, h, r, c) => { rrect(ctx, x, y, w, h, r); ctx.fillStyle = c; ctx.fill(); };
function shadow(ctx, blur, y, a = 0.5) { ctx.shadowColor = `rgba(0,0,0,${a})`; ctx.shadowBlur = blur; ctx.shadowOffsetY = y; }
function noShadow(ctx) { ctx.shadowColor = 'transparent'; ctx.shadowBlur = 0; ctx.shadowOffsetY = 0; }
// or métallique : dégradé vertical dans l'espace du glyphe (origine = ligne de base)
function goldFill(ctx, size, shine = 0) {
  const g = ctx.createLinearGradient(0, -size * 0.8, 0, size * 0.1);
  g.addColorStop(0, mix(C.goldL, '#ffffff', shine));
  g.addColorStop(0.45, mix(C.gold, C.goldL, shine * 0.6));
  g.addColorStop(0.62, C.goldD);
  g.addColorStop(1, mix(C.gold, C.goldL, 0.3));
  return g;
}
// ligne de texte or, glyphe par glyphe, avec reflet qui traverse (sh = position du reflet en glyphes)
function goldLine(ctx, str, x, base, size, family, weight, u, u0, { stagger = 0.04, drop = 120, sh = -10, cfg = SPRING.bouncy, track = 0 } = {}) {
  const f = font(size, weight, family);
  const L = layout(ctx, str, f, track);
  L.glyphs.forEach((g, j) => {
    const k = springU(u, u0 + j * stagger, cfg); if (k <= 0.001) return;
    const shine = Math.max(0, 1 - Math.abs(j - sh) / 1.6);
    ctx.save(); ctx.translate(x + g.cx, base + (1 - k) * drop); ctx.scale(clamp(k, 0, 1.3), clamp(k, 0, 1.3));
    ctx.shadowColor = 'rgba(214,169,106,0.35)'; ctx.shadowBlur = 24 + shine * 30;
    ctx.font = f; ctx.textAlign = 'center'; ctx.fillStyle = goldFill(ctx, size, shine); ctx.fillText(g.ch, 0, 0);
    ctx.restore();
  });
  return L;
}
function line(ctx, str, x, base, f, color, u, u0, { stagger = 0.025, drop = 90, cfg = SPRING.bouncy, track = 0, align = 'left' } = {}) {
  const L = layout(ctx, str, f, track);
  const ox = align === 'center' ? x - L.width / 2 : x;
  L.glyphs.forEach((g, j) => {
    const k = springU(u, u0 + j * stagger, cfg); if (k <= 0.001) return;
    glyph(ctx, g.ch, ox + g.cx, base + (1 - k) * drop, f, color, clamp(k, 0, 1.3), clamp(k, 0, 1.3));
  });
  return L;
}
function kicker(ctx, s, y, a = 1, x = X0) {
  if (a <= 0) return;
  ctx.save(); ctx.globalAlpha = clamp(a); ctx.fillStyle = C.gold; ctx.fillRect(x, y - 12, 56 * clamp(a), 3);
  text(ctx, s, x + 76 - (1 - clamp(a)) * 30, y, font(30, 700, D), C.gold, 'left', 5); ctx.restore();
}
// fond : nuit violacée + halos + bokeh doré flottant + poussière
function bg(ctx, t, warm = 1) {
  fill(ctx, C.night);
  const g = ctx.createRadialGradient(W * 0.7, H * 0.25, 0, W * 0.7, H * 0.25, 1100);
  g.addColorStop(0, `rgba(62,44,92,${0.55 * warm})`); g.addColorStop(1, 'rgba(62,44,92,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  const g2 = ctx.createRadialGradient(W * 0.2, H * 0.8, 0, W * 0.2, H * 0.8, 900);
  g2.addColorStop(0, `rgba(214,169,106,${0.12 * warm})`); g2.addColorStop(1, 'rgba(214,169,106,0)'); ctx.fillStyle = g2; ctx.fillRect(0, 0, W, H);
  for (let i = 0; i < 16; i++) {           // bokeh
    const r = 40 + hash01(i, 31) * 110, x = (hash01(i, 32) * (W + 200) - 100 + t * (8 + hash01(i, 33) * 14)) % (W + 200) - 100;
    const y = hash01(i, 34) * H + Math.sin(t * 0.4 + i) * 30, a = 0.04 + hash01(i, 35) * 0.07;
    const b = ctx.createRadialGradient(x, y, r * 0.55, x, y, r); b.addColorStop(0, `rgba(240,200,140,${a})`); b.addColorStop(0.85, `rgba(240,200,140,${a * 0.7})`); b.addColorStop(1, 'rgba(240,200,140,0)');
    ctx.fillStyle = b; ctx.fillRect(x - r, y - r, 2 * r, 2 * r);
  }
  for (let i = 0; i < 60; i++) {           // poussière d'or
    const x = hash01(i, 41) * W + Math.sin(t * 0.7 + i) * 20, y = (hash01(i, 42) * H - t * (12 + hash01(i, 43) * 30) % H + H) % H;
    const tw = 0.4 + 0.6 * Math.abs(Math.sin(t * 2 + i * 1.3));
    ctx.globalAlpha = 0.25 * tw; ctx.fillStyle = C.goldL; ctx.beginPath(); ctx.arc(x, y, 1.2 + hash01(i, 44) * 1.8, 0, M.TAU); ctx.fill();
  }
  ctx.globalAlpha = 1;
}
function star(ctx, cx, cy, r, k, rot = 0, glow = 1) {
  if (k <= 0) return;
  ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot + (1 - clamp(k)) * -1.4); ctx.scale(k, k);
  ctx.shadowColor = 'rgba(246,220,166,0.8)'; ctx.shadowBlur = 26 * glow;
  ctx.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r * 0.45 : r; ctx.lineTo(Math.cos(a) * rr, Math.sin(a) * rr); }
  ctx.closePath(); ctx.fillStyle = goldFill(ctx, r * 1.2, 0.3); ctx.fill(); ctx.restore();
}
// étincelle à 4 branches
function sparkle(ctx, x, y, r, a) {
  if (a <= 0) return;
  ctx.save(); ctx.globalAlpha = a; ctx.translate(x, y); ctx.fillStyle = '#fff6df';
  ctx.beginPath(); ctx.moveTo(0, -r); ctx.quadraticCurveTo(0, 0, r, 0); ctx.quadraticCurveTo(0, 0, 0, r); ctx.quadraticCurveTo(0, 0, -r, 0); ctx.quadraticCurveTo(0, 0, 0, -r); ctx.fill(); ctx.restore();
}
// comète : traînée dorée le long d'une courbe (p0..p3), tête à la progression p
function comet(ctx, P, p, width = 6) {
  if (p <= 0) return;
  const pt = (s) => { const q = 1 - s; return [q * q * q * P[0][0] + 3 * q * q * s * P[1][0] + 3 * q * s * s * P[2][0] + s * s * s * P[3][0], q * q * q * P[0][1] + 3 * q * q * s * P[1][1] + 3 * q * s * s * P[2][1] + s * s * s * P[3][1]]; };
  const tail = 0.35, s0 = Math.max(0, p - tail);
  ctx.save(); ctx.lineCap = 'round';
  for (let i = 0; i < 24; i++) {
    const a = s0 + (p - s0) * (i / 24), b = s0 + (p - s0) * ((i + 1) / 24), [x1, y1] = pt(a), [x2, y2] = pt(b);
    ctx.strokeStyle = `rgba(246,220,166,${(i / 24) ** 2 * 0.9})`; ctx.lineWidth = width * (0.2 + 0.8 * i / 24);
    ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
  }
  const [hx, hy] = pt(Math.min(1, p));
  for (let i = 0; i < 8; i++) sparkle(ctx, hx - hash01(i, 51) * 60 + 30, hy - hash01(i, 52) * 60 + 30, 4 + hash01(i, 53) * 8, 0.8 * (1 - i / 8));
  sparkle(ctx, hx, hy, 22, 1);
  ctx.restore();
  return [hx, hy];
}
function arrowNE(ctx, x, y, s, color, lw) {
  ctx.save(); ctx.strokeStyle = color; ctx.lineWidth = lw; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  ctx.beginPath(); ctx.moveTo(x, y + s); ctx.lineTo(x + s, y); ctx.moveTo(x + s * 0.25, y); ctx.lineTo(x + s, y); ctx.lineTo(x + s, y + s * 0.75); ctx.stroke(); ctx.restore();
}
function sheen(ctx, x, y, w, h, p) {
  if (p <= 0 || p >= 1) return;
  ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip();
  const sx = lerp(x - w * 0.4, x + w * 1.3, p), g = ctx.createLinearGradient(sx - 140, 0, sx + 140, 0);
  g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(0.5, 'rgba(255,240,210,0.35)'); g.addColorStop(1, 'rgba(255,255,255,0)');
  ctx.fillStyle = g; ctx.transform(1, 0, -0.35, 1, 0, 0); ctx.fillRect(sx - 140, y, 280, h); ctx.restore();
}
// carte « photo » flottante, légère perspective par mise à l'échelle verticale
function floatCard(ctx, img, src, cx, cy, w, rot, k, { r = 24, tag = null, tilt = 0 } = {}) {
  if (!img || k <= 0) return;
  const [sx, sy, sw, sh] = src || [0, 0, img.width, img.height];
  const h = w * sh / sw;
  ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(clamp(k, 0, 1.2), clamp(k, 0, 1.2) * (1 - tilt));
  ctx.globalAlpha = clamp(k * 1.6);
  shadow(ctx, 80, 40, 0.6); box(ctx, -w / 2, -h / 2, w, h, r, '#fff'); noShadow(ctx);
  ctx.save(); rrect(ctx, -w / 2, -h / 2, w, h, r); ctx.clip(); crop(ctx, img, [sx, sy, sw, sh], -w / 2, -h / 2, w, h); ctx.restore();
  ctx.strokeStyle = 'rgba(246,220,166,0.55)'; ctx.lineWidth = 3; rrect(ctx, -w / 2, -h / 2, w, h, r); ctx.stroke();
  ctx.restore();
  return h;
}
function pillTag(ctx, s, x, y, a, dark = true) {
  if (a <= 0) return;
  ctx.save(); ctx.globalAlpha = clamp(a); ctx.font = font(26, 800, D); const w = ctx.measureText(s).width + 4 * s.length + 48;
  box(ctx, x, y, w, 54, 27, dark ? 'rgba(14,12,20,0.88)' : C.gold); ctx.strokeStyle = C.gold; ctx.lineWidth = 2; rrect(ctx, x, y, w, 54, 27); ctx.stroke();
  text(ctx, s, x + 24, y + 37, font(26, 800, D), dark ? C.goldL : C.ink, 'left', 4); ctx.restore();
}

// ---------------------------------------------------------------- S1 « 2026, c'était ma première année. » (u 0..5.6)
function sHook(ctx, u, t) {
  bg(ctx, t);
  const sh = lerp(-2, 7, E.inOutCubic(prog(u, 1.2, 3.2)));      // reflet qui traverse « 2026, »
  goldLine(ctx, '2026,', X0 - 14, 820, 360, A, 400, u, -0.35, { stagger: 0.07, drop: 220, sh, track: -6 });
  line(ctx, 'c’était ma', X0, 980, font(84, 500, D), C.white, u, 1.0, { stagger: 0.02 });
  goldLine(ctx, 'première', X0 - 4, 1140, 160, A, 400, u, 1.9, { stagger: 0.035, drop: 110, sh: lerp(-2, 10, prog(u, 2.8, 4.2)) });
  line(ctx, 'année.', X0, 1250, font(84, 500, D), C.white, u, 2.5, { stagger: 0.03 });
  // trait or calligraphique sous « première »
  const p = E.inOutCubic(prog(u, 2.9, 3.8));
  if (p > 0) {
    ctx.save(); ctx.strokeStyle = C.gold; ctx.lineCap = 'round'; ctx.lineWidth = 5; ctx.shadowColor = 'rgba(246,220,166,0.7)'; ctx.shadowBlur = 14;
    ctx.beginPath(); const x1 = X0 + 10, x2 = X0 + 590; ctx.moveTo(x1, 1178);
    for (let i = 1; i <= 30; i++) { const s = (i / 30) * p; ctx.lineTo(lerp(x1, x2, s), 1178 + Math.sin(s * Math.PI) * 16); }
    ctx.stroke(); ctx.restore();
  }
}

// ---------------------------------------------------------------- S2 « Mon premier vrai client. » (u 5.6..11.6)
function sClient(ctx, u, t, IMG) {
  bg(ctx, t, 0.9);
  kicker(ctx, 'POUR UN VRAI CLIENT', 330, E.outCubic(prog(u, 5.6, 6.2)));
  line(ctx, 'Mon premier', X0 - 4, 470, font(104, 900, D), C.white, u, 5.5, { track: -4, stagger: 0.025 });
  goldLine(ctx, 'vrai client.', X0 - 4, 600, 128, A, 400, u, 6.0, { stagger: 0.03, drop: 100, sh: lerp(-2, 12, prog(u, 7.6, 9)) });
  // la vraie carte de visite flotte, en légère rotation lente
  const k = springU(u, 5.7, SPRING.bouncy);
  const fl = Math.sin(t * 1.4) * 10, rot = -0.06 + 0.02 * Math.sin(t * 0.9) + 0.03 * wobble(u - 6.6, 2, 4);
  const h = floatCard(ctx, IMG.cartes, null, W / 2 + 20, 980 + fl + (1 - k) * 900, 860, rot, k, { r: 22 });
  if (h) sheen(ctx, W / 2 + 20 - 430, 980 + fl - h / 2, 860, h, prog(u, 8.2, 9.6));
  pillTag(ctx, 'CARTES DE VISITE · ASSOCIATION', X0 + 40, 1270 + fl, springU(u, 7.3, SPRING.snappy));
}

// ---------------------------------------------------------------- S3 « Mes premiers avis : cinq étoiles. » (u 11.6..19.7)
const ARC = [[-60, 360], [260, 120], [640, 90], [1000, 280]];
function sAvis(ctx, u, t, IMG) {
  bg(ctx, t, 1);
  // comète qui dessine l'arc puis dépose 5 étoiles
  const cp = E.inOutCubic(prog(u, 11.5, 13.9));
  comet(ctx, ARC, cp, 7);
  for (let i = 0; i < 5; i++) {
    const s = 0.12 + i * 0.19, q = 1 - s, x = q * q * q * ARC[0][0] + 3 * q * q * s * ARC[1][0] + 3 * q * s * s * ARC[2][0] + s * s * s * ARC[3][0];
    const y = q * q * q * ARC[0][1] + 3 * q * q * s * ARC[1][1] + 3 * q * s * s * ARC[2][1] + s * s * s * ARC[3][1];
    const k = springU(u, 12.3 + i * 0.4, SPRING.wobbly);
    // les étoiles quittent l'arc et viennent s'aligner sous le titre
    const m = E.inOutCubic(prog(u, 14.4, 15.1));
    star(ctx, lerp(x, X0 + 46 + i * 92, m), lerp(y, 520, m), 40, k, 0, 1 + 0.6 * bump(u, 12.3 + i * 0.4, 0.4));
  }
  kicker(ctx, 'AVIS GOOGLE · CAPTURES RÉELLES', 300, E.outCubic(prog(u, 11.6, 12.2)));
  line(ctx, 'Mes premiers avis :', X0 - 4, 420, font(76, 800, D), C.white, u, 11.7, { track: -2, stagger: 0.02 });
  goldLine(ctx, 'cinq étoiles.', X0 + 500, 545, 92, A, 400, u, 14.2, { stagger: 0.03, drop: 70, sh: lerp(-2, 13, prog(u, 15, 16.4)) });
  // vraies captures Google
  const k1 = springU(u, 15.0, SPRING.bouncy), k2 = springU(u, 17.0, SPRING.bouncy);
  const f1 = Math.sin(t * 1.2) * 8, f2 = Math.sin(t * 1.2 + 1.5) * 8;
  floatCard(ctx, IMG.avis1, [0, 0, 1179, 560], W / 2 - 20, 860 + f1 + (1 - k1) * 1100, 880, -0.025, k1, { r: 28 });
  floatCard(ctx, IMG.avis2, [0, 0, 1179, 380], W / 2 + 30, 1300 + f2 + (1 - k2) * 1100, 860, 0.03, k2, { r: 28 });
}

// ---------------------------------------------------------------- S4 « Mon propre site. » (u 19.7..26.7)
const PH = { w: 560, h: 1150 };
function phone(ctx, x, y, w, h, draw) {
  ctx.save(); shadow(ctx, 100, 50, 0.65); box(ctx, x, y, w, h, w * 0.14, '#07060b'); noShadow(ctx);
  const gr = ctx.createLinearGradient(x, y, x + w, y + h); gr.addColorStop(0, 'rgba(246,220,166,0.7)'); gr.addColorStop(0.5, 'rgba(138,95,46,0.4)'); gr.addColorStop(1, 'rgba(246,220,166,0.6)');
  ctx.strokeStyle = gr; ctx.lineWidth = 4; rrect(ctx, x + 2, y + 2, w - 4, h - 4, w * 0.14); ctx.stroke();
  const b = w * 0.035, sx = x + b, sy = y + b, sw = w - 2 * b, sh = h - 2 * b;
  ctx.save(); rrect(ctx, sx, sy, sw, sh, w * 0.11); ctx.clip(); draw(ctx, sx, sy, sw, sh); ctx.restore();
  box(ctx, x + w / 2 - w * 0.14, sy + w * 0.03, w * 0.28, w * 0.075, w * 0.04, '#000');
  ctx.restore();
}
function sSite(ctx, u, t, IMG) {
  bg(ctx, t, 0.9);
  kicker(ctx, 'EXEMPLE : MON PROPRE SITE', 330, E.outCubic(prog(u, 19.7, 20.3)));
  line(ctx, 'Mon propre', X0 - 4, 470, font(104, 900, D), C.white, u, 19.6, { track: -4 });
  goldLine(ctx, 'site.', X0 + 590, 470, 128, A, 400, u, 20.5, { stagger: 0.05, drop: 100, sh: lerp(-2, 6, prog(u, 22, 23.2)) });
  const k = springU(u, 19.75, SPRING.snappy);
  const x = (W - PH.w) / 2 + 40, y = 560 + (1 - k) * 1400, rot = 0.05 * (1 - clamp(k)) - 0.03 + 0.012 * Math.sin(t * 1.1);
  ctx.save(); ctx.translate(x + PH.w / 2, y + PH.h / 2); ctx.rotate(rot); ctx.translate(-(x + PH.w / 2), -(y + PH.h / 2));
  phone(ctx, x, y, PH.w, PH.h, (c, sx, sy, sw, sh) => {
    const img = IMG.site; if (!img) return;
    const sc = sw / img.width, visH = sh / sc, p = E.inOutCubic(prog(u, 22, 26.2));
    crop(c, img, [0, Math.min(img.height - visH, p * 4200), img.width, visH], sx, sy, sw, sh);
  });
  ctx.restore();
}

// ---------------------------------------------------------------- S5 « Et en 2027… votre projet ? » (u 26.7..32.6)
function sNext(ctx, u, t) {
  bg(ctx, t, 1.1);
  const hp = comet(ctx, [[-80, 1500], [300, 1300], [700, 900], [1160, 760]], E.inOutCubic(prog(u, 26.6, 27.6)), 8);
  line(ctx, 'Et en', X0, 640, font(90, 500, D), C.white, u, 26.6, { stagger: 0.03 });
  goldLine(ctx, '2027,', X0 - 10, 900, 300, A, 400, u, 27.3, { stagger: 0.07, drop: 220, sh: lerp(-2, 7, prog(u, 28.2, 29.8)), track: -6 });
  line(ctx, 'votre', X0, 1060, font(110, 900, D), C.white, u, 28.9, { track: -3 });
  goldLine(ctx, 'projet ?', X0 + 330, 1060, 132, A, 400, u, 29.3, { stagger: 0.04, drop: 100, sh: lerp(-2, 10, prog(u, 30, 31.4)) });
  for (let i = 0; i < 6; i++) sparkle(ctx, X0 + 320 + hash01(i, 61) * 520, 930 + hash01(i, 62) * 170, 6 + hash01(i, 63) * 12, 0.9 * bump(u, 29.8 + i * 0.25, 0.6));
}

// ---------------------------------------------------------------- S6 carte de fin (u 32.6..40)
const PILL = { x: X0, y: 1170, w: W - 2 * X0, h: 140 };
function sEnd(ctx, u, t, IMG) {
  bg(ctx, t, 1);
  // cadre art déco qui se trace
  const p = E.inOutCubic(prog(u, 32.4, 33.4));
  if (p > 0) {
    ctx.save(); ctx.strokeStyle = 'rgba(214,169,106,0.6)'; ctx.lineWidth = 2;
    const m = 44, L = (W - 2 * m) * 2 + (H - 2 * m) * 2;
    ctx.setLineDash([L * p, L]); rrect(ctx, m, m, W - 2 * m, H - 2 * m, 6); ctx.stroke(); ctx.setLineDash([]);
    ctx.globalAlpha = p; ctx.lineWidth = 1; rrect(ctx, m + 14, m + 14, W - 2 * m - 28, H - 2 * m - 28, 4); ctx.stroke();
    for (const [cx, cy] of [[m, m], [W - m, m], [m, H - m], [W - m, H - m]]) sparkle(ctx, cx, cy, 14, p);
    ctx.restore();
  }
  // le vrai logo il4n. (blanc + point or)
  const k = springU(u, 32.6, SPRING.bouncy);
  if (IMG.logo && k > 0) {
    const w = 640, h = w * IMG.logo.height / IMG.logo.width, x = (W - w) / 2, y = 540 + (1 - k) * 160;
    ctx.save(); ctx.globalAlpha = clamp(k * 1.5); ctx.shadowColor = 'rgba(246,220,166,0.35)'; ctx.shadowBlur = 40;
    ctx.drawImage(IMG.logo, x, y, w, h); ctx.restore();
    sheen(ctx, x, y, w, h, prog(u, 34, 35.4));
  }
  const t1 = springU(u, 33.8, SPRING.gentle);
  ctx.save(); ctx.globalAlpha = clamp(t1 * 1.4);
  text(ctx, 'Merci pour cette première année.', W / 2, 980 - (1 - t1) * 30, font(60, 400, A), C.goldL, 'center');
  text(ctx, 'Graphisme & sites internet · Sarrians', W / 2, 1050 - (1 - t1) * 30, font(34, 600, D), C.muted, 'center', 1);
  ctx.restore();
  const kp = springU(u, 33.3, SPRING.bouncy);
  if (kp > 0) {
    const br = (0.7 + 0.3 * clamp(kp, 0, 1.1)) * (1 + 0.035 * bump(u, 36.4, 0.6) + 0.03 * bump(u, 38.4, 0.6));
    ctx.save(); ctx.translate(PILL.x + PILL.w / 2, PILL.y + PILL.h / 2); ctx.scale(br, br); ctx.translate(-(PILL.x + PILL.w / 2), -(PILL.y + PILL.h / 2));
    ctx.globalAlpha = clamp(kp * 2);
    const g = ctx.createLinearGradient(PILL.x, PILL.y, PILL.x, PILL.y + PILL.h); g.addColorStop(0, C.goldL); g.addColorStop(1, C.gold);
    ctx.shadowColor = 'rgba(246,220,166,0.45)'; ctx.shadowBlur = 40; box(ctx, PILL.x, PILL.y, PILL.w, PILL.h, PILL.h / 2, g); noShadow(ctx);
    text(ctx, 'Écrivez-moi en privé', PILL.x + 60, PILL.y + PILL.h / 2 + 20, font(58, 800, D), C.ink);
    arrowNE(ctx, PILL.x + PILL.w - 100, PILL.y + PILL.h / 2 - 21, 40, C.ink, 7);
    ctx.restore();
  }
}

// ---------------------------------------------------------------- sous-titres (mots Whisper)
function subtitles(ctx, t) {
  const g = SUBS.find((s) => t >= s.t0 && t < s.t1); if (!g) return;
  const k = clamp((t - g.t0) / 0.18), s = E.outBack(k, 2), f = font(60, 800, D);
  ctx.font = f; let total = 0; const ws = g.words.map((w) => { const m = ctx.measureText(w.w + ' ').width; total += m; return m; });
  const y = 1460;
  ctx.save(); ctx.globalAlpha = 0.6 * clamp(k * 2); box(ctx, W / 2 - total / 2 - 30, y - 62, total + 40, 88, 26, '#0a0910'); ctx.restore();
  ctx.save(); ctx.translate(W / 2, y - 18); ctx.scale(s, s); ctx.translate(-W / 2, -(y - 18));
  let x = W / 2 - total / 2 + 4; g.words.forEach((w, i) => { text(ctx, w.w, x, y, f, w.key ? C.goldL : C.white); x += ws[i]; });
  ctx.restore();
}

// ---------------------------------------------------------------- montage
M.film({
  fonts: [font(100, 900, D), font(100, 800, D), font(100, 700, D), font(100, 600, D), font(100, 500, D), font(100, 400, A)],
  images: { cartes: 'assets/cartes_asso.png', avis1: 'assets/avis_capture.png', avis2: 'assets/avis_caroline.png', site: 'assets/site_mobile_full.png', logo: 'assets/logo_blanc.png' },
  hits: HITS,
  draw(ctx, u, t, IMG) {
    if (u < 5.6) sHook(ctx, u, t);
    else if (u < 11.6) {
      const k = springU(u, 5.6, SPRING.snappy);                                  // zoom traversant : 2026 grossit et s'efface
      if (k < 0.995) { ctx.save(); M.zoomAbout(ctx, 1 * (6 / 1) ** clamp(k), X0 + 300, 720); ctx.globalAlpha = 1 - clamp(k); sHook(ctx, u, t); ctx.restore(); }
      ctx.save(); ctx.globalAlpha = clamp(k * 1.4); sClient(ctx, u, t, IMG); ctx.restore();
    } else if (u < 19.7) {
      const k = springU(u, 11.6, SPRING.snappy);                                  // whip horizontal
      if (k < 0.995) { ctx.save(); ctx.translate(k * W, 0); sClient(ctx, u, t, IMG); ctx.restore(); }
      ctx.save(); ctx.translate(-(1 - Math.min(1, k)) * W, 0); sAvis(ctx, u, t, IMG); ctx.restore();
    } else if (u < 26.7) {
      const k = E.inOutCubic(prog(u, 19.7, 20.15));                               // volet vertical
      if (k < 1) { ctx.save(); ctx.translate(0, -k * H); sAvis(ctx, u, t, IMG); ctx.restore(); }
      ctx.save(); ctx.translate(0, (1 - k) * H); sSite(ctx, u, t, IMG); ctx.restore();
    } else if (u < 32.6) {
      const k = E.inOutCubic(prog(u, 26.6, 27.2));                                // fondu par la comète
      if (k < 1) { ctx.save(); sSite(ctx, u, t, IMG); ctx.restore(); }
      ctx.save(); ctx.globalAlpha = k; sNext(ctx, u, t); ctx.restore();
    } else {
      const k = E.inOutCubic(prog(u, 32.6, 33.1));
      if (k < 1) { ctx.save(); ctx.globalAlpha = 1 - k; sNext(ctx, u, t); ctx.restore(); }
      ctx.save(); ctx.globalAlpha = Math.max(k, 0.001); sEnd(ctx, u, t, IMG); ctx.restore();
    }
    subtitles(ctx, t);
  },
});
