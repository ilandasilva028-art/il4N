// IL4N — Offre de Noël « sites internet ». Fonction pure du temps : window.seek(t) peint l'image t.
// 128 bpm, 40 beats (18,75 s), 9:16. Voix off : clone de la voix d'IL4N (voix/ref22.wav).
// Prix : site de Noël d'IL4N (site-noel/index.html, capture datée du 07/12/2026) : création 290 → 261 €, gestion 100 → 90 € la 1re année.
import * as M from './lib/motion.js';
import { SUBS } from './subs.js';

const { W, H, E, prog, lerp, clamp, springU, SPRING, wobble, font, layout, glyph, text, fill, rrect, mix, bump, hash01, cover, crop } = M;
const C = { night: '#111018', night2: '#1b1825', paper: '#f4f0e8', white: '#fffdf8', ink: '#17131d', gold: '#d6a96a', gold2: '#9a663e', muted: '#a49eaa', red: '#b0482f', red2: '#d4553a', green: '#3f8a62' };
const D = 'Display', A = 'Accent';
const X0 = 84;

const HITS = [
  [0, 'Je crée', 'impact'],
  [0.6, 'votre site', 'pop', { pitch: 'D6' }],
  [2.6, 'Et je le gère', 'pop', { pitch: 'F#6' }],
  [3.4, 'guirlande', 'bell', { pitch: 'A6' }],
  [5.6, 'whip vers le téléphone', 'whoosh', { len: 0.45, from: 2400, to: 500 }],
  [6.3, 'téléphone posé', 'thud'],
  [8.2, 'défilement', 'riser', { len: 1.6 }],
  [9.6, 'lisible', 'tick'],
  [11.75, 'whip', 'whoosh', { len: 0.4, from: 2600, to: 600, pan: 0.3 }],
  [12, 'DROP : carte site', 'impact'],
  [15.2, 'barre 290', 'whoosh', { len: 0.25, from: 3200, to: 1200 }],
  [14.4, 'tampon -10 %', 'thud'],
  [17.2, 'compteur 261', 'type', { n: 10, len: 0.9 }],
  [18.1, '261 €', 'bell', { pitch: 'D6' }],
  [22.7, 'volet', 'whoosh', { len: 0.35, from: 400, to: 1800 }],
  [23.2, 'carte option', 'thud'],
  [24.2, 'barre 100', 'whoosh', { len: 0.25, from: 3200, to: 1200 }],
  [25.8, '90 €', 'bell', { pitch: 'F#6' }],
  [27.4, '1re année', 'tick'],
  [30.6, 'vers la fin', 'whoosh', { len: 0.3, from: 1800, to: 400 }],
  [31, 'carte de fin', 'impact'],
  [31.6, 'logo', 'bell', { pitch: 'D6' }],
  [33.6, 'pastille', 'pop', { pitch: 'A6' }],
  [35.6, 'respiration', 'tick'],
  [37.6, 'respiration', 'tick'],
];

// ---------------------------------------------------------------- helpers
const box = (ctx, x, y, w, h, r, c) => { rrect(ctx, x, y, w, h, r); ctx.fillStyle = c; ctx.fill(); };
function shadow(ctx, blur, y, a = 0.45) { ctx.shadowColor = `rgba(0,0,0,${a})`; ctx.shadowBlur = blur; ctx.shadowOffsetY = y; }
function noShadow(ctx) { ctx.shadowColor = 'transparent'; ctx.shadowBlur = 0; ctx.shadowOffsetY = 0; }
function kicker(ctx, s, y, color, a = 1, x = X0) {
  if (a <= 0) return;
  ctx.save(); ctx.globalAlpha = clamp(a); ctx.fillStyle = color; ctx.fillRect(x, y - 12, 56 * clamp(a), 3);
  text(ctx, s, x + 76 - (1 - clamp(a)) * 30, y, font(30, 700, D), color, 'left', 5); ctx.restore();
}
function springLine(ctx, str, x, base, f, color, u, u0, { stagger = 0.03, drop = 130, cfg = SPRING.bouncy, track = 0 } = {}) {
  const L = layout(ctx, str, f, track);
  L.glyphs.forEach((g, j) => {
    const k = springU(u, u0 + j * stagger, cfg); if (k <= 0.001) return;
    glyph(ctx, g.ch, x + g.cx, base + (1 - k) * drop, f, color, clamp(k, 0, 1.3), clamp(k, 0, 1.3));
  });
  return L;
}
function arrowNE(ctx, x, y, s, color, lw) {
  ctx.save(); ctx.strokeStyle = color; ctx.lineWidth = lw; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  ctx.beginPath(); ctx.moveTo(x, y + s); ctx.lineTo(x + s, y); ctx.moveTo(x + s * 0.25, y); ctx.lineTo(x + s, y); ctx.lineTo(x + s, y + s * 0.75); ctx.stroke(); ctx.restore();
}
function halo(ctx, x, y, r, a, rgb = '214,169,106') {
  const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
}
// vrai flocon à 6 branches
function flake(ctx, x, y, r, rot, a, color) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.globalAlpha = a; ctx.strokeStyle = color; ctx.lineWidth = Math.max(1.2, r * 0.13); ctx.lineCap = 'round';
  for (let i = 0; i < 6; i++) {
    ctx.rotate(Math.PI / 3); ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(0, -r);
    ctx.moveTo(0, -r * 0.55); ctx.lineTo(-r * 0.24, -r * 0.78); ctx.moveTo(0, -r * 0.55); ctx.lineTo(r * 0.24, -r * 0.78); ctx.stroke();
  }
  ctx.restore();
}
function snow(ctx, t, alpha = 1, n = 34) {
  for (let i = 0; i < n; i++) {
    const depth = hash01(i, 21), sp = 50 + depth * 110, r = 6 + depth * 16, x0 = hash01(i, 22) * W, ph = hash01(i, 23) * (H + 80);
    const y = ((t * sp + ph) % (H + 80)) - 40, x = x0 + Math.sin(t * (0.5 + hash01(i, 24) * 0.6) + i) * (20 + depth * 30);
    flake(ctx, x, y, r, t * (0.3 + hash01(i, 25)) * (i % 2 ? 1 : -1), alpha * (0.18 + depth * 0.45), hash01(i, 26) > 0.7 ? C.gold : C.white);
  }
}
// guirlande : ampoules or / rouge / vert, scintillement
function garland(ctx, t, k = 1, y0 = 140) {
  if (k <= 0) return;
  const n = 11, drop = (1 - k) * -220;
  ctx.save(); ctx.globalAlpha = clamp(k);
  ctx.strokeStyle = 'rgba(214,169,106,0.4)'; ctx.lineWidth = 3; ctx.beginPath();
  for (let i = 0; i <= 80; i++) { const p = i / 80, x = p * W, y = y0 + drop + Math.sin(p * Math.PI * 5) * 30; i ? ctx.lineTo(x, y) : ctx.moveTo(x, y); }
  ctx.stroke();
  const cols = ['#ffd98a', C.red2, '#7fd19a'];
  for (let i = 0; i < n; i++) {
    const p = (i + 0.5) / n, x = p * W, y = y0 + drop + Math.sin(p * Math.PI * 5) * 30 + 24;
    const tw = 0.5 + 0.5 * Math.sin(t * 3.2 + i * 1.9), c = cols[i % 3];
    const g = ctx.createRadialGradient(x, y, 0, x, y, 52); g.addColorStop(0, c + '88'); g.addColorStop(1, c + '00');
    ctx.globalAlpha = clamp(k) * (0.35 + 0.65 * tw); ctx.fillStyle = g; ctx.fillRect(x - 52, y - 52, 104, 104);
    ctx.globalAlpha = clamp(k); ctx.beginPath(); ctx.ellipse(x, y, 11, 14, 0, 0, M.TAU); ctx.fillStyle = mix('#3a3340', c, 0.45 + 0.55 * tw); ctx.fill();
    ctx.fillStyle = '#6b6370'; ctx.fillRect(x - 6, y - 22, 12, 9);
  }
  ctx.restore();
}
function nightBg(ctx, t, { warm = 0.17 } = {}) {
  fill(ctx, C.night);
  halo(ctx, 820, 620, 860, warm);
  halo(ctx, 120, 1500, 700, 0.07, '176,72,47');
}
// prix barré qui se raye
function strikePrice(ctx, str, x, y, f, color, p) {
  text(ctx, str, x, y, f, color);
  if (p <= 0) return;
  ctx.font = f; const w = ctx.measureText(str).width;
  ctx.save(); ctx.strokeStyle = C.red2; ctx.lineWidth = 9; ctx.lineCap = 'round';
  ctx.beginPath(); ctx.moveTo(x - 8, y - 24); ctx.lineTo(x - 8 + (w + 16) * E.outCubic(clamp(p)), y - 24 - 14 * E.outCubic(clamp(p))); ctx.stroke(); ctx.restore();
}
// tampon rond « −10 % »
function stamp(ctx, cx, cy, r, k, u, u0) {
  if (k <= 0) return;
  const sq = 0.08 * wobble(u - u0 - 0.2, 2.6, 4);
  ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.22 + (1 - clamp(k)) * 0.8); ctx.scale(k * (1 + sq) * (1 + (1 - clamp(k)) * 0.6), k * (1 - sq) * (1 + (1 - clamp(k)) * 0.6));
  shadow(ctx, 30, 12, 0.35);
  ctx.beginPath(); ctx.arc(0, 0, r, 0, M.TAU); ctx.fillStyle = C.red; ctx.fill(); noShadow(ctx);
  ctx.strokeStyle = 'rgba(255,253,248,0.65)'; ctx.lineWidth = 4; ctx.setLineDash([10, 8]); ctx.beginPath(); ctx.arc(0, 0, r - 16, 0, M.TAU); ctx.stroke(); ctx.setLineDash([]);
  text(ctx, '−10 %', 0, 20, font(r * 0.5, 900, D), C.white, 'center', -2);
  text(ctx, 'NOËL', 0, r * 0.62, font(r * 0.2, 800, D), C.white, 'center', 4);
  ctx.restore();
}
// reflet qui balaie (sweep lumineux)
function sheen(ctx, x, y, w, h, p) {
  if (p <= 0 || p >= 1) return;
  ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip();
  const sx = lerp(x - w * 0.4, x + w * 1.2, p);
  const g = ctx.createLinearGradient(sx - 120, 0, sx + 120, 0);
  g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(0.5, 'rgba(255,240,210,0.35)'); g.addColorStop(1, 'rgba(255,255,255,0)');
  ctx.fillStyle = g; ctx.transform(1, 0, -0.35, 1, 0, 0); ctx.fillRect(sx - 120, y, 240, h); ctx.restore();
}

// ---------------------------------------------------------------- S1 accroche (u 0..5.6)
function sHook(ctx, u, t) {
  nightBg(ctx, t);
  snow(ctx, t, 1);
  garland(ctx, t, springU(u, 3.2, SPRING.gentle));
  kicker(ctx, 'OFFRE DE NOËL · SITES INTERNET', 470, C.gold, E.outCubic(prog(u, -0.2, 0.7)));
  springLine(ctx, 'Je crée', X0 - 6, 650, font(178, 900, D), C.white, u, -0.3, { track: -7, drop: 170 });
  springLine(ctx, 'votre site.', X0 - 6, 820, font(178, 900, D), C.white, u, 0.45, { track: -7, drop: 170 });
  springLine(ctx, 'Et je le gère', X0, 990, font(120, 400, A), C.gold, u, 2.55, { stagger: 0.025, drop: 100 });
  springLine(ctx, 'pour vous.', X0, 1120, font(120, 400, A), C.gold, u, 3.05, { stagger: 0.025, drop: 100 });
  // trait or qui souligne « gère »
  const p = E.inOutCubic(prog(u, 3.4, 4.2));
  if (p > 0) { ctx.save(); ctx.strokeStyle = C.gold; ctx.lineWidth = 6; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(X0 + 380, 1012); ctx.quadraticCurveTo(X0 + 520, 1036, X0 + 380 + 330 * p, 1010); ctx.stroke(); ctx.restore(); }
}

// ---------------------------------------------------------------- S2 téléphone, vrai site de Noël (u 5.6..11.75)
const PH = { w: 600, h: 1240 };
function phone(ctx, x, y, w, h, draw) {
  ctx.save(); shadow(ctx, 90, 44, 0.6); box(ctx, x, y, w, h, w * 0.14, '#08070c'); noShadow(ctx);
  ctx.strokeStyle = 'rgba(255,255,255,0.15)'; ctx.lineWidth = 2; rrect(ctx, x + 1, y + 1, w - 2, h - 2, w * 0.14); ctx.stroke();
  const b = w * 0.035, sx = x + b, sy = y + b, sw = w - 2 * b, sh = h - 2 * b;
  ctx.save(); rrect(ctx, sx, sy, sw, sh, w * 0.11); ctx.clip(); draw(ctx, sx, sy, sw, sh); ctx.restore();
  box(ctx, x + w / 2 - w * 0.14, sy + w * 0.03, w * 0.28, w * 0.075, w * 0.04, '#000');
  ctx.restore();
}
function sPhone(ctx, u, t, IMG) {
  nightBg(ctx, t, { warm: 0.12 });
  snow(ctx, t, 0.6, 22);
  const k = springU(u, 5.8, SPRING.snappy);
  const x = 400, y = 380 + (1 - k) * 1400;
  const tilt = -0.05 + 0.03 * wobble(u - 6.3, 2.0, 4);
  ctx.save(); ctx.translate(x + PH.w / 2, y + PH.h / 2); ctx.rotate(tilt); ctx.translate(-(x + PH.w / 2), -(y + PH.h / 2));
  phone(ctx, x, y, PH.w, PH.h, (c, sx, sy, sw, sh) => {
    const img = IMG.mfull || IMG.mhero; if (!img) return;
    const sc = sw / img.width, visH = sh / sc;
    const p = E.inOutCubic(prog(u, 8.2, 10.6));
    const yy = Math.min(img.height - visH, p * 1900);
    crop(c, img, [0, yy, img.width, visH], sx, sy, sw, sh);
  });
  ctx.restore();
  // légende honnête + texte à gauche
  const kl = springU(u, 6.4, SPRING.gentle);
  kicker(ctx, 'EXEMPLE', 470, C.gold, kl);
  ctx.save(); ctx.globalAlpha = clamp(kl * 1.4);
  text(ctx, 'mon propre', X0, 545 - (1 - kl) * 30, font(46, 800, D), C.white);
  text(ctx, 'site', X0, 598 - (1 - kl) * 30, font(46, 800, D), C.white);
  text(ctx, 'capture du 07/12', X0, 646, font(28, 500, D), C.muted);
  ctx.restore();
  springLine(ctx, 'Lisible', X0, 870, font(92, 400, A), C.gold, u, 9.4, { stagger: 0.03, drop: 80 });
  springLine(ctx, 'sur', X0, 960, font(92, 400, A), C.gold, u, 9.6, { stagger: 0.03, drop: 80 });
  springLine(ctx, 'téléphone.', X0, 1050, font(92, 400, A), C.gold, u, 9.8, { stagger: 0.025, drop: 80 });
}

// ---------------------------------------------------------------- carte de prix (vraie capture recadrée) + gros prix animé
// card_*.png = 1108×1262 (capture du site de Noël, 2x)
function priceScene(ctx, u, t, IMG, o) {
  nightBg(ctx, t, { warm: 0.14 });
  snow(ctx, t, 0.55, 22);
  kicker(ctx, o.kicker, 330, C.gold, E.outCubic(prog(u, o.u0, o.u0 + 0.6)));
  // capture réelle qui arrive, inclinée
  const k = springU(u, o.u0 + 0.1, SPRING.bouncy);
  const cw = 620, ch = cw * 1262 / 1108, cx = W - 56 - cw, cy = 390 + (1 - k) * 1300;
  const q = 0.02 * wobble(u - o.u0 - 0.6, 2.2, 5);
  if (k > 0 && IMG[o.img]) {
    ctx.save(); ctx.translate(cx + cw / 2, cy + ch / 2); ctx.rotate(0.045 + q); ctx.translate(-(cx + cw / 2), -(cy + ch / 2));
    shadow(ctx, 70, 30, 0.55); box(ctx, cx, cy, cw, ch, 26, C.night2); noShadow(ctx);
    ctx.save(); rrect(ctx, cx, cy, cw, ch, 26); ctx.clip(); ctx.drawImage(IMG[o.img], cx, cy, cw, ch);
    ctx.restore(); sheen(ctx, cx, cy, cw, ch, prog(u, o.cnt + 0.6, o.cnt + 1.8)); ctx.restore();
  }
  // ancien prix barré
  const ko = springU(u, o.u0 + 0.8, SPRING.snappy);
  if (ko > 0) { ctx.save(); ctx.globalAlpha = clamp(ko * 1.5); strikePrice(ctx, o.old, X0, 900, font(84, 800, D), 'rgba(255,253,248,0.55)', prog(u, o.strike, o.strike + 0.5)); ctx.restore(); }
  // nouveau prix : compteur puis ressort
  const kc = prog(u, o.cnt, o.cnt + 0.9);
  if (kc > 0) {
    const val = Math.round(lerp(o.from, o.to, E.outCubic(kc)));
    const kb = springU(u, o.cnt + 0.9, SPRING.wobbly);
    const s = 1 + 0.12 * wobble(u - o.cnt - 0.9, 2.4, 4);
    ctx.save(); ctx.translate(X0, 1250); ctx.scale(s, s);
    text(ctx, `${val} €`, 0, 0, font(250, 900, D), mix(C.white, C.gold, clamp(kb)), 'left', -10);
    ctx.restore();
  }
  const ks = springU(u, o.cnt + 1.3, SPRING.gentle);
  ctx.save(); ctx.globalAlpha = clamp(ks * 1.4);
  text(ctx, o.sub1, X0, 1322 - (1 - ks) * 30, font(44, 700, D), C.white);
  if (o.sub2) text(ctx, o.sub2, X0, 1370 - (1 - ks) * 30, font(36, 500, D), C.muted);
  ctx.restore();
  if (o.stamp) stamp(ctx, X0 + 150, 620, 130, springU(u, o.u0 + 2.4, SPRING.wobbly), u, o.u0 + 2.4);
}
const P1 = { u0: 12, img: 'card_site', kicker: 'CRÉATION DU SITE', old: '290 €', from: 290, to: 261, strike: 15.2, cnt: 17.2, sub1: 'Offre de Noël −10 %', sub2: 'jusqu’au 31 décembre', stamp: true };
const P2 = { u0: 23, img: 'card_option', kicker: 'OPTION TRANQUILLITÉ', old: '100 €', from: 100, to: 90, strike: 24.2, cnt: 24.9, sub1: 'la 1re année · gestion du site', sub2: 'puis 100 € par an', stamp: false };

// ---------------------------------------------------------------- S5 carte de fin (u 31..40)
const PILL = { x: X0, y: 1010, w: W - 2 * X0, h: 140 };
function sEnd(ctx, u, t) {
  nightBg(ctx, t);
  snow(ctx, t, 1);
  garland(ctx, t, 1);
  const L = springLine(ctx, 'il4n', X0 - 6, 580, font(190, 900, D), C.white, u, 31.1, { stagger: 0.06, drop: 150, track: -8 });
  const kd = springU(u, 31.6, SPRING.wobbly);
  if (kd > 0) { ctx.beginPath(); ctx.arc(X0 - 6 + L.width + 28, 567, 19 * kd, 0, M.TAU); ctx.fillStyle = C.gold; ctx.fill(); }
  // bonnet de Noël sur le i
  const kh = springU(u, 32, SPRING.bouncy);
  if (kh > 0) {
    ctx.save(); ctx.translate(X0 + 22, 420 - (1 - kh) * 200); ctx.rotate(-0.28);
    ctx.beginPath(); ctx.moveTo(-46, 0); ctx.quadraticCurveTo(10, -120, 88, -40); ctx.lineTo(46, 0); ctx.closePath(); ctx.fillStyle = C.red; ctx.fill();
    box(ctx, -56, -8, 112, 28, 14, C.white);
    ctx.beginPath(); ctx.arc(92, -40, 17, 0, M.TAU); ctx.fillStyle = C.white; ctx.fill(); ctx.restore();
  }
  const t1 = springU(u, 32.2, SPRING.gentle);
  ctx.save(); ctx.globalAlpha = clamp(t1 * 1.4);
  text(ctx, 'Votre site à 261 €.', X0, 760 - (1 - t1) * 40, font(108, 400, A), C.gold);
  text(ctx, 'Maquette gratuite · vous validez avant de payer', X0, 840 - (1 - t1) * 30, font(36, 600, D), C.white);
  text(ctx, 'Offre de Noël jusqu’au 31/12 · Sarrians, Vaucluse', X0, 892 - (1 - t1) * 30, font(32, 500, D), C.muted);
  ctx.restore();
  const kp = springU(u, 33.5, SPRING.bouncy);
  if (kp > 0) {
    const br = (0.7 + 0.3 * clamp(kp, 0, 1.1)) * (1 + 0.035 * bump(u, 35.6, 0.6) + 0.03 * bump(u, 37.6, 0.6));
    ctx.save(); ctx.translate(PILL.x + PILL.w / 2, PILL.y + PILL.h / 2); ctx.scale(br, br); ctx.translate(-(PILL.x + PILL.w / 2), -(PILL.y + PILL.h / 2));
    ctx.globalAlpha = clamp(kp * 2);
    box(ctx, PILL.x, PILL.y, PILL.w, PILL.h, PILL.h / 2, C.gold);
    text(ctx, 'Écrivez-moi en privé', PILL.x + 60, PILL.y + PILL.h / 2 + 20, font(58, 800, D), C.ink);
    arrowNE(ctx, PILL.x + PILL.w - 100, PILL.y + PILL.h / 2 - 21, 40, C.ink, 7);
    ctx.restore();
    ctx.save(); ctx.globalAlpha = clamp(kp);
    text(ctx, 'il4nstudio.netlify.app', X0 + 4, 1210, font(32, 600, D), C.muted, 'left', 1);
    ctx.restore();
  }
}

// ---------------------------------------------------------------- sous-titres synchronisés (mots Whisper)
function subtitles(ctx, t, u) {
  const g = SUBS.find((s) => t >= s.t0 && t < s.t1);
  if (!g) return;
  const k = clamp((t - g.t0) / 0.18);
  const s = E.outBack(k, 2);
  const f = font(64, 800, D);
  ctx.font = f;
  const parts = g.words; let total = 0; const ws = parts.map((w) => { const m = ctx.measureText(w.w + ' ').width; total += m; return m; });
  const y = g.y || 1455;
  // fond sombre doux derrière le groupe
  ctx.save(); ctx.globalAlpha = 0.55 * clamp(k * 2); box(ctx, W / 2 - total / 2 - 30, y - 64, total + 40, 92, 26, '#0b0a10'); ctx.restore();
  ctx.save(); ctx.translate(W / 2, y - 18); ctx.scale(s, s); ctx.translate(-W / 2, -(y - 18));
  let x = W / 2 - total / 2 + 4;
  parts.forEach((w, i) => { text(ctx, w.w, x, y, f, w.key ? C.gold : C.white); x += ws[i]; });
  ctx.restore();
}

// ---------------------------------------------------------------- montage
M.film({
  fonts: [font(100, 900, D), font(100, 800, D), font(100, 700, D), font(100, 600, D), font(100, 500, D), font(100, 400, A)],
  images: { mhero: 'assets/mobile_hero.png', mfull: 'assets/mobile_full.png', card_site: 'assets/card_site.png', card_option: 'assets/card_option.png' },
  hits: HITS,
  draw(ctx, u, t, IMG) {
    if (u < 5.6) sHook(ctx, u, t);
    else if (u < 11.75) {
      // whip vertical : l'accroche sort par le haut, le téléphone monte
      const k = springU(u, 5.6, SPRING.snappy);
      if (k < 0.995) { ctx.save(); ctx.translate(0, -k * H); sHook(ctx, u, t); ctx.restore(); }
      ctx.save(); ctx.translate(0, (1 - Math.min(1, k)) * H * 0.35); sPhone(ctx, u, t, IMG); ctx.restore();
    } else if (u < 22.7) {
      // whip horizontal vers la carte « création »
      const k = springU(u, 11.75, SPRING.snappy);
      if (k < 0.995) { ctx.save(); ctx.translate(-k * W, 0); sPhone(ctx, u, t, IMG); ctx.restore(); }
      ctx.save(); ctx.translate((1 - Math.min(1, k)) * W, 0); priceScene(ctx, u, t, IMG, P1); ctx.restore();
    } else if (u < 30.6) {
      // volet vertical : la carte « création » monte, la carte « option » arrive
      const k = E.inOutCubic(prog(u, 22.7, 23.15));
      if (k < 1) { ctx.save(); ctx.translate(0, -k * H); priceScene(ctx, u, t, IMG, P1); ctx.restore(); }
      ctx.save(); ctx.translate(0, (1 - k) * H); priceScene(ctx, u, t, IMG, P2); ctx.restore();
    } else {
      // cercle qui s'ouvre depuis le prix vers la carte de fin
      const m = E.inOutCubic(prog(u, 30.6, 31.15));
      sEnd(ctx, u, t);
      if (m < 1) {
        ctx.save(); ctx.beginPath(); ctx.rect(0, 0, W, H); ctx.arc(X0 + 200, 1360, Math.max(1, m * 2400), 0, M.TAU, true); ctx.clip('evenodd');
        priceScene(ctx, u, t, IMG, P2); ctx.restore();
      }
    }
    subtitles(ctx, t, u);
  },
});
