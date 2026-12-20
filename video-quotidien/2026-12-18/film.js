// IL4N — Vidéo du 18/12 « Votre flyer de fêtes, pas encore fait ? ». Fonction pure du temps.
// Temps en beats (u), 128 bpm. Prix/délais = vraie capture du tableau flyers du site (−20 % jusqu'au 31/12).
import * as M from './lib/motion.js';
import { SUBS } from './subs.js';

const { W, H, E, prog, lerp, clamp, springU, SPRING, wobble, font, layout, glyph, text, fill, cover, crop, rrect, shake, mix, bump } = M;

const C = { night: '#111018', night2: '#1b1825', paper: '#f4f0e8', white: '#fffdf8', ink: '#17131d', gold: '#d6a96a', gold2: '#9a663e', muted: '#a49eaa', ink2: '#6d6870', yellow: '#ffd60a', black: '#0d0d10', red: '#ff4b33', green: '#1f8a4c', olive: '#3f5a2b', olive2: '#2c4220', cream: '#efe6d2', red2: '#a3221b', red3: '#6e1611', bubble: '#2b2a33' };
const D = 'Display', A = 'Accent';
const X0 = 76;

const TLX = { s2: 5.3, s3: 8.8, s3b: 12.7, s4: 18.6, end: 25.5 };   // débuts de scène (beats), recalés sur la voix
const HITS = [
  [0, 'titre', 'impact'],
  [1.6, 'fêtes', 'pop', { pitch: 'A5' }],
  [2.6, 'cadre', 'blip', { pitch: 'D6' }],
  [TLX.s2, '14', 'impact'],
  [TLX.s2 + 1.5, 'jours', 'pop', { pitch: 'F6' }],
  [TLX.s3, 'bulle 1', 'pop', { pitch: 'D6' }],
  [TLX.s3 + 0.7, 'bulle 2', 'pop', { pitch: 'F6' }],
  [TLX.s3 + 1.4, 'bulle 3', 'pop', { pitch: 'A6' }],
  [TLX.s3b + 1.3, 'cercle 48 h', 'blip', { pitch: 'A5' }],
  [TLX.s4 + 0.1, 'tableau', 'thud'],
  [TLX.s4 + 1.4, '-20', 'impact'],
  [TLX.end, 'carte de fin', 'impact'],
  [TLX.end + 0.6, 'logo', 'bell', { pitch: 'D6' }],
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




const TL = TLX;
function bgRed(ctx, u) {
  fill(ctx, C.red3);
  const g = ctx.createRadialGradient(760, 520, 0, 760, 520, 1150); g.addColorStop(0, 'rgba(214,80,60,0.55)'); g.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.fillStyle = 'rgba(255,253,248,0.55)';                            // neige qui tombe en continu
  for (let i = 0; i < 46; i++) { const x = (i * 211.7) % W, sp = 40 + (i * 37) % 60, y = ((i * 431.3) % H + u * sp) % H, r = 3 + (i % 4);
    ctx.beginPath(); ctx.arc(x + 14 * Math.sin(u * 0.8 + i), y, r, 0, M.TAU); ctx.fill(); }
}
const FT = [0, 0, 2100, 944];
function capture(ctx, im, src, x, y, w) {
  const h = w * src[3] / src[2];
  shadow(ctx, 60, 24, 0.3); box(ctx, x, y, w, h, 26, C.white); noShadow(ctx);
  if (im) { ctx.save(); rrect(ctx, x, y, w, h, 26); ctx.clip(); crop(ctx, im, src, x, y, w, h); ctx.restore(); }
  return h;
}

// ---------------------------------------------------------------- S1 : accroche (u 0..s2)
function sHook(ctx, u) {
  bgRed(ctx, u);
  ctx.save(); M.zoomAbout(ctx, 1 + 0.05 * prog(u, 0, TL.s2), 540, 800);
  kicker(ctx, 'OFFRE FLYERS · −20 %', 240, C.gold, E.outCubic(prog(u, -0.2, 0.6)));
  springLine(ctx, 'Votre flyer', X0 - 4, 390, font(128, 900, D), C.white, u, -2.5, { track: -4, drop: 140, stagger: 0.03, cfg: SPRING.snappy });
  const f2 = font(140, 400, A), L2 = layout(ctx, 'de fêtes,', f2, -3);
  L2.glyphs.forEach((g, j) => { const k = springU(u, 1.0 + j * 0.03, SPRING.bouncy); if (k <= 0.001) return; glyph(ctx, g.ch, X0 + g.cx, 530 + (1 - k) * 130, f2, C.gold, clamp(k, 0, 1.3), clamp(k, 0, 1.3)); });
  springLine(ctx, 'pas encore fait ?', X0 - 4, 650, font(92, 900, D), C.white, u, 1.9, { track: -3, drop: 110, stagger: 0.025, cfg: SPRING.snappy });
  // cadre vide d'un flyer, en pointillé, avec un « ? » qui bat
  const kf = springU(u, 2.5, SPRING.bouncy);
  if (kf > 0.01) {
    ctx.save(); ctx.translate(540, 1050 + (1 - kf) * 900); ctx.rotate(-0.04 + 0.015 * Math.sin(u * 2));
    ctx.setLineDash([26, 18]); ctx.lineDashOffset = -u * 30; ctx.strokeStyle = 'rgba(255,253,248,0.9)'; ctx.lineWidth = 8;
    rrect(ctx, -220, -250, 440, 500, 26); ctx.stroke(); ctx.setLineDash([]);
    const b = 1 + 0.08 * Math.max(0, Math.sin(u * M.TAU / 2));
    ctx.scale(b, b); text(ctx, '?', 0, 90, font(300, 900, D), C.gold, 'center'); ctx.restore();
  }
  ctx.restore();
}

// ---------------------------------------------------------------- S2 : 14 jours (u s2..s3)
function sDays(ctx, u) {
  bgRed(ctx, u);
  ctx.save(); M.zoomAbout(ctx, 1 + 0.06 * prog(u, TL.s2, TL.s3), 540, 700);
  springLine(ctx, 'L’offre finit le', X0 - 4, 360, font(110, 900, D), C.white, u, TL.s2 - 0.1, { track: -4, drop: 120, cfg: SPRING.snappy });
  springLine(ctx, '31 décembre', X0 - 8, 600, font(150, 900, D), C.gold, u, TL.s2 + 0.3, { track: -8, drop: 200, stagger: 0.04, cfg: SPRING.wobbly });
  // calendrier de fin de mois (18 -> 31), les cases s'allument une à une ; aucune date « aujourd'hui » affichée
  const n = 14, cw = 118, gap = 12, cols = 7, x0 = (W - (cols * cw + (cols - 1) * gap)) / 2;
  for (let i = 0; i < n; i++) {
    const k = springU(u, TL.s2 + 0.6 + i * 0.09, SPRING.snappy); if (k <= 0.001) continue;
    const cx = x0 + (i % cols) * (cw + gap), cy = 760 + Math.floor(i / cols) * (cw + gap) + (1 - k) * 60;
    ctx.save(); ctx.globalAlpha = clamp(k * 1.5);
    box(ctx, cx, cy, cw, cw, 20, i === n - 1 ? C.gold : 'rgba(255,253,248,0.14)');
    text(ctx, String(18 + i), cx + cw / 2, cy + cw / 2 + 20, font(54, 800, D), i === n - 1 ? C.ink : C.white, 'center');
    ctx.restore();
  }
  const kt = springU(u, TL.s2 + 2.0, SPRING.gentle);
  ctx.save(); ctx.globalAlpha = clamp(kt * 1.4); text(ctx, 'Offre flyers jusqu’au 31 décembre', X0, 1080 + (1 - kt) * 30, font(46, 700, D), C.white); ctx.restore();
  ctx.restore();
}

// ---------------------------------------------------------------- S3 : vos infos -> livré en 48 h (u s3..s4)
function sInfos(ctx, u, IMG) {
  bgRed(ctx, u);
  ctx.save(); M.zoomAbout(ctx, 1 + 0.04 * prog(u, TL.s3, TL.s4) + 0.01 * Math.sin(u * 2.4), 540, 800);
  const o = E.inCubic(prog(u, TL.s3b - 0.4, TL.s3b));
  if (o < 1) {
    ctx.save(); ctx.globalAlpha = 1 - o;
    springLine(ctx, 'Vous m’envoyez', X0 - 4, 360, font(104, 900, D), C.white, u, TL.s3 - 0.2, { track: -4, drop: 110, cfg: SPRING.snappy });
    const f2 = font(120, 400, A), L = layout(ctx, 'vos infos.', f2, -2);
    L.glyphs.forEach((g, j) => { const k = springU(u, TL.s3 + 0.3 + j * 0.03, SPRING.bouncy); if (k <= 0.001) return; glyph(ctx, g.ch, X0 + g.cx, 490 + (1 - k) * 110, f2, C.gold, clamp(k, 0, 1.3), clamp(k, 0, 1.3)); });
    ['Le nom de votre commerce', 'La date de l’événement', 'Votre offre de fêtes'].forEach((s, i) => {
      const k = springU(u, TL.s3 + i * 0.7, SPRING.bouncy); if (k <= 0.001) return;
      ctx.font = font(46, 700, D); const w = ctx.measureText(s).width + 80, x = W - X0 - w + (1 - k) * 300, y = 620 + i * 150;
      ctx.save(); ctx.globalAlpha = clamp(k * 1.6); box(ctx, x, y, w, 108, 40, C.white); text(ctx, s, x + 40, y + 70, font(46, 700, D), C.ink); ctx.restore();
    });
    ctx.restore();
  }
  if (o > 0) {
    ctx.save(); ctx.globalAlpha = o;
    kicker(ctx, 'TABLEAU DU SITE · FORMULE PRO', 250, C.gold, 1);
    springLine(ctx, 'Livré en 48 h', X0 - 4, 400, font(124, 900, D), C.white, u, TL.s3b, { track: -5, drop: 120, cfg: SPRING.snappy });
    // vraies cellules du tableau : colonne « Flyer Pro » (prix) et ligne « Délai de livraison »
    const k = springU(u, TL.s3b + 0.1, SPRING.bouncy), k2 = springU(u, TL.s3b + 0.6, SPRING.bouncy);
    const cw = 560, cx0 = W - X0 - cw;
    ctx.save(); ctx.globalAlpha = clamp(k * 2);
    text(ctx, 'Formule', X0, 640 + (1 - k) * 600, font(50, 800, D), C.white);
    capture(ctx, IMG.tab, [1166, 0, 400, 150], cx0, 540 + (1 - k) * 600, cw); ctx.restore();
    ctx.save(); ctx.globalAlpha = clamp(k2 * 2);
    text(ctx, 'Délai', X0, 860 + (1 - k2) * 600, font(50, 800, D), C.white);
    const y2 = 800 + (1 - k2) * 600; capture(ctx, IMG.tab, [1166, 845, 400, 99], cx0, y2, cw); ctx.restore();
    const p = E.inOutCubic(prog(u, TL.s3b + 1.0, TL.s3b + 1.6));
    if (p > 0) { const sx = cw / 400, cx = cx0 + 200 * sx, cy = y2 + 48 * sx;
      ctx.strokeStyle = C.gold; ctx.lineWidth = 9; ctx.lineCap = 'round'; ctx.beginPath(); ctx.ellipse(cx, cy, 120, 58, -0.03, -2.4, -2.4 + p * M.TAU * 1.04); ctx.stroke(); }
    const kt = springU(u, TL.s3b + 2.0, SPRING.gentle);
    ctx.save(); ctx.globalAlpha = clamp(kt * 1.4); text(ctx, 'Start 72 h · Prestige 24 h possible', X0, 1080 + (1 - kt) * 30, font(42, 600, D), C.white); ctx.restore();
    ctx.restore();
  }
  ctx.restore();
}

// ---------------------------------------------------------------- S4 : −20 %, vraie capture (u s4..end)
function sPrice(ctx, u, IMG) {
  ctx.save(); M.zoomAbout(ctx, 1 + 0.05 * prog(u, TL.s4, TL.end) + 0.012 * Math.sin(u * 3.2), 540, 900);
  fill(ctx, C.paper);
  kicker(ctx, 'TARIFS AFFICHÉS SUR LE SITE', 260, C.gold2, clamp(springU(u, TL.s4 + 0.1, SPRING.gentle) * 1.4));
  const k = springU(u, TL.s4 + 0.1, SPRING.bouncy), w = W - 2 * X0 + 20, x = X0 - 10, y = 320 + (1 - k) * 800;
  capture(ctx, IMG.tab, [740, 0, 1360, 150], x, y, w);
  const ks = springU(u, TL.s4 + 1.3, SPRING.wobbly);
  if (ks > 0) { ctx.save(); ctx.translate(540, 760); ctx.rotate(-0.08); ctx.scale(ks, ks);
    box(ctx, -330, -150, 660, 300, 40, C.red2); text(ctx, '−20 %', 0, 75, font(210, 900, D), C.white, 'center', -6); ctx.restore(); }
  const k3 = springU(u, TL.s4 + 2.2, SPRING.gentle);
  ctx.save(); ctx.globalAlpha = clamp(k3 * 1.4);
  text(ctx, 'Jusqu’au 31 décembre.', X0, 1030 - (1 - k3) * 40, font(64, 900, D), C.ink);
  text(ctx, 'Start 16 € · Pro 28 € · Prestige 39 €', X0, 1110 - (1 - k3) * 30, font(42, 700, D), C.ink2);
  text(ctx, 'Vous validez avant de payer.', X0, 1180 - (1 - k3) * 30, font(42, 600, D), C.ink2);
  ctx.restore();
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
  text(ctx, 'Votre flyer de fêtes.', X0, 750 - (1 - t1) * 40, font(80, 400, A), C.gold);
  text(ctx, 'Dès 16 € · −20 % jusqu’au 31/12', X0, 840 - (1 - t1) * 30, font(42, 600, D), C.white);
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
  images: { tab: 'assets/shots/live_flyer_table.png' },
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
  if (u < TL.s3) { slide(ctx, springU(u, TL.s2, SPRING.snappy), () => sHook(ctx, TL.s2 - 0.05), () => sDays(ctx, u), 'v'); return; }
  if (u < TL.s4) { slide(ctx, springU(u, TL.s3, SPRING.snappy), () => sDays(ctx, TL.s3 - 0.05), () => sInfos(ctx, u, IMG), 'h'); return; }
  if (u < eb) { slide(ctx, springU(u, TL.s4, SPRING.snappy), () => sInfos(ctx, TL.s4 - 0.05, IMG), () => sPrice(ctx, u, IMG), 'v'); return; }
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
