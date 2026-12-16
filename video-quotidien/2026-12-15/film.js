// IL4N — Vidéo du 15/12 « Lu ou jeté ? ». Fonction pure du temps : window.seek(t) peint l'image t.
// Temps en beats (u), 128 bpm, 28 beats (13,1 s).
import * as M from './lib/motion.js';
import { SUBS } from './subs.js';

const { W, H, E, prog, lerp, clamp, springU, SPRING, wobble, font, layout, glyph, text, fill, cover, crop, rrect, shake, mix, bump } = M;

const C = { night: '#111018', night2: '#1b1825', paper: '#f4f0e8', white: '#fffdf8', ink: '#17131d', gold: '#d6a96a', gold2: '#9a663e', muted: '#a49eaa', ink2: '#6d6870', yellow: '#ffd60a', black: '#0d0d10', red: '#ff4b33', green: '#1f8a4c' };
const D = 'Display', A = 'Accent';
const X0 = 76;

const HITS = [
  [0, 'LU', 'impact'],
  [1.5, 'JETÉ', 'thud'],
  [3.1, 'flyer', 'pop', { pitch: 'A5' }],
  [4.0, 'croix', 'boing', { pitch: 'D5', to: 'A4' }],
  [5.6, 'whip', 'whoosh', { len: 0.35, from: 400, to: 1800 }],
  [6.1, 'carte', 'thud'],
  [8.2, 'net', 'blip', { pitch: 'D6' }],
  [10.4, 'message', 'pop', { pitch: 'D6' }],
  [12.2, 'chiffre', 'pop', { pitch: 'F6' }],
  [14.1, 'contact', 'pop', { pitch: 'A6' }],
  [15.9, 'whip', 'whoosh', { len: 0.4, from: 2400, to: 500 }],
  [16.4, 'carte prix', 'thud'],
  [19.8, 'cercle', 'blip', { pitch: 'A5' }],
  [21.2, 'dès 16', 'impact'],
  [23.7, 'validez', 'pop', { pitch: 'D6' }],
  [28.7, 'volet', 'whoosh', { len: 0.3, from: 400, to: 1800 }],
  [29.2, 'carte de fin', 'impact'],
  [29.8, 'logo', 'bell', { pitch: 'D6' }],
];

// ---------------------------------------------------------------- helpers
const box = (ctx, x, y, w, h, r, color) => { rrect(ctx, x, y, w, h, r); ctx.fillStyle = color; ctx.fill(); };
function shadow(ctx, blur, y, a = 0.45) { ctx.shadowColor = `rgba(0,0,0,${a})`; ctx.shadowBlur = blur; ctx.shadowOffsetY = y; }
function noShadow(ctx) { ctx.shadowColor = 'transparent'; ctx.shadowBlur = 0; ctx.shadowOffsetY = 0; }

function springLine(ctx, str, x, base, f, color, u, u0, { stagger = 0.03, drop = 130, cfg = SPRING.bouncy, track = 0 } = {}) {
  const L = layout(ctx, str, f, track);
  L.glyphs.forEach((g, j) => {
    const k = springU(u, u0 + j * stagger, cfg);
    if (k <= 0.001) return;
    glyph(ctx, g.ch, x + g.cx, base + (1 - k) * drop, f, color, clamp(k, 0, 1.3), clamp(k, 0, 1.3));
  });
  return L;
}
function kicker(ctx, str, y, color, a = 1) {
  ctx.save(); ctx.globalAlpha = a;
  ctx.fillStyle = color; ctx.fillRect(X0, y - 12, 56, 3);
  text(ctx, str, X0 + 76, y, font(30, 700, D), color, 'left', 5);
  ctx.restore();
}
function tag(ctx, str, x, y, bg, fg) {
  ctx.font = font(30, 800, D); const w = ctx.measureText(str).width + 5 * str.length + 52;
  box(ctx, x, y, w, 60, 30, bg); text(ctx, str, x + 26, y + 41, font(30, 800, D), fg, 'left', 5);
}
function honest(ctx, x, y, a = 1) {   // mention « exemple » toujours lisible
  ctx.save(); ctx.globalAlpha = a;
  const s = 'Exemple · commerce imaginaire'; ctx.font = font(28, 600, D); const w = ctx.measureText(s).width + 44;
  box(ctx, x - w, y, w, 52, 26, 'rgba(17,16,24,0.82)'); text(ctx, s, x - w + 22, y + 35, font(28, 600, D), C.white);
  ctx.restore();
}
function check(ctx, cx, cy, r, p, bg, fg) {
  if (p <= 0) return;
  const s = E.outBack(clamp(p * 1.6), 2.2);
  ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s);
  ctx.beginPath(); ctx.arc(0, 0, r, 0, M.TAU); ctx.fillStyle = bg; ctx.fill();
  const q = clamp((p - 0.3) / 0.7);
  ctx.strokeStyle = fg; ctx.lineWidth = r * 0.22; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  const pts = [[-0.42, 0.02], [-0.12, 0.32], [0.45, -0.3]];
  ctx.beginPath(); ctx.moveTo(pts[0][0] * r, pts[0][1] * r);
  const a = clamp(q * 2), b = clamp(q * 2 - 1);
  ctx.lineTo(lerp(pts[0][0], pts[1][0], a) * r, lerp(pts[0][1], pts[1][1], a) * r);
  if (b > 0) ctx.lineTo(lerp(pts[1][0], pts[2][0], b) * r, lerp(pts[1][1], pts[2][1], b) * r);
  ctx.stroke(); ctx.restore();
}
function arrowNE(ctx, x, y, s, color, lw) {
  ctx.save(); ctx.strokeStyle = color; ctx.lineWidth = lw; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  ctx.beginPath(); ctx.moveTo(x, y + s); ctx.lineTo(x + s, y); ctx.moveTo(x + s * 0.25, y); ctx.lineTo(x + s, y); ctx.lineTo(x + s, y + s * 0.75); ctx.stroke(); ctx.restore();
}
function halo(ctx, x, y, r, a) {
  const g = ctx.createRadialGradient(x, y, 0, x, y, r);
  g.addColorStop(0, `rgba(214,169,106,${a})`); g.addColorStop(1, 'rgba(214,169,106,0)');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
}


const TL = { s2: 6.0, s3: 10.3, s4: 16.3, s5: 23.6, end: 29.2 };   // débuts de scène (beats) : calés sur la voix
const dots = (ctx, u) => {
  ctx.fillStyle = 'rgba(13,13,16,0.10)';
  for (let y = 20; y < H; y += 56) for (let x = 20 + ((y / 56) % 2) * 28; x < W; x += 56) ctx.fillRect(x, y, 5, 5);
};
function ribbon(ctx, u) {
  ctx.save(); ctx.translate(540, 90); ctx.rotate(-0.045);
  box(ctx, -700, -42, 1400, 84, 0, C.black);
  const s = 'FLYER · '.repeat(14), off = -((u * 90) % 330);
  ctx.font = font(44, 800, D); ctx.fillStyle = C.yellow; ctx.fillText(s, -700 + off, 14);
  ctx.restore();
}
function flyerCard(ctx, cx, cy, w, h, rot, clean, a = 1) {
  ctx.save(); ctx.globalAlpha = a; ctx.translate(cx, cy); ctx.rotate(rot);
  shadow(ctx, 70, 30, 0.35); box(ctx, -w / 2, -h / 2, w, h, 22, C.white); noShadow(ctx);
  if (!clean) {   // flyer brouillon : tout en petit, rien ne ressort
    ctx.fillStyle = '#c9c4b8';
    for (let i = 0; i < 17; i++) { const ww = (0.88 - ((i * 37) % 31) / 100) * (w - 70); ctx.fillRect(-w / 2 + 35, -h / 2 + 40 + i * (h - 80) / 17, ww, 10); }
  }
  ctx.restore();
}
function cleanFlyer(ctx, u, cx, cy, w, h, rot, hl) {   // hl = [message, chiffre, contact] intensité 0..1
  ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot);
  shadow(ctx, 70, 30, 0.35); box(ctx, -w / 2, -h / 2, w, h, 22, C.white); noShadow(ctx);
  const px = (v) => ctx.save(), pop = (k) => 1 + 0.07 * k;
  // 1 message : gros titre
  ctx.save(); ctx.translate(0, -h / 2 + 110); ctx.scale(pop(hl[0]), pop(hl[0]));
  box(ctx, -w * 0.4, -40, w * 0.8, 62, 10, C.black); box(ctx, -w * 0.4, 36, w * 0.55, 46, 10, C.black); ctx.restore();
  ctx.fillStyle = '#d8d3c6'; for (let i = 0; i < 3; i++) ctx.fillRect(-w * 0.4, -h / 2 + 230 + i * 30, w * (0.8 - i * 0.12), 12);
  // 2 chiffre : pastille
  ctx.save(); ctx.translate(w * 0.2, 10); ctx.scale(pop(hl[1]) , pop(hl[1])); ctx.rotate(0.12);
  ctx.beginPath(); ctx.arc(0, 0, 96, 0, M.TAU); ctx.fillStyle = C.red; ctx.fill();
  text(ctx, '10 h', 0, 20, font(60, 900, D), C.white, 'center'); ctx.restore();
  // 3 contact : bandeau jaune
  ctx.save(); ctx.translate(0, h / 2 - 90); ctx.scale(pop(hl[2]), pop(hl[2]));
  box(ctx, -w * 0.4, -44, w * 0.8, 88, 22, C.yellow); text(ctx, 'Écrivez-moi ↗', 0, 16, font(40, 800, D), C.black, 'center'); ctx.restore();
  // anneaux
  ctx.strokeStyle = C.black; ctx.lineWidth = 8;
  [[0, -h / 2 + 110, w * 0.46, 76], [w * 0.2, 10, 124, 124], [0, h / 2 - 90, w * 0.46, 70]].forEach((r, i) => {
    if (hl[i] > 0.2) { ctx.save(); ctx.globalAlpha = hl[i]; rrect(ctx, r[0] - r[2], r[1] - r[3], 2 * r[2], 2 * r[3], 30); ctx.stroke(); ctx.restore(); }
  });
  ctx.restore();
}

// ---------------------------------------------------------------- S1 : LU ou JETÉ (u 0..s2)
function sLU(ctx, u) {
  fill(ctx, C.yellow); dots(ctx, u); ribbon(ctx, u);
  kicker(ctx, 'VOTRE FLYER, IL FINIT OÙ ?', 270, C.black, E.outCubic(prog(u, -0.2, 0.7)));
  springLine(ctx, 'LU', X0 - 8, 650, font(380, 900, D), C.black, u, -0.25, { track: -14, drop: 260, stagger: 0.08 });
  const k = springU(u, 1.5, SPRING.snappy);
  if (k > 0) {
    ctx.save(); ctx.translate(745, 520); ctx.rotate(-0.09 + 0.03 * wobble(u - 2.2, 2.2, 5)); ctx.scale(k, k);
    ctx.lineWidth = 14; ctx.strokeStyle = C.red; rrect(ctx, -190, -85, 380, 170, 26); ctx.stroke();
    text(ctx, 'JETÉ', 0, 52, font(150, 900, D), C.red, 'center', -4); ctx.restore();
  }
  const f2 = font(104, 400, A), L2 = layout(ctx, 'Ou à la poubelle ?', f2, -2);
  L2.glyphs.forEach((g, j) => { const kk = springU(u, 2.3 + j * 0.03, SPRING.bouncy); if (kk <= 0.001) return; glyph(ctx, g.ch, X0 + g.cx, 800 + (1 - kk) * 120, f2, C.black, clamp(kk, 0, 1.3), clamp(kk, 0, 1.3)); });
  const kf = springU(u, 3.0, SPRING.bouncy), sh = 0.02 * Math.sin(u * 18) * (1 - prog(u, 4.4, 5.2));
  flyerCard(ctx, 540, 1130 + (1 - kf) * 700, 560, 380, -0.05 + sh, false);
  const x = prog(u, 4.0, 4.5);
  if (x > 0) { ctx.save(); ctx.translate(540, 1130); ctx.rotate(-0.05); ctx.strokeStyle = C.red; ctx.lineWidth = 18; ctx.lineCap = 'round'; const s = E.outBack(x, 2) * 130;
    ctx.beginPath(); ctx.moveTo(-s, -s * 0.8); ctx.lineTo(s, s * 0.8); ctx.moveTo(s, -s * 0.8); ctx.lineTo(-s, s * 0.8); ctx.stroke(); ctx.restore(); }
  honest(ctx, W - X0 + 10, 305, clamp(kf * 1.4));
}

// ---------------------------------------------------------------- S2-S3 : trois règles (u s2..s4)
function sRules(ctx, u) {
  fill(ctx, C.yellow); dots(ctx, u); ribbon(ctx, u);
  ctx.save(); M.zoomAbout(ctx, 1 + 0.04 * prog(u, TL.s2, TL.s4), 540, 950);
  const o1 = E.inCubic(prog(u, TL.s3 - 0.5, TL.s3));
  if (o1 < 1) {
    ctx.save(); ctx.globalAlpha = 1 - o1;
    springLine(ctx, 'Trois règles', X0 - 2, 330, font(122, 900, D), C.black, u, TL.s2 + 0.1, { track: -5, drop: 120, cfg: SPRING.snappy });
    const f2 = font(122, 400, A), L = layout(ctx, 'le font garder.', f2, -2);
    L.glyphs.forEach((g, j) => { const k = springU(u, TL.s2 + 0.9 + j * 0.03, SPRING.bouncy); if (k <= 0.001) return; glyph(ctx, g.ch, X0 + g.cx, 470 + (1 - k) * 120, f2, C.black, clamp(k, 0, 1.3), clamp(k, 0, 1.3)); });
    ctx.restore();
  }
  // les trois mots, un par règle
  const R = [['Un message.', TL.s3], ['Un chiffre.', TL.s3 + 1.9], ['Un contact.', TL.s3 + 3.8]];
  R.forEach(([s, t0], i) => {
    const t1 = i < 2 ? R[i + 1][1] : 1e9, vis = u >= t0 && u < t1; if (!vis) return;
    springLine(ctx, s, X0 - 2, 400, font(140, 900, D), C.black, u, t0, { track: -6, drop: 130, cfg: SPRING.snappy });
    kicker(ctx, 'RÈGLE ' + (i + 1) + ' SUR 3', 250, C.black, 1);
  });
  // le flyer : brouillon -> net
  const m = E.inOutCubic(prog(u, TL.s2 + 1.6, TL.s2 + 2.6));
  const kf = springU(u, TL.s2 + 0.3, SPRING.snappy);
  const cy = 940 + (1 - kf) * 900;
  if (m < 1) flyerCard(ctx, 540, cy, 580, 760, -0.03, false, 1 - m);
  const hl = R.map(([s, t0], i) => clamp(1 - Math.abs(u - (t0 + 0.7)) / 0.9) * (u >= t0 ? 1 : 0) + (u >= t0 + 0.7 ? 0 : 0));
  const hh = R.map(([s, t0], i) => (u >= t0 ? Math.max(0.0, 1 - prog(u, t0 + 1.4, t0 + 2.0)) : 0));
  ctx.save(); ctx.globalAlpha = m; cleanFlyer(ctx, u, 540, cy, 580, 760, -0.03, hh); ctx.restore();
  ctx.restore();
}

// ---------------------------------------------------------------- S4 : le prix, vraie capture du tableau du site (u s4..s5)
const TAB = [740, 0, 1360, 330], TABZ = [800, 36, 440, 107];       // en-tête du tableau (pixels de la capture) / zoom sur « Flyer Start »
function sPrice(ctx, u, IMG) {
  ctx.save(); M.zoomAbout(ctx, 1 + 0.05 * prog(u, TL.s4, TL.s5) + 0.012 * Math.sin(u * 3.2), 540, 900);
  fill(ctx, C.paper);
  kicker(ctx, 'TARIF AFFICHÉ SUR LE SITE', 280, C.gold2, clamp(springU(u, TL.s4 + 0.1, SPRING.gentle) * 1.4));
  springLine(ctx, 'Un flyer', X0 - 2, 420, font(120, 900, D), C.ink, u, TL.s4 + 0.2, { track: -4, drop: 110, cfg: SPRING.snappy });
  const k = springU(u, TL.s4 + 0.25, SPRING.bouncy);
  const w = W - 2 * X0 + 20, h = w * TAB[3] / TAB[2];
  const x = X0 - 10, y = 500 + (1 - k) * 800;
  ctx.save(); ctx.globalAlpha = clamp(k * 2);
  shadow(ctx, 70, 26, 0.22); box(ctx, x, y, w, h, 30, C.white); noShadow(ctx);
  const z = E.inOutCubic(prog(u, TL.s4 + 2.0, TL.s4 + 3.0));
  const src = TAB.map((v, i) => lerp(v, TABZ[i], z));
  if (IMG.tab) { ctx.save(); rrect(ctx, x, y, w, h, 30); ctx.clip(); crop(ctx, IMG.tab, src, x, y, w, h); ctx.restore(); }
  ctx.restore();
  const p = E.inOutCubic(prog(u, TL.s4 + 3.4, TL.s4 + 4.1));
  if (p > 0) {
    const sx = w / src[2], cx = x + (1010 - src[0]) * sx, cy = y + (96 - src[1]) * sx;
    ctx.save(); ctx.strokeStyle = C.red; ctx.lineWidth = 9; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.ellipse(cx, cy, 120 * sx, 38 * sx, -0.03, -2.4, -2.4 + p * M.TAU * 1.04); ctx.stroke(); ctx.restore();
  }
  const k2 = springU(u, TL.s4 + 4.9, SPRING.bouncy);
  springLine(ctx, 'dès 16 €', X0 - 4, 1010 + (1 - k2) * 0, font(210, 900, D), C.black, u, TL.s4 + 4.9, { stagger: 0.05, drop: 180, track: -10, cfg: SPRING.wobbly });
  const k3 = springU(u, TL.s5 - 0.2, SPRING.gentle);
  ctx.save(); ctx.globalAlpha = clamp(k3 * 1.4);
  text(ctx, 'Vous validez avant de payer.', X0, 1190 - (1 - k3) * 40, font(54, 800, D), C.ink);
  text(ctx, 'Au lieu de 21 € · −20 % jusqu’au 31 décembre', X0, 1260 - (1 - k3) * 30, font(34, 600, D), C.ink2);
  ctx.restore();
  ctx.restore();
}

// ---------------------------------------------------------------- S5 carte de fin (u 19.5..27)
const PILL = { x: X0, y: 1150, w: W - 2 * X0, h: 140 };
function sEnd(ctx, u) {
  fill(ctx, C.night); halo(ctx, 800, 560, 760, 0.16);
  const T = TL.end;
  const L = springLine(ctx, 'il4n', X0 - 6, 600, font(170, 900, D), C.white, u, T, { stagger: 0.06, drop: 140, track: -8 });
  const kd = springU(u, T + 0.5, SPRING.wobbly);
  if (kd > 0) { ctx.beginPath(); ctx.arc(X0 - 6 + L.width + 26, 588, 17 * kd, 0, M.TAU); ctx.fillStyle = C.gold; ctx.fill(); }
  const t1 = springU(u, T + 0.7, SPRING.gentle);
  ctx.save(); ctx.globalAlpha = clamp(t1 * 1.4);
  text(ctx, 'Un flyer qu’on garde.', X0, 790 - (1 - t1) * 40, font(80, 400, A), C.gold);
  text(ctx, 'Flyer dès 16 € · vous validez avant', X0, 880 - (1 - t1) * 30, font(42, 600, D), C.white);
  text(ctx, 'Graphiste à Sarrians · Vaucluse', X0, 945 - (1 - t1) * 30, font(38, 500, D), C.muted);
  ctx.restore();
  const br = 1 + 0.035 * bump(u, T + 2, 0.6) + 0.03 * bump(u, T + 4, 0.6) + 0.03 * bump(u, T + 5.6, 0.5);
  ctx.save(); ctx.translate(PILL.x + PILL.w / 2, PILL.y + PILL.h / 2); ctx.scale(br, br); ctx.translate(-(PILL.x + PILL.w / 2), -(PILL.y + PILL.h / 2));
  box(ctx, PILL.x, PILL.y, PILL.w, PILL.h, PILL.h / 2, C.gold);
  ctx.globalAlpha = clamp(springU(u, T + 0.2, SPRING.gentle) * 1.5);
  text(ctx, 'Écrivez-moi en privé', PILL.x + 60, PILL.y + PILL.h / 2 + 20, font(58, 800, D), C.ink);
  arrowNE(ctx, PILL.x + PILL.w - 100, PILL.y + PILL.h / 2 - 21, 40, C.ink, 7);
  ctx.restore();
}


// ---------------------------------------------------------------- sous-titres (mots Whisper)
// Zone de sécurité (interface TikTok / Reels / Shorts) : rien d'important dans les 8 % du haut, les 25 % du bas, les 16 % de droite.
// Le cadre des sous-titres reste donc au-dessus de 75 % de la hauteur (1440 px) : SUB_Y est la ligne de base, le cadre va de SUB_Y-62 à SUB_Y+26.
const SUB_Y = 1420;
function subtitles(ctx, t) {
  const g = SUBS.find((s) => t >= s.t0 && t < s.t1); if (!g) return;
  const k = clamp((t - g.t0) / 0.12), f = font(60, 800, D);
  ctx.font = f; let total = 0; const ws = g.words.map((w) => { const m = ctx.measureText(w.w + ' ').width; total += m; return m; });
  const y = SUB_Y;
  // le texte est placé comme si le groupe était complet (rien ne saute) ; le cadre, lui, grandit avec les mots dits
  let shown = 0; g.words.forEach((w, i) => { shown += ws[i] * E.outCubic(clamp((t - (w.a ?? g.t0) + 0.07) / 0.12)); });
  ctx.save(); ctx.globalAlpha = 0.62 * clamp(k * 2); box(ctx, W / 2 - total / 2 - 30, y - 62, Math.max(60, shown + 40), 88, 26, '#0a0910'); ctx.restore();
  let x = W / 2 - total / 2 + 4;
  g.words.forEach((w, i) => {
    const next = g.words[i + 1], a = w.a ?? g.t0;
    const kw = clamp((t - a) / 0.14);
    if (kw > 0) {
      const active = t < (next ? next.a : g.t1 - 0.15);                // le mot en train d'être dit
      const pop = (0.86 + 0.14 * E.outBack(kw, 1.3)) * (active ? 1.04 : 1);              // il claque, puis reste un peu plus grand tant qu'il est dit
      const cx = x + ws[i] / 2 - 15;
      ctx.save(); ctx.globalAlpha = clamp(kw * 2.5); ctx.translate(cx, y - 18 + (1 - kw) * 14); ctx.scale(pop, pop); ctx.translate(-cx, -(y - 18));
      text(ctx, w.w, x, y, f, w.key ? C.gold : (active ? C.white : 'rgba(255,253,248,0.82)'));
      ctx.restore();
    }
    x += ws[i];
  });
}



// ---------------------------------------------------------------- montage
M.film({
  fonts: [font(100, 900, D), font(100, 800, D), font(100, 700, D), font(100, 600, D), font(100, 500, D), font(100, 400, A)],
  images: { tab: 'assets/shots/live_flyer_table.png' },
  hits: HITS,
  draw(ctx, u, t, IMG) { drawScene(ctx, u, t, IMG); subtitles(ctx, t); },
});
function drawScene(ctx, u, t, IMG) {
  const kA = springU(u, TL.s2, SPRING.snappy), kB = springU(u, TL.s4, SPRING.snappy), eb = TL.end - 0.5;
  if (u < TL.s2) { sLU(ctx, u); return; }
  if (u < TL.s4) {
    if (kA < 0.995) { ctx.save(); ctx.translate(0, -kA * H); sLU(ctx, Math.min(u, TL.s2 - 0.05)); ctx.restore(); }
    ctx.save(); ctx.translate(0, (1 - Math.min(1, kA)) * H); sRules(ctx, u); ctx.restore(); return;
  }
  if (u < eb) {
    if (kB < 0.995) { ctx.save(); ctx.translate(-kB * W, 0); sRules(ctx, Math.min(u, TL.s4 - 0.05)); ctx.restore(); }
    ctx.save(); ctx.translate((1 - Math.min(1, kB)) * W, 0); sPrice(ctx, u, IMG); ctx.restore(); return;
  }
  const m = E.inOutCubic(prog(u, eb, TL.end));
  sEnd(ctx, u);
  if (m < 1) {
    const lg = (a, b) => a * (b / a) ** m;
    const x = lerp(0, PILL.x, m), y = lerp(0, PILL.y, m), w = lg(W, PILL.w), h = lg(H, PILL.h), r = lerp(0, PILL.h / 2, m);
    ctx.save(); rrect(ctx, x, y, w, h, r); ctx.clip();
    ctx.fillStyle = mix(C.paper, C.gold, m); ctx.fillRect(0, 0, W, H);
    if (m < 0.35) { ctx.globalAlpha = 1 - m / 0.35; sPrice(ctx, u, IMG); }
    ctx.restore();
  }
}
