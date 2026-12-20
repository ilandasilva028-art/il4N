// IL4N — Vidéo du 20/12, série « Une couleur change tout », ép. 1 : le bâtiment. Fonction pure du temps.
// Temps en beats (u), 128 bpm. Carte = vraie image du site (« Carte de visite · Bâtiment », marquée Exemple sur le site).
// Versions bleue / orange = la même carte recolorée ici (démonstration). Prix = vraie capture du site (Carte de visite recto-verso 25 €).
import * as M from './lib/motion.js';
import { SUBS } from './subs.js';

const { W, H, E, prog, lerp, clamp, springU, SPRING, wobble, font, layout, glyph, text, fill, cover, crop, rrect, shake, mix, bump } = M;

const C = { night: '#111018', night2: '#1b1825', paper: '#f4f0e8', white: '#fffdf8', ink: '#17131d', gold: '#d6a96a', gold2: '#9a663e', muted: '#a49eaa', ink2: '#6d6870', yellow: '#ffd60a', black: '#0d0d10', red: '#ff4b33', green: '#1f8a4c', navy: '#13203f', orange: '#f28c28', blue: '#2f6fe0' };
const D = 'Display', A = 'Accent';
const X0 = 76;

const TL = { s2: 4.8, s3: 8.2, s4: 11.4, s5: 15.7, s6: 18.45, end: 22.5 };   // débuts de scène (beats), recalés sur la voix
const HITS = [
  [0, 'titre', 'impact'],
  [0.4, 'carte', 'pop', { pitch: 'A5' }],
  [TL.s2 + 0.8, 'logo', 'blip', { pitch: 'D6' }],
  [TL.s3 + 0.2, 'bleu', 'thud'],
  [TL.s4 + 0.2, 'orange', 'thud'],
  [TL.s5 + 0.3, 'vraie carte', 'impact'],
  [TL.s5 + 1.2, 'palette', 'blip', { pitch: 'A6' }],
  [TL.s6 + 0.1, 'capture', 'thud'],
  [TL.s6 + 0.5, 'cercle', 'blip', { pitch: 'A5' }],
  [TL.s6 + 2.2, '25', 'impact'],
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


// ---------------------------------------------------------------- la carte (vraie image du site), recolorable
const CARD = { cx: 540, cy: 925, w: 620 };                           // 620×775 : de 537 à 1312 px (cartes finies avant 1350 px)
// tint : 0 = vraies couleurs ; sinon couleur de la recoloration (mode « color » : garde la lumière, change la teinte)
function card(ctx, u, IMG, tint, ta, opt = {}) {
  const im = IMG.carte; if (!im) return;
  const k = opt.k ?? 1, w = CARD.w, h = w * im.height / im.width;
  ctx.save(); ctx.translate(CARD.cx, CARD.cy + (opt.dy || 0)); ctx.rotate(opt.rot ?? 0.012 * Math.sin(u * 1.3)); ctx.scale(k, k);
  shadow(ctx, 80, 30, 0.5); box(ctx, -w / 2, -h / 2, w, h, 34, '#000'); noShadow(ctx);
  ctx.save(); rrect(ctx, -w / 2, -h / 2, w, h, 34); ctx.clip();
  ctx.drawImage(im, -w / 2, -h / 2, w, h);
  const paint = (col, a, x0 = -w / 2, x1 = w / 2) => { if (!col || a <= 0) return; ctx.save(); ctx.globalAlpha = a; ctx.globalCompositeOperation = 'color'; ctx.fillStyle = col; ctx.fillRect(x0, -h / 2, x1 - x0, h); ctx.restore(); };
  if (opt.split != null) {   // moitié bleue | moitié orange, la ligne se balade
    const sx = -w / 2 + w * opt.split;
    paint(C.blue, 1, -w / 2, sx); paint(C.orange, 1, sx, w / 2);
    ctx.fillStyle = C.white; ctx.fillRect(sx - 3, -h / 2, 6, h);
  } else paint(tint, ta);
  ctx.restore(); ctx.restore();
}
function swatches(ctx, u, t0, cols, x, y) {
  cols.forEach((col, i) => {
    const k = springU(u, t0 + i * 0.2, SPRING.bouncy); if (k <= 0.01) return;
    ctx.save(); ctx.translate(x, y + i * 120); ctx.scale(clamp(k, 0, 1.3), clamp(k, 0, 1.3));
    shadow(ctx, 20, 8, 0.4); ctx.beginPath(); ctx.arc(0, 0, 44, 0, M.TAU); ctx.fillStyle = col; ctx.fill(); noShadow(ctx);
    ctx.lineWidth = 5; ctx.strokeStyle = 'rgba(255,253,248,0.85)'; ctx.stroke(); ctx.restore();
  });
}
function title2(ctx, u, t0, a, b, colB, fa = 104, fb = 124) {
  springLine(ctx, a, X0 - 2, 300, font(fa, 900, D), C.white, u, t0, { track: -4, drop: 120, stagger: 0.025, cfg: SPRING.snappy });
  const f2 = font(fb, 400, A), L = layout(ctx, b, f2, -2);
  L.glyphs.forEach((g, j) => { const k = springU(u, t0 + 0.5 + j * 0.025, SPRING.bouncy); if (k <= 0.001) return; glyph(ctx, g.ch, X0 + g.cx, 430 + (1 - k) * 110, f2, colB, clamp(k, 0, 1.3), clamp(k, 0, 1.3)); });
}

// ---------------------------------------------------------------- S1 : accroche (u 0..s2) — bleu | orange sur la même carte
function sHook(ctx, u, IMG) {
  bgNight(ctx, u, 0.14);
  ctx.save(); M.zoomAbout(ctx, 1 + 0.05 * prog(u, 0, TL.s2), 540, 800);
  springLine(ctx, 'Bleu ou orange,', X0 - 4, 300, font(108, 900, D), C.white, u, -0.25, { track: -4, drop: 140, stagger: 0.025, cfg: SPRING.snappy });
  const f2 = font(112, 400, A), L2 = layout(ctx, 'pour votre carte ?', f2, -3);
  L2.glyphs.forEach((g, j) => { const k = springU(u, 0.7 + j * 0.025, SPRING.bouncy); if (k <= 0.001) return; glyph(ctx, g.ch, X0 + g.cx, 430 + (1 - k) * 130, f2, C.gold, clamp(k, 0, 1.3), clamp(k, 0, 1.3)); });
  const kf = springU(u, 0.3, SPRING.bouncy);
  card(ctx, u, IMG, 0, 0, { dy: (1 - kf) * 1300, split: 0.5 + 0.32 * Math.sin(u * 1.6) });
  ctx.restore();
  honest(ctx, W - X0 + 10, 470, clamp(kf * 1.4));
}

// ---------------------------------------------------------------- S2 : même carte, même logo (u s2..s3)
function sSame(ctx, u, IMG) {
  bgNight(ctx, u, 0.1);
  ctx.save(); M.zoomAbout(ctx, 1 + 0.05 * prog(u, TL.s2, TL.s3), 540, 800);
  title2(ctx, u, TL.s2, 'Même carte,', 'même logo.', C.gold);
  card(ctx, u, IMG, 0, 0);
  // repère sur le logo (maison, en haut à gauche du recto) : coordonnées image 1080×1350 -> écran
  const p = E.outCubic(prog(u, TL.s2 + 0.8, TL.s2 + 1.5)), s = CARD.w / 1080;
  if (p > 0) { const lx = CARD.cx + (234 - 540) * s, ly = CARD.cy + (351 - 675) * s;
    ctx.save(); ctx.strokeStyle = C.yellow; ctx.lineWidth = 8; ctx.lineCap = 'round'; ctx.beginPath(); ctx.arc(lx, ly, 70, -1.6, -1.6 + p * M.TAU); ctx.stroke(); ctx.restore(); }
  ctx.restore();
  honest(ctx, W - X0 + 10, 470, 1);
}

// ---------------------------------------------------------------- S3 / S4 : en bleu, banque · en orange, chantier
function sTint(ctx, u, IMG, t0, t1, col, kick, word) {
  bgNight(ctx, u, 0.05); const g = ctx.createRadialGradient(540, 900, 0, 540, 900, 1100); g.addColorStop(0, col + '55'); g.addColorStop(1, col + '00'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.save(); M.zoomAbout(ctx, 1 + 0.06 * prog(u, t0, t1), 540, 800);
  kicker(ctx, kick, 200, col, 1);
  springLine(ctx, 'on pense', X0 - 2, 320, font(96, 900, D), C.white, u, t0 + 0.1, { track: -4, drop: 110, cfg: SPRING.snappy });
  const f2 = font(150, 400, A), L = layout(ctx, word, f2, -3);
  L.glyphs.forEach((gl, j) => { const k = springU(u, t0 + 0.9 + j * 0.03, SPRING.bouncy); if (k <= 0.001) return; glyph(ctx, gl.ch, X0 + gl.cx, 455 + (1 - k) * 130, f2, col, clamp(k, 0, 1.3), clamp(k, 0, 1.3)); });
  card(ctx, u, IMG, col, E.outCubic(prog(u, t0 - 0.1, t0 + 0.5)), { k: 1 + 0.02 * bump(u, t0 + 0.3, 0.5) });
  ctx.restore();
  honest(ctx, W - X0 + 10, 470, 1);
}
const sBlue = (ctx, u, IMG) => sTint(ctx, u, IMG, TL.s3, TL.s4, C.blue, 'EN BLEU', 'banque.');
const sOrange = (ctx, u, IMG) => sTint(ctx, u, IMG, TL.s4, TL.s5, C.orange, 'EN ORANGE', 'chantier.');

// ---------------------------------------------------------------- S5 : les vraies couleurs (u s5..s6)
function sAll(ctx, u, IMG) {
  bgNight(ctx, u, 0.2);
  ctx.save(); M.zoomAbout(ctx, 1 + 0.05 * prog(u, TL.s5, TL.s6), 540, 800);
  title2(ctx, u, TL.s5, 'Une couleur', 'change tout.', C.orange);
  const k = springU(u, TL.s5, SPRING.bouncy);
  card(ctx, u, IMG, C.blue, 1 - E.outCubic(prog(u, TL.s5, TL.s5 + 0.6)), { k: 0.94 + 0.06 * clamp(k, 0, 1.2) });
  swatches(ctx, u, TL.s5 + 1.0, [C.navy, C.orange, C.white], 140, 720);
  ctx.restore();
  honest(ctx, W - X0 + 10, 470, 1);
}

// ---------------------------------------------------------------- S6 : tarif, vraie capture du site (u s6..end)
const ROW = [0, 160, 908, 160], ROWZ = [520, 170, 388, 110];           // ligne « Carte de visite · recto-verso · 25 € » / zoom sur le prix
function sPrice(ctx, u, IMG) {
  ctx.save(); M.zoomAbout(ctx, 1 + 0.05 * prog(u, TL.s6, TL.end) + 0.012 * Math.sin(u * 3.2), 540, 900);
  fill(ctx, C.paper);
  kicker(ctx, 'TARIF AFFICHÉ SUR LE SITE', 260, C.gold2, clamp(springU(u, TL.s6 + 0.1, SPRING.gentle) * 1.4));
  const k = springU(u, TL.s6 + 0.1, SPRING.bouncy);
  const w = W - 2 * X0 + 20, x = X0 - 10, y = 320 + (1 - k) * 800;
  const z = E.inOutCubic(prog(u, TL.s6 + 1.6, TL.s6 + 2.6));
  const src = ROW.map((v, i) => lerp(v, ROWZ[i], z));
  ctx.save(); ctx.globalAlpha = clamp(k * 2); capture(ctx, IMG.tab, src, x, y, w); ctx.restore();
  const p = E.inOutCubic(prog(u, TL.s6 + 0.4, TL.s6 + 1.1)) * (1 - prog(u, TL.s6 + 1.4, TL.s6 + 1.7));
  if (p > 0) {
    const sx = w / src[2], cx = x + (822 - src[0]) * sx, cy = y + (222 - src[1]) * sx;
    ctx.save(); ctx.strokeStyle = C.red; ctx.lineWidth = 8; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.ellipse(cx, cy, 70 * sx, 36 * sx, -0.03, -2.4, -2.4 + p * M.TAU * 1.04); ctx.stroke(); ctx.restore();
  }
  springLine(ctx, 'Carte de visite', X0 - 4, 720, font(104, 900, D), C.ink, u, TL.s6 + 0.5, { stagger: 0.03, drop: 160, track: -5, cfg: SPRING.snappy });
  springLine(ctx, '25 €', X0 - 4, 960, font(250, 900, D), C.orange, u, TL.s6 + 2.2, { stagger: 0.06, drop: 180, track: -10, cfg: SPRING.wobbly });
  const k2 = springU(u, TL.s6 + 2.8, SPRING.gentle);
  ctx.save(); ctx.globalAlpha = clamp(k2 * 1.4);
  text(ctx, 'Recto-verso.', X0, 1070 - (1 - k2) * 30, font(54, 800, D), C.ink);
  text(ctx, 'Vous validez avant de payer.', X0, 1140 - (1 - k2) * 30, font(42, 600, D), C.ink2);
  ctx.restore();
  ctx.restore();
}

// ---------------------------------------------------------------- S7 carte de fin
const PILL = { x: X0, y: 1100, w: W - 2 * X0, h: 140 };
function sEnd(ctx, u) {
  fill(ctx, C.night); halo(ctx, 800, 560, 760, 0.16);
  const T = TL.end;
  const L = springLine(ctx, 'il4n', X0 - 6, 560, font(170, 900, D), C.white, u, T, { stagger: 0.06, drop: 140, track: -8 });
  const kd = springU(u, T + 0.5, SPRING.wobbly);
  if (kd > 0) { ctx.beginPath(); ctx.arc(X0 - 6 + L.width + 26, 548, 17 * kd, 0, M.TAU); ctx.fillStyle = C.gold; ctx.fill(); }
  const t1 = springU(u, T + 0.7, SPRING.gentle);
  ctx.save(); ctx.globalAlpha = clamp(t1 * 1.4);
  text(ctx, 'Une couleur change tout.', X0, 750 - (1 - t1) * 40, font(80, 400, A), C.gold);
  text(ctx, 'Carte de visite recto-verso · 25 €', X0, 840 - (1 - t1) * 30, font(42, 600, D), C.white);
  text(ctx, 'Épisode 1 · Graphiste à Sarrians', X0, 905 - (1 - t1) * 30, font(36, 500, D), C.muted);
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
  images: { tab: 'assets/shots/live_visuels_ul.png', carte: 'assets/carte_btp.jpg' },
  hits: HITS,
  draw(ctx, u, t, IMG) { drawScene(ctx, u, t, IMG); subtitles(ctx, t); },
});
function slide(ctx, k, a, b, dir) {   // dir 'v' : vers le haut, 'h' : vers la gauche
  if (k < 0.995) { ctx.save(); dir === 'v' ? ctx.translate(0, -k * H) : ctx.translate(-k * W, 0); a(); ctx.restore(); }
  ctx.save(); dir === 'v' ? ctx.translate(0, (1 - Math.min(1, k)) * H) : ctx.translate((1 - Math.min(1, k)) * W, 0); b(); ctx.restore();
}
const SC = [[0, sHook], ['s2', sSame, 'v'], ['s3', sBlue, 'h'], ['s4', sOrange, 'h'], ['s5', sAll, 'v'], ['s6', sPrice, 'v']];
function drawScene(ctx, u, t, IMG) {
  const eb = TL.end - 0.5;
  if (u < eb) {
    let i = SC.length - 1; while (i > 0 && u < TL[SC[i][0]]) i--;
    if (i === 0) { sHook(ctx, u, IMG); return; }
    const t0 = TL[SC[i][0]], prev = SC[i - 1][1], cur = SC[i][1];
    slide(ctx, springU(u, t0, SPRING.snappy), () => prev(ctx, t0 - 0.05, IMG), () => cur(ctx, u, IMG), SC[i][2]); return;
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
