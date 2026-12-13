// IL4N — Vidéo du 13/12 « Logo flou → logo net ». Fonction pure du temps : window.seek(t) peint l'image t.
// Temps en beats (u), 128 bpm, 28 beats (13,1 s).
import * as M from './lib/motion.js';
import { SUBS } from './subs.js';

const { W, H, E, prog, lerp, clamp, springU, SPRING, wobble, font, layout, glyph, text, fill, cover, crop, rrect, shake, mix, bump } = M;

const C = { night: '#111018', night2: '#1b1825', paper: '#f4f0e8', white: '#fffdf8', ink: '#17131d', gold: '#d6a96a', gold2: '#9a663e', muted: '#a49eaa', ink2: '#6d6870' };
const D = 'Display', A = 'Accent';
const X0 = 76;

const HITS = [
  [0, 'Votre logo', 'impact'],
  [1, 'est flou ?', 'pop', { pitch: 'D6' }],
  [1.6, 'carte monte', 'whoosh', { len: 0.35, from: 400, to: 1800 }],
  [2.4, 'carte posée', 'thud'],
  [4.2, 'whip vertical', 'whoosh', { len: 0.4, from: 2400, to: 500 }],
  [4.75, 'carte avant posée', 'thud'],
  [4.75, 'Sur vos cartes', 'pop', { pitch: 'A5' }],
  [5.7, 'ça fait pas pro', 'boing', { pitch: 'D5', to: 'A4' }],
  [7, 'montée', 'riser', { len: 0.9 }],
  [8, 'DROP : balayage', 'impact'],
  [8.8, 'Le même logo', 'pop', { pitch: 'D6' }],
  [11.0, 'enfin net', 'pop', { pitch: 'F6' }],
  [12.25, 'whip horizontal', 'whoosh', { len: 0.4, from: 2600, to: 600, pan: 0.3 }],
  [12.5, 'enseigne', 'thud'],
  [12.8, 'zoom', 'swell', { len: 1.2 }],
  [12.75, 'Parfait', 'pop', { pitch: 'A5' }],
  [13.55, 'très grand', 'pop', { pitch: 'D6' }],
  [15.5, 'volet', 'whoosh', { len: 0.3, from: 400, to: 1800 }],
  [15.8, 'carte prix', 'thud'],
  [16.7, '129 €', 'impact'],
  [17.4, 'cercle', 'blip', { pitch: 'A5' }],
  [21.1, 'vers la pastille', 'whoosh', { len: 0.3, from: 1800, to: 400 }],
  [21.5, 'carte de fin', 'impact'],
  [22.1, 'logo', 'bell', { pitch: 'D6' }],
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


// ---------------------------------------------------------------- le logo (exemple fictif, dessiné en vecteurs)
// s = rayon de l'emblème en px. Vectoriel : net à toutes les tailles (c'est le sujet de la vidéo).
const LOGO_P = { ring: '#2f4a3a', disc: '#2f4a3a', mono: '#e3b27a', word: '#2f4a3a', sub: '#a8672f' };
const LOGO_SIGN = { ring: '#f4f0e8', disc: '#24392d', mono: '#e3b27a', word: '#f4f0e8', sub: '#e3b27a' };
function logoWidth(s) { return 2 * s + 0.4 * s + 4.9 * s; }
function drawLogo(ctx, x, y, s, P = LOGO_P) {   // x = bord gauche, y = centre vertical
  const cx = x + s;
  ctx.save();
  ctx.beginPath(); ctx.arc(cx, y, s, 0, M.TAU); ctx.lineWidth = 0.07 * s; ctx.strokeStyle = P.ring; ctx.stroke();
  ctx.beginPath(); ctx.arc(cx, y, 0.84 * s, 0, M.TAU); ctx.fillStyle = P.disc; ctx.fill();
  // monogramme : deux planches en V + copeau
  ctx.fillStyle = P.mono;
  ctx.beginPath(); ctx.moveTo(cx - 0.5 * s, y - 0.48 * s); ctx.lineTo(cx - 0.27 * s, y - 0.48 * s); ctx.lineTo(cx + 0.02 * s, y + 0.34 * s); ctx.lineTo(cx - 0.1 * s, y + 0.5 * s); ctx.closePath(); ctx.fill();
  ctx.beginPath(); ctx.moveTo(cx + 0.5 * s, y - 0.48 * s); ctx.lineTo(cx + 0.27 * s, y - 0.48 * s); ctx.lineTo(cx - 0.02 * s, y + 0.34 * s); ctx.lineTo(cx + 0.1 * s, y + 0.5 * s); ctx.closePath(); ctx.fill();
  ctx.beginPath(); ctx.arc(cx + 0.36 * s, y - 0.6 * s, 0.14 * s, Math.PI * 0.9, Math.PI * 2.3); ctx.lineWidth = 0.06 * s; ctx.strokeStyle = P.mono; ctx.stroke();
  // nom
  const tx = x + 2.4 * s;
  text(ctx, 'MAISON', tx, y - 0.22 * s, font(0.46 * s, 700, D), P.sub, 'left', 0.12 * s);
  text(ctx, 'Vérel', tx - 0.04 * s, y + 0.62 * s, font(1.02 * s, 900, D), P.word, 'left', -0.02 * s);
  ctx.restore();
}
// version floue : le même logo rendu minuscule puis étiré (ce qu'on reçoit souvent : un JPEG de 200 px)
let LOWRES = null; const SO = 8;
function lowres() {
  if (LOWRES) return LOWRES;
  const c = document.createElement('canvas'); c.width = Math.ceil(logoWidth(SO) + 4); c.height = 2 * SO + 4;
  const g = c.getContext('2d'); g.fillStyle = C.white; g.fillRect(0, 0, c.width, c.height); drawLogo(g, 2, SO + 2, SO);
  return (LOWRES = c);
}
function drawLogoBlur(ctx, x, y, s) {
  const c = lowres(), f = s / SO;
  ctx.save(); ctx.imageSmoothingEnabled = false; ctx.filter = `blur(${(0.14 * s).toFixed(1)}px)`;
  ctx.drawImage(c, x - 2 * f, y - (SO + 2) * f, c.width * f, c.height * f); ctx.restore();
}

// la carte de visite (exemple fictif) ; wipe = part « net » révélée de gauche à droite
function card(ctx, cx, cy, w, rot, wipe = 1, scale = 1) {
  const h = w * 0.58, s = w * 0.088, lw = logoWidth(s), lx = -lw / 2, ly = -h * 0.1;
  ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(scale, scale);
  shadow(ctx, 90, 40, 0.5); box(ctx, -w / 2, -h / 2, w, h, 22, C.white); noShadow(ctx);
  const body = () => {
    ctx.fillStyle = '#e8e0d0'; ctx.fillRect(-w * 0.3, h * 0.2, w * 0.6, 2);
    text(ctx, 'Julien Vérel · menuisier', 0, h * 0.33, font(w * 0.04, 600, D), C.ink2, 'center');
  };
  ctx.save(); rrect(ctx, -w / 2, -h / 2, w, h, 22); ctx.clip();
  if (wipe < 1) { drawLogoBlur(ctx, lx, ly, s); body(); }
  if (wipe > 0) {
    ctx.save(); ctx.beginPath(); ctx.rect(-w / 2, -h / 2, w * wipe, h); ctx.clip();
    ctx.fillStyle = C.white; ctx.fillRect(-w / 2, -h / 2, w, h); drawLogo(ctx, lx, ly, s); body(); ctx.restore();
    if (wipe < 1) { ctx.fillStyle = C.gold; ctx.fillRect(-w / 2 + w * wipe - 6, -h / 2, 12, h); }
  }
  ctx.restore(); ctx.restore();
  return h;
}

// ---------------------------------------------------------------- S1 accroche (u 0..4.2)
function sHook(ctx, u) {
  fill(ctx, C.night); halo(ctx, 800, 560, 760, 0.16);
  kicker(ctx, 'IDENTITÉ · LOGO', 420, C.gold, E.outCubic(prog(u, -0.2, 0.7)));
  springLine(ctx, 'Votre logo', X0 - 4, 600, font(150, 900, D), C.white, u, -0.25, { track: -6, drop: 160 });
  const f2 = font(166, 400, A); const L2 = layout(ctx, 'est flou ?', f2, -4);
  L2.glyphs.forEach((g, j) => {
    const k = springU(u, 0.95 + j * 0.035, SPRING.bouncy); if (k <= 0.001) return;
    glyph(ctx, g.ch, X0 + g.cx, 790 + (1 - k) * 150, f2, C.gold, clamp(k, 0, 1.3), clamp(k, 0, 1.3));
  });
  // le résultat d'abord : la carte nette monte, inclinée
  const k = springU(u, 1.55, SPRING.snappy);
  if (k > 0) {
    const q = 0.03 * wobble(u - 2.4, 2.2, 5);
    card(ctx, 540, 1115 + (1 - k) * 1100, 820, -0.05 + q, 1);
    honest(ctx, W - X0 + 10, 846, clamp(k * 1.4));
  }
}

// ---------------------------------------------------------------- S2 le problème (u 4.2..8)
const CARD = { cx: 540, cy: 1000, w: 860 };
function sProblem(ctx, u, wipe = 0) {
  fill(ctx, C.night2);
  const k = springU(u, 4.3, SPRING.bouncy);
  const sh = 0.012 * Math.sin(u * 22) * (1 - prog(u, 5, 6.2)) * (wipe ? 0 : 1);
  const h = card(ctx, CARD.cx, CARD.cy + (1 - k) * 260, CARD.w, 0.02 + sh, wipe, lerp(0.92, 1, k));
  if (wipe < 0.5) tag(ctx, 'AVANT', CARD.cx - CARD.w / 2 + 24, CARD.cy - h / 2 - 24, C.white, C.night);
  else tag(ctx, 'APRÈS', CARD.cx + CARD.w / 2 - 24 - 175, CARD.cy - h / 2 - 24, C.gold, C.night);
  kicker(ctx, 'EXEMPLE · COMMERCE IMAGINAIRE', 285, C.muted, 1);
}
function sProblemText(ctx, u) {
  springLine(ctx, 'Sur vos cartes,', X0 - 2, 420, font(108, 900, D), C.white, u, 4.55, { track: -4 });
  const f2 = font(140, 400, A); const L = layout(ctx, 'ça fait pas pro.', f2, -2);
  L.glyphs.forEach((g, j) => {
    const k = springU(u, 5.5 + j * 0.035, SPRING.wobbly); if (k <= 0.001) return;
    const sq = 0.1 * wobble(u - 6.5, 2.4, 4);
    glyph(ctx, g.ch, X0 + g.cx, 545 + (1 - k) * 140, f2, C.gold, clamp(k) * (1 + sq), clamp(k) * (1 - sq));
  });
}

// ---------------------------------------------------------------- S3 DROP : même logo (u 8..11.7)
function sDrop(ctx, u) {
  const wipe = E.inOutCubic(prog(u, 7.95, 8.9));
  ctx.save(); shake(ctx, u, 8, 18, 5, 0.14);
  M.zoomAbout(ctx, (1.06) ** E.outCubic(prog(u, 8.9, 12.2)), CARD.cx, CARD.cy);
  sProblem(ctx, Math.max(u, 6.3), wipe);
  ctx.restore();
  const out = E.inCubic(prog(u, 7.95, 8.4));
  if (out < 1) { ctx.save(); ctx.globalAlpha = 1 - out; ctx.translate(0, -out * 120); sProblemText(ctx, Math.max(u, 7.2)); ctx.restore(); }
  springLine(ctx, 'Le même logo,', X0 - 2, 420, font(112, 900, D), C.white, u, 8.65, { track: -5, drop: 90, cfg: SPRING.snappy });
  const f2 = font(130, 400, A); const L = layout(ctx, 'enfin net.', f2, -2);
  L.glyphs.forEach((g, j) => {
    const k = springU(u, 10.85 + j * 0.03, SPRING.bouncy); if (k <= 0.001) return;
    glyph(ctx, g.ch, X0 + g.cx, 565 + (1 - k) * 120, f2, C.gold, clamp(k, 0, 1.3), clamp(k, 0, 1.3));
  });
}

// ---------------------------------------------------------------- S4 en très grand : l'enseigne (u 11.7..15.7)
function sSign(ctx, u) {
  fill(ctx, C.night); halo(ctx, 540, 1050, 900, 0.12);
  // façade : enseigne en bois vert, puis zoom très fort sur l'emblème (il reste net)
  const z = Math.pow(4.2, E.inOutCubic(prog(u, 12.8, 15.4)));
  const s = 120, lw = logoWidth(s), lx = 540 - lw / 2, ly = 1060, ecx = lx + s;
  ctx.save(); M.zoomAbout(ctx, z, lerp(540, ecx, clamp(z - 1)), ly);
  const bw = lw + 160, bh = 2 * s + 150, bx = 540 - bw / 2, by = ly - bh / 2;
  shadow(ctx, 80, 30, 0.6); box(ctx, bx - 18, by - 18, bw + 36, bh + 36, 20, '#6e4a2c'); noShadow(ctx);
  box(ctx, bx, by, bw, bh, 12, '#24392d');
  drawLogo(ctx, lx, ly, s, LOGO_SIGN);
  ctx.fillStyle = 'rgba(255,240,210,0.10)'; ctx.fillRect(bx, by, bw, 8);
  ctx.restore();
  // dégradé haut pour la lisibilité du texte
  const g = ctx.createLinearGradient(0, 0, 0, 700); g.addColorStop(0, 'rgba(17,16,24,0.95)'); g.addColorStop(1, 'rgba(17,16,24,0)');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, 700);
  kicker(ctx, 'FICHIER VECTORIEL', 285, C.gold, clamp(springU(u, 12.45, SPRING.gentle) * 1.4));
  springLine(ctx, 'Parfait,', X0 - 2, 420, font(118, 900, D), C.white, u, 12.6, { track: -5, drop: 90, cfg: SPRING.snappy });
  const f2 = font(110, 400, A); const L = layout(ctx, 'même en très grand.', f2, -2);
  L.glyphs.forEach((g2, j) => {
    const k = springU(u, 13.4 + j * 0.022, SPRING.bouncy); if (k <= 0.001) return;
    glyph(ctx, g2.ch, X0 + g2.cx, 540 + (1 - k) * 120, f2, C.gold, clamp(k, 0, 1.3), clamp(k, 0, 1.3));
  });
}

// ---------------------------------------------------------------- S5 le prix, vraie capture (u 15.7..21.3)
// carte « Pack Artisan 129 € » dans live_autres.png (2264×680)
const PRICE_SRC = [1522, 384, 742, 162];
function sPrice(ctx, u, IMG) {
  fill(ctx, C.paper);
  kicker(ctx, 'TARIF AFFICHÉ SUR LE SITE', 420, C.gold2, clamp(springU(u, 15.8, SPRING.gentle) * 1.4));
  const k = springU(u, 15.75, SPRING.bouncy);
  const w = W - 2 * X0 + 20, h = w * PRICE_SRC[3] / PRICE_SRC[2];
  const x = X0 - 10, y = 500 + (1 - k) * 700;
  ctx.save(); ctx.globalAlpha = clamp(k * 2);
  shadow(ctx, 70, 26, 0.18); box(ctx, x, y, w, h, 34, C.white); noShadow(ctx);
  if (IMG.autres) { ctx.save(); rrect(ctx, x, y, w, h, 34); ctx.clip(); crop(ctx, IMG.autres, PRICE_SRC, x, y, w, h); ctx.restore(); }
  ctx.restore();
  const p = E.inOutCubic(prog(u, 17.2, 18));
  if (p > 0) {
    const cx = x + w * 0.885, cy = y + h * 0.27, rx = 140, ry = 72;
    ctx.save(); ctx.strokeStyle = C.gold; ctx.lineWidth = 9; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.ellipse(cx, cy, rx, ry, -0.08, -2.4, -2.4 + p * M.TAU * 1.04); ctx.stroke(); ctx.restore();
  }
  springLine(ctx, '129 €', X0 - 10, 1060, font(300, 900, D), C.ink, u, 16.6, { stagger: 0.07, drop: 200, track: -12, cfg: SPRING.wobbly });
  const k2 = springU(u, 17.8, SPRING.gentle);
  ctx.save(); ctx.globalAlpha = clamp(k2 * 1.4);
  text(ctx, 'Logo + cartes de visite', X0, 1180 - (1 - k2) * 40, font(84, 400, A), C.gold2);
  text(ctx, '+ plaquette.', X0, 1262 - (1 - k2) * 40, font(84, 400, A), C.gold2);
  text(ctx, 'Vous validez avant de payer.', X0, 1325 - (1 - k2) * 30, font(40, 500, D), C.ink2);
  ctx.restore();
}

// ---------------------------------------------------------------- S6 carte de fin (u 21.5..28)
const PILL = { x: X0, y: 1150, w: W - 2 * X0, h: 140 };
function sEnd(ctx, u) {
  fill(ctx, C.night); halo(ctx, 800, 560, 760, 0.16);
  const L = springLine(ctx, 'il4n', X0 - 6, 600, font(170, 900, D), C.white, u, 21.6, { stagger: 0.06, drop: 140, track: -8 });
  const kd = springU(u, 22.1, SPRING.wobbly);
  if (kd > 0) { ctx.beginPath(); ctx.arc(X0 - 6 + L.width + 26, 588, 17 * kd, 0, M.TAU); ctx.fillStyle = C.gold; ctx.fill(); }
  const t1 = springU(u, 22.3, SPRING.gentle);
  ctx.save(); ctx.globalAlpha = clamp(t1 * 1.4);
  text(ctx, 'Votre logo, net partout.', X0, 790 - (1 - t1) * 40, font(92, 400, A), C.gold);
  text(ctx, 'Pack Artisan 129 € · vous validez avant', X0, 880 - (1 - t1) * 30, font(42, 600, D), C.white);
  text(ctx, 'Graphiste à Sarrians · Vaucluse', X0, 945 - (1 - t1) * 30, font(38, 500, D), C.muted);
  ctx.restore();
  const br = 1 + 0.035 * bump(u, 23.6, 0.6) + 0.03 * bump(u, 25.6, 0.6) + 0.03 * bump(u, 27.2, 0.5);
  ctx.save(); ctx.translate(PILL.x + PILL.w / 2, PILL.y + PILL.h / 2); ctx.scale(br, br); ctx.translate(-(PILL.x + PILL.w / 2), -(PILL.y + PILL.h / 2));
  box(ctx, PILL.x, PILL.y, PILL.w, PILL.h, PILL.h / 2, C.gold);
  ctx.globalAlpha = clamp(springU(u, 21.8, SPRING.gentle) * 1.5);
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
  images: { autres: 'assets/shots/live_autres.png' },
  hits: HITS,
  draw(ctx, u, t, IMG) { drawScene(ctx, u, t, IMG); subtitles(ctx, t); },
});
function drawScene(ctx, u, t, IMG) {
  if (u < 4.2) { sHook(ctx, u); return; }
  if (u < 7.95) {
    const k = springU(u, 4.2, SPRING.snappy);
    if (k < 0.995) { ctx.save(); ctx.translate(0, -k * H); sHook(ctx, u); ctx.restore(); }
    ctx.save(); ctx.translate(0, (1 - Math.min(1, k)) * H); sProblem(ctx, u, 0); sProblemText(ctx, u); ctx.restore();
    return;
  }
  if (u < 12.25) { sDrop(ctx, u); return; }
  if (u < 15.5) {
    const k = springU(u, 12.25, SPRING.snappy);
    if (k < 0.995) { ctx.save(); ctx.translate(-k * W, 0); sDrop(ctx, u); ctx.restore(); }
    ctx.save(); ctx.translate((1 - Math.min(1, k)) * W, 0); sSign(ctx, u); ctx.restore();
    return;
  }
  if (u < 21.1) {
    const k = E.inOutCubic(prog(u, 15.5, 16.0));
    if (k < 1) { ctx.save(); ctx.translate(0, -k * H); sSign(ctx, Math.min(u, 15.5)); ctx.restore(); }
    ctx.save(); ctx.translate(0, (1 - k) * H); sPrice(ctx, u, IMG); ctx.restore();
    return;
  }
  const m = E.inOutCubic(prog(u, 21.1, 21.6));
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
