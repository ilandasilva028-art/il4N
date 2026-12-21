// IL4N — Vidéo du 21/12 « POV : carte de réveillon, sur Word ». Fonction pure du temps.
// Temps en beats (u), 128 bpm. Menu montré = exemple, commerce imaginaire (Le Mas des Oliviers).
import * as M from './lib/motion.js';
import { SUBS } from './subs.js';

const { W, H, E, prog, lerp, clamp, springU, SPRING, wobble, font, layout, glyph, text, fill, cover, crop, rrect, shake, mix, bump } = M;

const C = { night: '#111018', night2: '#1b1825', paper: '#f4f0e8', white: '#fffdf8', ink: '#17131d', gold: '#d6a96a', gold2: '#9a663e', muted: '#a49eaa', ink2: '#6d6870', yellow: '#ffd60a', black: '#0d0d10', red: '#ff4b33', green: '#1f8a4c', olive: '#3f5a2b', olive2: '#2c4220', cream: '#efe6d2' };
const D = 'Display', A = 'Accent';
const X0 = 76;

const TL = { s2: 6.0, s3: 11.7, s4: 17.3, s5: 21.9, end: 25.3 };   // débuts de scène (beats), recalés sur la voix
const HITS = [
  [0, 'titre', 'impact'],
  [0.5, 'menu', 'pop', { pitch: 'A5' }],
  [TL.s2 + 0.6, '1', 'blip', { pitch: 'D6' }],
  [TL.s2 + 1.2, '2', 'blip', { pitch: 'F6' }],
  [TL.s2 + 1.8, '3', 'blip', { pitch: 'A6' }],
  [TL.s2 + 2.4, '4', 'blip', { pitch: 'C7' }],
  [TL.s3 + 0.4, 'après', 'impact'],
  [TL.s3 + 2.4, 'prix', 'blip', { pitch: 'A5' }],
  [TL.s4 + 0.2, 'capture', 'thud'],
  [TL.s4 + 1.4, 'cercle', 'blip', { pitch: 'A5' }],
  [TL.s4 + 2.0, '39', 'impact'],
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



const MA = [1240, 1910];                                     // menu « après » (pixels)
const ZONES = [[120, 150, 1000, 200], [1000, 520, 160, 980], [110, 1540, 1020, 200]];   // style du titre · colonne des prix · formule midi
function bgOlive(ctx, u) {
  fill(ctx, C.olive2);
  const g = ctx.createRadialGradient(760, 520, 0, 760, 520, 1100); g.addColorStop(0, 'rgba(214,169,106,0.20)'); g.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
}
function img(ctx, im, cx, cy, w, rot, a = 1, k = 1) {
  if (!im) return; const h = w * im.height / im.width;
  ctx.save(); ctx.globalAlpha = a; ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(k, k);
  shadow(ctx, 70, 30, 0.45); ctx.fillStyle = '#000'; ctx.fillRect(-w / 2, -h / 2, w, h); noShadow(ctx);
  ctx.drawImage(im, -w / 2, -h / 2, w, h); ctx.restore(); return h;
}

// ---------------------------------------------------------------- S1 : accroche POV (u 0..s2)
function sHook(ctx, u, IMG) {
  bgOlive(ctx, u);
  ctx.save(); M.zoomAbout(ctx, 1 + 0.05 * prog(u, 0, TL.s2), 540, 700);
  springLine(ctx, 'POV : carte de', X0 - 4, 330, font(112, 900, D), C.white, u, -2.5, { track: -4, drop: 140, stagger: 0.03, cfg: SPRING.snappy });
  const f2 = font(102, 400, A), L2 = layout(ctx, 'réveillon, sur Word.', f2, -2);
  L2.glyphs.forEach((g, j) => { const k = springU(u, 0.5 + j * 0.03, SPRING.bouncy); if (k <= 0.001) return; glyph(ctx, g.ch, X0 + g.cx, 470 + (1 - k) * 130, f2, C.gold, clamp(k, 0, 1.3), clamp(k, 0, 1.3)); });
  const kf = springU(u, 0.4, SPRING.bouncy);
  img(ctx, IMG.avant, 540, 1000 + (1 - kf) * 1400, 500, -0.05 + 0.012 * Math.sin(u * 2.2), 1, 1);
  if (kf > 0.3) tag(ctx, 'AVANT', 320, 700 + (1 - kf) * 1400, C.red, C.white);
  ctx.restore();
  honest(ctx, W - X0 + 10, 640, clamp(kf * 1.4));
}

// ---------------------------------------------------------------- S2 : quatre polices, des prix qui dansent (u s2..s3)
const AV = { cx: 540, cy: 1000, w: 500, rot: -0.05 };          // même placement que S1 (image 768×960)
const BADGES = [[352, 158, 'Titre'], [232, 245, 'Rubrique'], [312, 355, 'Texte'], [375, 605, 'Formule']];   // pixels image -> style différent
function sPolices(ctx, u, IMG) {
  bgOlive(ctx, u);
  ctx.save(); M.zoomAbout(ctx, 1 + 0.05 * prog(u, TL.s2, TL.s3), 540, 800);
  springLine(ctx, 'Quatre polices,', X0 - 2, 330, font(104, 900, D), C.white, u, TL.s2 + 0.1, { track: -4, drop: 110, cfg: SPRING.snappy });
  const f2 = font(112, 400, A), L = layout(ctx, 'des prix qui dansent.', f2, -2);
  L.glyphs.forEach((g, j) => { const k = springU(u, TL.s2 + 2.8 + j * 0.025, SPRING.bouncy); if (k <= 0.001) return; glyph(ctx, g.ch, X0 + g.cx, 460 + (1 - k) * 110, f2, C.gold, clamp(k, 0, 1.3), clamp(k, 0, 1.3)); });
  const h = img(ctx, IMG.avant, AV.cx, AV.cy, AV.w, AV.rot + 0.01 * Math.sin(u * 2), 1, 1 + 0.04 * prog(u, TL.s2, TL.s3));
  const s = AV.w / 768, x0 = AV.cx - AV.w / 2, y0 = AV.cy - h / 2;
  BADGES.forEach(([px, py], i) => {
    const k = springU(u, TL.s2 + 0.6 + i * 0.6, SPRING.bouncy); if (k <= 0.01) return;
    const cx = x0 + px * s, cy = y0 + py * s; ctx.save(); ctx.translate(cx, cy); ctx.scale(clamp(k, 0, 1.3), clamp(k, 0, 1.3));
    shadow(ctx, 18, 6, 0.5); ctx.beginPath(); ctx.arc(0, 0, 36, 0, M.TAU); ctx.fillStyle = C.red; ctx.fill(); noShadow(ctx);
    text(ctx, String(i + 1), 0, 14, font(44, 900, D), C.white, 'center'); ctx.restore();
  });
  const p = E.inOutCubic(prog(u, TL.s2 + 3.0, TL.s2 + 3.8));        // les prix : cercle qui tremble
  if (p > 0) { const cx = x0 + 440 * s, cy = y0 + 345 * s; ctx.save(); ctx.strokeStyle = C.yellow; ctx.lineWidth = 8; ctx.lineCap = 'round'; ctx.beginPath(); ctx.ellipse(cx, cy + 2 * Math.sin(u * 14), 70 * s * 1.6, 150 * s * 1.6, 0.05, -2, -2 + p * M.TAU); ctx.stroke(); ctx.restore(); }
  ctx.restore();
  honest(ctx, W - X0 + 10, 640, 1);
}

// ---------------------------------------------------------------- S3 : une seule écriture, des prix alignés (u s3..s4)
function sApres(ctx, u, IMG) {
  bgOlive(ctx, u);
  ctx.save(); M.zoomAbout(ctx, 1 + 0.05 * prog(u, TL.s3, TL.s4) + 0.01 * Math.sin(u * 2.6), 540, 900);
  springLine(ctx, 'Une seule écriture,', X0 - 2, 330, font(92, 900, D), C.white, u, TL.s3 + 0.1, { track: -4, drop: 110, cfg: SPRING.snappy });
  const f2 = font(100, 400, A), L = layout(ctx, 'des prix alignés.', f2, -2);
  L.glyphs.forEach((g, j) => { const k = springU(u, TL.s3 + 1.6 + j * 0.025, SPRING.bouncy); if (k <= 0.001) return; glyph(ctx, g.ch, X0 + g.cx, 440 + (1 - k) * 110, f2, C.gold, clamp(k, 0, 1.3), clamp(k, 0, 1.3)); });
  const w = 540, h = w * MA[1] / MA[0], cx = 540, cy = 520 + h / 2, x0 = cx - w / 2, y0 = cy - h / 2;
  const m = E.inOutCubic(prog(u, TL.s3 + 0.2, TL.s3 + 1.1));
  if (m < 1) img(ctx, IMG.avant, AV.cx, AV.cy, AV.w, AV.rot * (1 - m), 1 - m);
  if (m > 0) {
    img(ctx, IMG.apres, cx, cy, w, 0, m);
    tag(ctx, 'APRÈS', x0 - 20, y0 + 18, C.green, C.white);
    [0, 1].forEach((i) => {
      const t0 = i === 0 ? TL.s3 + 1.2 : TL.s3 + 2.4, t1 = i === 0 ? TL.s3 + 2.4 : TL.s4;
      const p = clamp(prog(u, t0, t0 + 0.5)) * (1 - prog(u, t1 - 0.3, t1)); if (p <= 0) return;
      const z = ZONES[i], s = w / MA[0], rx = x0 + z[0] * s, ry = y0 + z[1] * s, rw = z[2] * s, rh = z[3] * s;
      ctx.save(); ctx.strokeStyle = C.yellow; ctx.lineWidth = 8; ctx.globalAlpha = p; rrect(ctx, rx - 12, ry - 12, rw + 24, rh + 24, 20); ctx.stroke(); ctx.restore();
      check(ctx, rx + rw + 4, ry - 6, 34, prog(u, t0 + 0.3, t0 + 0.9), C.yellow, C.black);
    });
  }
  ctx.restore();
  honest(ctx, W - X0 + 10, 640, 1);
}

// ---------------------------------------------------------------- S3 : le prix, vraie capture du site (u s4..end)
const TAB = [0, 0, 2381, 568], TABZ = [1580, 170, 820, 225];      // grille « Les autres créations » / zoom sur « Menu de restaurant 39 € »
function sPrice(ctx, u, IMG) {
  ctx.save(); M.zoomAbout(ctx, 1 + 0.05 * prog(u, TL.s4, TL.end) + 0.012 * Math.sin(u * 3.2), 540, 900);
  fill(ctx, C.paper);
  kicker(ctx, 'TARIF AFFICHÉ SUR LE SITE', 280, C.gold2, clamp(springU(u, TL.s4 + 0.1, SPRING.gentle) * 1.4));
  springLine(ctx, 'Votre menu', X0 - 2, 420, font(120, 900, D), C.ink, u, TL.s4 + 0.2, { track: -4, drop: 110, cfg: SPRING.snappy });
  const k = springU(u, TL.s4 + 0.25, SPRING.bouncy);
  const w = W - 2 * X0 + 20, x = X0 - 10, y = 500 + (1 - k) * 800;
  const z = E.inOutCubic(prog(u, TL.s4 + 0.5, TL.s4 + 1.3));
  const src = TAB.map((v, i) => lerp(v, TABZ[i], z)), h = w * src[3] / src[2];
  ctx.save(); ctx.globalAlpha = clamp(k * 2);
  shadow(ctx, 70, 26, 0.22); box(ctx, x, y, w, h, 30, C.white); noShadow(ctx);
  if (IMG.tab) { ctx.save(); rrect(ctx, x, y, w, h, 30); ctx.clip(); crop(ctx, IMG.tab, src, x, y, w, h); ctx.restore(); }
  ctx.restore();
  const p = E.inOutCubic(prog(u, TL.s4 + 1.3, TL.s4 + 1.9));
  if (p > 0) {
    const sx = w / src[2], cx = x + (2295 - src[0]) * sx, cy = y + (270 - src[1]) * sx;
    ctx.save(); ctx.strokeStyle = C.red; ctx.lineWidth = 9; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.ellipse(cx, cy, 110 * sx, 62 * sx, -0.03, -2.4, -2.4 + p * M.TAU * 1.04); ctx.stroke(); ctx.restore();
  }
  springLine(ctx, '39 €', X0 - 4, 1050, font(230, 900, D), C.olive, u, TL.s4 + 2.0, { stagger: 0.06, drop: 180, track: -10, cfg: SPRING.wobbly });
  const k3 = springU(u, TL.s5 - 0.2, SPRING.gentle);
  ctx.save(); ctx.globalAlpha = clamp(k3 * 1.4);
  text(ctx, 'Carte ou menu du jour.', X0, 1180 - (1 - k3) * 40, font(54, 800, D), C.ink);
  text(ctx, 'Vous validez avant de payer.', X0, 1250 - (1 - k3) * 30, font(38, 600, D), C.ink2);
  ctx.restore();
  ctx.restore();
}

// ---------------------------------------------------------------- S4 carte de fin
const PILL = { x: X0, y: 1100, w: W - 2 * X0, h: 140 };
function sEnd(ctx, u) {
  fill(ctx, C.night); halo(ctx, 800, 560, 760, 0.16);
  const T = TL.end;
  const L = springLine(ctx, 'il4n', X0 - 6, 560, font(170, 900, D), C.white, u, T, { stagger: 0.06, drop: 140, track: -8 });
  const kd = springU(u, T + 0.5, SPRING.wobbly);
  if (kd > 0) { ctx.beginPath(); ctx.arc(X0 - 6 + L.width + 26, 548, 17 * kd, 0, M.TAU); ctx.fillStyle = C.gold; ctx.fill(); }
  const t1 = springU(u, T + 0.7, SPRING.gentle);
  ctx.save(); ctx.globalAlpha = clamp(t1 * 1.4);
  text(ctx, 'Un menu qu’on lit.', X0, 750 - (1 - t1) * 40, font(80, 400, A), C.gold);
  text(ctx, 'Menu 39 € · validé avant paiement', X0, 840 - (1 - t1) * 30, font(42, 600, D), C.white);
  text(ctx, 'Graphiste à Sarrians · Vaucluse', X0, 905 - (1 - t1) * 30, font(36, 500, D), C.muted);
  ctx.restore();
  const br = 1 + 0.035 * bump(u, T + 2, 0.6) + 0.03 * bump(u, T + 4, 0.6);
  ctx.save(); ctx.translate(PILL.x + PILL.w / 2, PILL.y + PILL.h / 2); ctx.scale(br, br); ctx.translate(-(PILL.x + PILL.w / 2), -(PILL.y + PILL.h / 2));
  box(ctx, PILL.x, PILL.y, PILL.w, PILL.h, PILL.h / 2, C.gold);
  ctx.globalAlpha = clamp(springU(u, T + 0.2, SPRING.gentle) * 1.5);
  text(ctx, 'Commentez CARTE', PILL.x + 60, PILL.y + PILL.h / 2 + 20, font(58, 800, D), C.ink);
  arrowNE(ctx, PILL.x + PILL.w - 100, PILL.y + PILL.h / 2 - 21, 40, C.ink, 7);
  ctx.restore();
  ctx.save(); ctx.globalAlpha = clamp(springU(u, T + 1.0, SPRING.gentle) * 1.4);
  text(ctx, 'ou écrivez-moi en privé', W / 2, 1300, font(40, 600, D), C.muted, 'center'); ctx.restore();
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
  images: { tab: 'assets/shots/live_creations.png', avant: 'assets/menu_avant_raw.png', apres: 'assets/menu_apres_v2.png' },
  hits: HITS,
  draw(ctx, u, t, IMG) { drawScene(ctx, u, t, IMG); subtitles(ctx, t); },
});
function slide(ctx, k, a, b, dir) {   // dir 'v' : vers le haut, 'h' : vers la gauche
  if (k < 0.995) { ctx.save(); dir === 'v' ? ctx.translate(0, -k * H) : ctx.translate(-k * W, 0); a(); ctx.restore(); }
  ctx.save(); dir === 'v' ? ctx.translate(0, (1 - Math.min(1, k)) * H) : ctx.translate((1 - Math.min(1, k)) * W, 0); b(); ctx.restore();
}
function drawScene(ctx, u, t, IMG) {
  const eb = TL.end - 0.5;
  if (u < TL.s2) { sHook(ctx, u, IMG); return; }
  if (u < TL.s3) { slide(ctx, springU(u, TL.s2, SPRING.snappy), () => sHook(ctx, TL.s2 - 0.05, IMG), () => sPolices(ctx, u, IMG), 'v'); return; }
  if (u < TL.s4) { slide(ctx, springU(u, TL.s3, SPRING.snappy), () => sPolices(ctx, TL.s3 - 0.05, IMG), () => sApres(ctx, u, IMG), 'h'); return; }
  if (u < eb) { slide(ctx, springU(u, TL.s4, SPRING.snappy), () => sApres(ctx, TL.s4 - 0.05, IMG), () => sPrice(ctx, u, IMG), 'h'); return; }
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
