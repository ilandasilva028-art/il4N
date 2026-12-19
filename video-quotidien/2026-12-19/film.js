// IL4N — Vidéo du 19/12 « Votre Instagram donne envie ? ». Fonction pure du temps.
// Temps en beats (u), 128 bpm. Fil Instagram = exemple, commerce imaginaire (« atelier.lila »), dessiné ici (aucune photo réelle).
// Prix = vraie capture du site (Visuel réseaux sociaux 15 € · 5 visuels pour 59 €).
import * as M from './lib/motion.js';
import { SUBS } from './subs.js';

const { W, H, E, prog, lerp, clamp, springU, SPRING, wobble, font, layout, glyph, text, fill, cover, crop, rrect, shake, mix, bump } = M;

const C = { night: '#111018', night2: '#1b1825', paper: '#f4f0e8', white: '#fffdf8', ink: '#17131d', gold: '#d6a96a', gold2: '#9a663e', muted: '#a49eaa', ink2: '#6d6870', yellow: '#ffd60a', black: '#0d0d10', red: '#ff4b33', green: '#1f8a4c', cream: '#efe6d2', terra: '#c8693f', sage: '#8aa37b', brown: '#2b2622', sand: '#e3cdb0' };
const D = 'Display', A = 'Accent';
const X0 = 76;

const TL = { s2: 4.0, s3: 9.2, s4: 12.6, s5: 17.6, end: 20.6 };   // débuts de scène (beats), recalés sur la voix
const HITS = [
  [0, 'titre', 'impact'],
  [0.4, 'téléphone', 'pop', { pitch: 'A5' }],
  [TL.s2 + 0.9, 'flou 1', 'blip', { pitch: 'D5' }],
  [TL.s2 + 1.4, 'flou 2', 'blip', { pitch: 'D5' }],
  [TL.s2 + 1.9, 'flou 3', 'blip', { pitch: 'D5' }],
  [TL.s2 + 3.2, 'scroll', 'whoosh', { len: 0.3, from: 500, to: 1600 }],
  [TL.s3 + 0.4, 'vague', 'pop', { pitch: 'D6' }],
  [TL.s3 + 1.7, 'palette', 'blip', { pitch: 'A6' }],
  [TL.s4 + 0.1, 'capture', 'thud'],
  [TL.s4 + 0.5, 'cercle', 'blip', { pitch: 'A5' }],
  [TL.s4 + 2.4, '59', 'impact'],
  [TL.s5 + 0.3, 'coche', 'pop', { pitch: 'F6' }],
  [TL.end, 'carte de fin', 'impact'],
  [TL.end + 0.6, 'logo', 'bell', { pitch: 'D6' }],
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
function capture(ctx, im, src, x, y, w) {
  const h = w * src[3] / src[2];
  shadow(ctx, 60, 24, 0.3); box(ctx, x, y, w, h, 26, C.white); noShadow(ctx);
  if (im) { ctx.save(); rrect(ctx, x, y, w, h, 26); ctx.clip(); crop(ctx, im, src, x, y, w, h); ctx.restore(); }
  return h;
}
function bgNight(ctx, u, warm = 0.18) {
  fill(ctx, C.night);
  const g = ctx.createRadialGradient(780 + 60 * Math.sin(u * 0.4), 500, 0, 780, 500, 1150); g.addColorStop(0, `rgba(200,105,63,${warm})`); g.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
}

// ---------------------------------------------------------------- le fil Instagram dessiné (exemple, commerce imaginaire)
const PH = { x: 200, y: 560, w: 680, h: 770 };                      // téléphone (cartes finies avant 1350 px)
const AV = [   // fil « avant » : couleurs et styles au hasard, 3 photos floues
  { bg: '#3fa9f5', t: 'PROMO !!', f: 'Display', c: '#ffef00', rot: -0.2 }, { bg: '#777', blur: 1, k: 'vase' }, { bg: '#ff2d95', t: 'NEW', f: 'Display', c: '#fff', rot: 0.15 },
  { bg: '#1b1b1b', t: 'Bienvenue', f: 'Accent', c: '#00e676', rot: 0 }, { bg: '#f7e017', t: 'SOLDES', f: 'Display', c: '#e53935', rot: 0.1 }, { bg: '#9b8f7a', blur: 1, k: 'sac' },
  { bg: '#8e44ad', t: 'Atelier', f: 'Accent', c: '#ff9800', rot: -0.08 }, { bg: '#5d4037', blur: 1, k: 'bougie' }, { bg: '#ffffff', t: 'Venez !', f: 'Display', c: '#2196f3', rot: 0.25 },
];
const AP = [   // fil « après » : 4 couleurs, une seule écriture
  { bg: C.cream, k: 'vase', o: C.terra }, { bg: C.terra, t: 'Fait main', c: C.cream }, { bg: C.sage, k: 'bougie', o: C.cream },
  { bg: C.brown, t: 'Nouveautés', c: C.sand }, { bg: C.sand, k: 'sac', o: C.brown }, { bg: C.cream, t: 'L’atelier', c: C.terra },
  { bg: C.terra, k: 'bougie', o: C.cream }, { bg: C.cream, t: 'Sur mesure', c: C.brown }, { bg: C.sage, k: 'vase', o: C.brown },
];
function obj(ctx, k, cx, cy, s, col) {   // petites silhouettes d'objets (vase, bougie, sac)
  ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s); ctx.fillStyle = col;
  if (k === 'vase') { ctx.beginPath(); ctx.moveTo(-14, -46); ctx.lineTo(14, -46); ctx.bezierCurveTo(10, -20, 44, -10, 40, 18); ctx.bezierCurveTo(36, 44, -36, 44, -40, 18); ctx.bezierCurveTo(-44, -10, -10, -20, -14, -46); ctx.fill(); }
  else if (k === 'bougie') { rrect(ctx, -24, -20, 48, 66, 8); ctx.fill(); ctx.beginPath(); ctx.ellipse(0, -38, 7, 13, 0, 0, M.TAU); ctx.fill(); }
  else { rrect(ctx, -38, -16, 76, 62, 8); ctx.fill(); ctx.lineWidth = 7; ctx.strokeStyle = col; ctx.beginPath(); ctx.arc(0, -16, 20, Math.PI, 0); ctx.stroke(); }
  ctx.restore();
}
function tile(ctx, d, x, y, s, u, i, after) {
  ctx.save(); rrect(ctx, x, y, s, s, after ? 6 : 2); ctx.clip();
  ctx.fillStyle = d.bg; ctx.fillRect(x, y, s, s);
  if (d.blur) {   // « photo floue » : formes douces, contraste bas
    ctx.filter = 'blur(9px)';
    ctx.fillStyle = 'rgba(255,255,255,0.35)'; ctx.beginPath(); ctx.arc(x + s * 0.3, y + s * 0.3, s * 0.22, 0, M.TAU); ctx.fill();
    obj(ctx, d.k, x + s * 0.55 + 6 * Math.sin(u * 3 + i), y + s * 0.58, s / 150, 'rgba(30,25,20,0.7)');
    ctx.filter = 'none';
  } else if (d.k) {
    obj(ctx, d.k, x + s / 2, y + s * 0.52 + 3 * Math.sin(u * 1.4 + i), s / 160, d.o);
  } else {
    ctx.translate(x + s / 2, y + s / 2); ctx.rotate(d.rot || 0);
    const f = after ? font(s * 0.15, 400, A) : (d.f === 'Accent' ? font(s * 0.2, 400, A) : font(s * 0.2, 900, D));
    text(ctx, d.t, 0, s * 0.06, f, d.c, 'center');
  }
  ctx.restore();
}
// fil : 3×3, mélange avant->après tuile par tuile (retournement), défilement vertical scroll (px)
function feed(ctx, u, wave, scroll = 0, flagBlur = 0) {
  const { x, y, w, h } = PH;
  shadow(ctx, 80, 30, 0.5); box(ctx, x - 16, y - 16, w + 32, h + 32, 58, '#050507'); noShadow(ctx);
  ctx.save(); rrect(ctx, x, y, w, h, 44); ctx.clip(); ctx.fillStyle = C.white; ctx.fillRect(x, y, w, h);
  ctx.translate(0, -scroll);
  // profil
  ctx.beginPath(); ctx.arc(x + 70, y + 92, 42, 0, M.TAU); ctx.fillStyle = wave > 0.5 ? C.terra : '#bbb'; ctx.fill();
  text(ctx, 'atelier.lila', x + 130, y + 84, font(34, 800, D), C.ink);
  text(ctx, 'Boutique déco · fait main', x + 130, y + 124, font(24, 500, D), C.ink2);
  const g = 6, s = (w - 2 * g) / 3, gy = y + 170;
  for (let r = 0; r < 6; r++) for (let c = 0; c < 3; c++) {
    const i = (r * 3 + c) % 9, tx = x + c * (s + g), ty = gy + r * (s + g);
    const p = clamp((wave * 1.6) - (r + c) * 0.12);                  // vague en diagonale
    const flip = Math.cos(p * Math.PI), sx = Math.abs(flip);
    ctx.save(); ctx.translate(tx + s / 2, ty + s / 2); ctx.scale(Math.max(0.02, sx), 1); ctx.translate(-(tx + s / 2), -(ty + s / 2));
    tile(ctx, p < 0.5 ? AV[i] : AP[i], tx, ty, s, u, i, p >= 0.5);
    ctx.restore();
    if (flagBlur > 0 && AV[i].blur && p < 0.5 && r < 3) {   // on entoure les photos floues
      const q = clamp(flagBlur * 3 - [1, 5, 7].indexOf(i) * 0.6);
      if (q > 0) { ctx.save(); ctx.strokeStyle = C.red; ctx.lineWidth = 8; ctx.globalAlpha = q; const z = 1 + 0.08 * (1 - E.outBack(q, 2));
        ctx.translate(tx + s / 2, ty + s / 2); ctx.scale(z, z); rrect(ctx, -s / 2 + 6, -s / 2 + 6, s - 12, s - 12, 10); ctx.stroke(); ctx.restore(); }
    }
  }
  ctx.restore();
}

// ---------------------------------------------------------------- S1 : accroche, le résultat d'abord (u 0..s2)
function sHook(ctx, u) {
  bgNight(ctx, u);
  ctx.save(); M.zoomAbout(ctx, 1 + 0.05 * prog(u, 0, TL.s2), 540, 800);
  springLine(ctx, 'Votre Instagram', X0 - 4, 300, font(112, 900, D), C.white, u, -0.25, { track: -4, drop: 140, stagger: 0.025, cfg: SPRING.snappy });
  const f2 = font(140, 400, A), L2 = layout(ctx, 'donne envie ?', f2, -3);
  L2.glyphs.forEach((g, j) => { const k = springU(u, 0.7 + j * 0.03, SPRING.bouncy); if (k <= 0.001) return; glyph(ctx, g.ch, X0 + g.cx, 445 + (1 - k) * 130, f2, C.gold, clamp(k, 0, 1.3), clamp(k, 0, 1.3)); });
  const kf = springU(u, 0.35, SPRING.bouncy);
  ctx.save(); ctx.translate(0, (1 - kf) * 1300); feed(ctx, u, 1, 18 * prog(u, 0.35, TL.s2)); ctx.restore();
  if (kf > 0.3) tag(ctx, 'APRÈS', PH.x - 40, PH.y + 120 + (1 - kf) * 1300, C.green, C.white);
  ctx.restore();
  honest(ctx, W - X0 + 10, 478, clamp(kf * 1.4));
}

// ---------------------------------------------------------------- S2 : avant, 3 photos floues, on passe (u s2..s3)
function sAvant(ctx, u) {
  bgNight(ctx, u, 0.06);
  ctx.save(); M.zoomAbout(ctx, 1 + 0.04 * prog(u, TL.s2, TL.s3), 540, 800);
  kicker(ctx, 'AVANT', 210, C.red, 1);
  springLine(ctx, '3 photos floues,', X0 - 2, 330, font(96, 900, D), C.white, u, TL.s2 + 0.1, { track: -4, drop: 110, cfg: SPRING.snappy });
  const f2 = font(110, 400, A), L = layout(ctx, 'et on passe.', f2, -2);
  L.glyphs.forEach((g, j) => { const k = springU(u, TL.s2 + 2.6 + j * 0.025, SPRING.bouncy); if (k <= 0.001) return; glyph(ctx, g.ch, X0 + g.cx, 450 + (1 - k) * 110, f2, C.red, clamp(k, 0, 1.3), clamp(k, 0, 1.3)); });
  const sc = E.inOutCubic(prog(u, TL.s2 + 3.0, TL.s2 + 3.8)) * 560 + 24 * prog(u, TL.s2, TL.s3);   // le pouce fait défiler
  feed(ctx, u, 0, sc, prog(u, TL.s2 + 0.6, TL.s2 + 2.2));
  const th = prog(u, TL.s2 + 2.8, TL.s2 + 4.0);                      // pouce qui balaie
  if (th > 0 && th < 1) { const yy = lerp(1180, 760, E.inOutCubic(th)); ctx.save(); ctx.globalAlpha = Math.sin(th * Math.PI); ctx.beginPath(); ctx.arc(700, yy, 46, 0, M.TAU); ctx.fillStyle = 'rgba(255,253,248,0.85)'; ctx.fill(); ctx.restore(); }
  ctx.restore();
  honest(ctx, W - X0 + 10, 478, 1);
}

// ---------------------------------------------------------------- S3 : mêmes couleurs, tout change (u s3..s4)
function sApres(ctx, u) {
  bgNight(ctx, u, 0.2 + 0.1 * prog(u, TL.s3, TL.s3 + 2));
  ctx.save(); M.zoomAbout(ctx, 1 + 0.05 * prog(u, TL.s3, TL.s4), 540, 800);
  kicker(ctx, 'APRÈS', 210, C.gold, 1);
  springLine(ctx, 'Les mêmes couleurs,', X0 - 2, 330, font(88, 900, D), C.white, u, TL.s3 + 0.1, { track: -4, drop: 110, cfg: SPRING.snappy });
  const f2 = font(110, 400, A), L = layout(ctx, 'tout change.', f2, -2);
  L.glyphs.forEach((g, j) => { const k = springU(u, TL.s3 + 1.4 + j * 0.025, SPRING.bouncy); if (k <= 0.001) return; glyph(ctx, g.ch, X0 + g.cx, 450 + (1 - k) * 110, f2, C.gold, clamp(k, 0, 1.3), clamp(k, 0, 1.3)); });
  const wv = E.inOutCubic(prog(u, TL.s3 + 0.3, TL.s3 + 1.8));
  feed(ctx, u, wv, 20 * prog(u, TL.s3, TL.s4));
  // les 4 couleurs du fil
  [C.cream, C.terra, C.sage, C.brown].forEach((col, i) => {
    const k = springU(u, TL.s3 + 1.6 + i * 0.2, SPRING.bouncy); if (k <= 0.01) return;
    const cx = 160, cy = 700 + i * 130; ctx.save(); ctx.translate(cx, cy); ctx.scale(clamp(k, 0, 1.3), clamp(k, 0, 1.3));
    shadow(ctx, 20, 8, 0.4); ctx.beginPath(); ctx.arc(0, 0, 48, 0, M.TAU); ctx.fillStyle = col; ctx.fill(); noShadow(ctx);
    ctx.lineWidth = 5; ctx.strokeStyle = 'rgba(255,253,248,0.8)'; ctx.stroke(); ctx.restore();
  });
  ctx.restore();
  honest(ctx, W - X0 + 10, 478, 1);
}

// ---------------------------------------------------------------- S4 : tarif, vraie capture du site (u s4..end)
const ROW = [0, 0, 908, 160], ROWZ = [20, 20, 480, 120];             // ligne « Visuel réseaux sociaux » / zoom sur « 5 visuels pour 59 € »
function sPrice(ctx, u, IMG) {
  ctx.save(); M.zoomAbout(ctx, 1 + 0.05 * prog(u, TL.s4, TL.end) + 0.012 * Math.sin(u * 3.2), 540, 900);
  fill(ctx, C.paper);
  kicker(ctx, 'TARIF AFFICHÉ SUR LE SITE', 260, C.gold2, clamp(springU(u, TL.s4 + 0.1, SPRING.gentle) * 1.4));
  const k = springU(u, TL.s4 + 0.1, SPRING.bouncy);
  const w = W - 2 * X0 + 20, x = X0 - 10, y = 320 + (1 - k) * 800;
  const z = E.inOutCubic(prog(u, TL.s4 + 1.8, TL.s4 + 2.8));
  const src = ROW.map((v, i) => lerp(v, ROWZ[i], z));
  ctx.save(); ctx.globalAlpha = clamp(k * 2); const h = capture(ctx, IMG.vis, src, x, y, w); ctx.restore();
  const p = E.inOutCubic(prog(u, TL.s4 + 0.4, TL.s4 + 1.1)) * (1 - prog(u, TL.s4 + 1.6, TL.s4 + 1.9));
  if (p > 0) {
    const sx = w / src[2], cx = x + (250 - src[0]) * sx, cy = y + (108 - src[1]) * sx;
    ctx.save(); ctx.strokeStyle = C.red; ctx.lineWidth = 8; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.ellipse(cx, cy, 235 * sx, 34 * sx, -0.02, -2.4, -2.4 + p * M.TAU * 1.04); ctx.stroke(); ctx.restore();
  }
  springLine(ctx, '5 visuels', X0 - 4, 760, font(150, 900, D), C.ink, u, TL.s4 + 0.6, { stagger: 0.04, drop: 160, track: -6, cfg: SPRING.snappy });
  springLine(ctx, '59 €', X0 - 4, 960, font(230, 900, D), C.terra, u, TL.s4 + 2.4, { stagger: 0.06, drop: 180, track: -10, cfg: SPRING.wobbly });
  const k2 = springU(u, TL.s4 + 3.0, SPRING.gentle);
  ctx.save(); ctx.globalAlpha = clamp(k2 * 1.4); text(ctx, 'Post ou story · 15 € le visuel', X0, 1050 - (1 - k2) * 30, font(42, 600, D), C.ink2); ctx.restore();
  const k3 = springU(u, TL.s5, SPRING.gentle);
  if (k3 > 0.01) {
    ctx.save(); ctx.globalAlpha = clamp(k3 * 1.4);
    check(ctx, X0 + 40, 1185, 40, prog(u, TL.s5 + 0.2, TL.s5 + 0.9), C.green, C.white);
    text(ctx, 'Vous validez', X0 + 100, 1170 - (1 - k3) * 40, font(64, 900, D), C.ink);
    text(ctx, 'avant de payer.', X0 + 100, 1240 - (1 - k3) * 30, font(64, 400, A), C.gold2);
    ctx.restore();
  }
  ctx.restore();
}

// ---------------------------------------------------------------- S5 carte de fin
const PILL = { x: X0, y: 1100, w: W - 2 * X0, h: 140 };
function sEnd(ctx, u) {
  fill(ctx, C.night); halo(ctx, 800, 560, 760, 0.16);
  const T = TL.end;
  const L = springLine(ctx, 'il4n', X0 - 6, 560, font(170, 900, D), C.white, u, T, { stagger: 0.06, drop: 140, track: -8 });
  const kd = springU(u, T + 0.5, SPRING.wobbly);
  if (kd > 0) { ctx.beginPath(); ctx.arc(X0 - 6 + L.width + 26, 548, 17 * kd, 0, M.TAU); ctx.fillStyle = C.gold; ctx.fill(); }
  const t1 = springU(u, T + 0.7, SPRING.gentle);
  ctx.save(); ctx.globalAlpha = clamp(t1 * 1.4);
  text(ctx, 'Un fil qui donne envie.', X0, 750 - (1 - t1) * 40, font(80, 400, A), C.gold);
  text(ctx, '15 € le visuel · 5 pour 59 €', X0, 840 - (1 - t1) * 30, font(42, 600, D), C.white);
  text(ctx, 'Graphiste à Sarrians · Vaucluse', X0, 905 - (1 - t1) * 30, font(36, 500, D), C.muted);
  ctx.restore();
  const br = 1 + 0.035 * bump(u, T + 2, 0.6) + 0.03 * bump(u, T + 4, 0.6);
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
  images: { vis: 'assets/shots/live_visuels_ul.png' },
  hits: HITS,
  draw(ctx, u, t, IMG) { drawScene(ctx, u, t, IMG); subtitles(ctx, t); },
});
function slide(ctx, k, a, b, dir) {   // dir 'v' : vers le haut, 'h' : vers la gauche
  if (k < 0.995) { ctx.save(); dir === 'v' ? ctx.translate(0, -k * H) : ctx.translate(-k * W, 0); a(); ctx.restore(); }
  ctx.save(); dir === 'v' ? ctx.translate(0, (1 - Math.min(1, k)) * H) : ctx.translate((1 - Math.min(1, k)) * W, 0); b(); ctx.restore();
}
function drawScene(ctx, u, t, IMG) {
  const eb = TL.end - 0.5;
  if (u < TL.s2) { sHook(ctx, u); return; }
  if (u < TL.s3) { slide(ctx, springU(u, TL.s2, SPRING.snappy), () => sHook(ctx, TL.s2 - 0.05), () => sAvant(ctx, u), 'v'); return; }
  if (u < TL.s4) { slide(ctx, springU(u, TL.s3, SPRING.snappy), () => sAvant(ctx, TL.s3 - 0.05), () => sApres(ctx, u), 'h'); return; }
  if (u < eb) { slide(ctx, springU(u, TL.s4, SPRING.snappy), () => sApres(ctx, TL.s4 - 0.05), () => sPrice(ctx, u, IMG), 'v'); return; }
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
