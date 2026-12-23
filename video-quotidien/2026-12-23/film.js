// IL4N — Vidéo du 23/12 « Fermé le 25 ? Dites-le ». Fonction pure du temps.
// Temps en beats (u), 128 bpm. Porte, calendrier et visuel d'horaires = exemple dessiné (commerce imaginaire).
import * as M from './lib/motion.js';
import { SUBS } from './subs.js';

const { W, H, E, prog, lerp, clamp, springU, SPRING, wobble, font, layout, glyph, text, fill, cover, crop, rrect, shake, mix, bump } = M;

const C = { night: '#111018', night2: '#1b1825', paper: '#f4f0e8', white: '#fffdf8', ink: '#17131d', gold: '#d6a96a', gold2: '#9a663e', muted: '#a49eaa', ink2: '#6d6870', yellow: '#ffd60a', black: '#0d0d10', red: '#ff4b33', green: '#1f8a4c', olive: '#3f5a2b', olive2: '#2c4220', cream: '#efe6d2' };
const D = 'Display', A = 'Accent';
const X0 = 76;

const TL = { s2: 4.4, s3: 9.4, s4: 13.8, s5: 19.8, end: 24.0 };   // débuts de scène (beats), recalés sur la voix
const HITS = [
  [0, 'titre', 'impact'],
  [1.0, 'poignée', 'tick'], [1.5, 'poignée', 'tick'],
  [TL.s2 + 0.8, 'page arrachée', 'whoosh'],
  [TL.s2 + 2.0, 'tampon fermé', 'thud'],
  [TL.s3 + 0.5, 'ligne 1', 'blip', { pitch: 'D6' }],
  [TL.s3 + 1.0, 'ligne 2', 'blip', { pitch: 'E6' }],
  [TL.s3 + 1.5, 'ligne 3', 'blip', { pitch: 'F6' }],
  [TL.s3 + 2.0, 'ligne 4', 'blip', { pitch: 'G6' }],
  [TL.s3 + 2.5, 'ligne 5', 'blip', { pitch: 'A6' }],
  [TL.s4 + 1.4, 'cercle', 'blip', { pitch: 'A5' }],
  [TL.s4 + 2.0, '15', 'impact'],
  [TL.s5 + 0.5, 'validé', 'pop', { pitch: 'A5' }],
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




function bgNight(ctx, u) {
  fill(ctx, C.night);
  const g = ctx.createRadialGradient(760, 700, 0, 760, 700, 1100); g.addColorStop(0, 'rgba(214,169,106,0.20)'); g.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
}
function img(ctx, im, cx, cy, w, rot, a = 1, k = 1) {
  if (!im) return; const h = w * im.height / im.width;
  ctx.save(); ctx.globalAlpha = a; ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(k, k);
  shadow(ctx, 70, 30, 0.45); box(ctx, -w / 2, -h / 2, w, h, 26, '#000'); noShadow(ctx);
  rrect(ctx, -w / 2, -h / 2, w, h, 26); ctx.clip();
  ctx.drawImage(im, -w / 2, -h / 2, w, h); ctx.restore(); return h;
}
function accent(ctx, str, y, size, color, u, u0, st = 0.025) {
  const f = font(size, 400, A), L = layout(ctx, str, f, -2);
  L.glyphs.forEach((g, j) => { const k = springU(u, u0 + j * st, SPRING.bouncy); if (k <= 0.001) return; glyph(ctx, g.ch, X0 + g.cx, y + (1 - k) * 110, f, color, clamp(k, 0, 1.3), clamp(k, 0, 1.3)); });
}
function snow(ctx, u, a) {
  ctx.save(); ctx.fillStyle = C.white;
  for (let i = 0; i < 46; i++) { const x = (i * 197.3) % W + 26 * Math.sin(u * 0.7 + i), y = (i * 331.7 + u * (34 + (i % 5) * 13)) % 1500; if (y > 220 && y < 510) continue; ctx.globalAlpha = a * (0.25 + (i % 4) * 0.16); ctx.beginPath(); ctx.arc(x, y, 3 + (i % 3) * 2, 0, M.TAU); ctx.fill(); }
  ctx.restore();
}

// ---------------------------------------------------------------- S1 : porte fermée (u 0..s2)
function sHook(ctx, u) {
  fill(ctx, '#171421');
  ctx.save(); M.zoomAbout(ctx, 1 + 0.07 * prog(u, 0, TL.s2), 540, 900);
  // la porte vitrée, lumière chaude à l'intérieur
  const rattle = 5 * Math.sin(u * 26) * (bump(u, 1.0, 0.5) + bump(u, 1.5, 0.5) + 0.8 * bump(u, 3.0, 0.5));
  ctx.save(); ctx.translate(rattle, 0);
  box(ctx, 120, 560, 840, 1500, 18, '#2f5247');
  const g = ctx.createLinearGradient(0, 620, 0, 1900); g.addColorStop(0, '#7a552d'); g.addColorStop(0.5, '#4a321f'); g.addColorStop(1, '#241a14');
  rrect(ctx, 190, 630, 700, 1300, 10); ctx.fillStyle = g; ctx.fill();
  ctx.save(); rrect(ctx, 190, 630, 700, 1300, 10); ctx.clip();
  ctx.fillStyle = 'rgba(30,20,14,0.55)'; ctx.fillRect(190, 1180, 700, 26); ctx.fillRect(190, 1480, 700, 26);       // étagères
  [[240, 120], [380, 90], [500, 140], [660, 100], [780, 130]].forEach(([x, h]) => ctx.fillRect(x, 1180 - h, 74, h));
  ctx.fillStyle = 'rgba(255,255,255,0.07)'; ctx.beginPath(); ctx.moveTo(250, 630); ctx.lineTo(420, 630); ctx.lineTo(190, 1200); ctx.lineTo(190, 860); ctx.fill();
  ctx.beginPath(); ctx.moveTo(600, 630); ctx.lineTo(660, 630); ctx.lineTo(300, 1900); ctx.lineTo(230, 1900); ctx.fill();
  ctx.restore();
  box(ctx, 905, 1130, 30, 210, 15, '#d9b77c'); box(ctx, 911, 1136, 8, 198, 4, '#f3dcae');                            // poignée
  ctx.restore();
  // l'écriteau, suspendu, qui balance
  ctx.save(); ctx.translate(540 + rattle, 700); ctx.rotate(0.075 * Math.sin(u * 2.4 + 0.5) + rattle * 0.004);
  ctx.strokeStyle = '#e9dcc0'; ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(-230, 170); ctx.lineTo(0, 0); ctx.lineTo(230, 170); ctx.stroke();
  ctx.beginPath(); ctx.arc(0, 0, 15, 0, M.TAU); ctx.fillStyle = '#d9b77c'; ctx.fill();
  shadow(ctx, 50, 26, 0.5); box(ctx, -300, 160, 600, 270, 26, C.white); noShadow(ctx);
  rrect(ctx, -280, 180, 560, 230, 16); ctx.strokeStyle = C.red; ctx.lineWidth = 7; ctx.stroke();
  text(ctx, 'FERMÉ', 0, 346, font(148, 900, D), C.red, 'center', -2);
  ctx.restore();
  ctx.restore();
  const sh = ctx.createLinearGradient(0, 0, 0, 640); sh.addColorStop(0, '#171421'); sh.addColorStop(0.8, 'rgba(23,20,33,0.94)'); sh.addColorStop(1, 'rgba(23,20,33,0)');
  ctx.fillStyle = sh; ctx.fillRect(0, 0, W, 640);
  snow(ctx, u, 0.9);
  springLine(ctx, 'Vos clients savent', X0 - 4, 330, font(98, 900, D), C.white, u, -2.5, { track: -4, drop: 140, cfg: SPRING.snappy });
  accent(ctx, 'que vous fermez ?', 460, 112, C.gold, u, -2.2, 0.02);
  honest(ctx, W - X0 + 10, 560, 1);
}

// ---------------------------------------------------------------- S2 : le calendrier, 25 fermé (u s2..s3)
function leaf(ctx, n, day) {
  box(ctx, -300, 0, 600, 640, 28, C.white);
  ctx.save(); rrect(ctx, -300, 0, 600, 640, 28); ctx.clip(); ctx.fillStyle = C.red; ctx.fillRect(-300, 0, 600, 140); ctx.restore();
  text(ctx, 'DÉCEMBRE', 0, 96, font(60, 900, D), C.white, 'center', 6);
  text(ctx, n, 0, 440, font(330, 900, D), C.ink, 'center', -14);
  text(ctx, day, 0, 545, font(58, 700, D), C.ink2, 'center');
}
function sDay(ctx, u) {
  fill(ctx, C.gold);
  ctx.save(); M.zoomAbout(ctx, 1 + 0.06 * prog(u, TL.s2, TL.s3), 540, 900);
  springLine(ctx, 'Fermé le 25 ?', X0 - 4, 330, font(126, 900, D), C.ink, u, TL.s2 + 0.1, { track: -5, drop: 110, cfg: SPRING.snappy });
  accent(ctx, 'Dites-le avant.', 470, 118, C.white, u, TL.s2 + 2.3);
  ctx.save(); ctx.translate(540, 660); ctx.rotate(0.02 * Math.sin(u * 1.8));
  shadow(ctx, 60, 30, 0.3); box(ctx, -292, 24, 584, 640, 28, '#e4d9c4'); noShadow(ctx);
  leaf(ctx, '25', 'vendredi');
  const s = prog(u, TL.s2 + 2.0 - 0.22, TL.s2 + 2.0);
  if (s > 0) {                                                                       // tampon
    const k = lerp(2.4, 1, E.inCubic(s)) + 0.05 * bump(u, TL.s2 + 2.05, 0.4);
    ctx.save(); ctx.globalAlpha = clamp(s * 1.5) * 0.94; ctx.translate(30, 560); ctx.rotate(-0.13); ctx.scale(k * 0.86, k * 0.86);
    box(ctx, -270, -94, 540, 188, 22, 'rgba(255,253,248,1)'); rrect(ctx, -270, -94, 540, 188, 22); ctx.strokeStyle = C.red; ctx.lineWidth = 14; ctx.stroke();
    text(ctx, 'FERMÉ', 0, 50, font(140, 900, D), C.red, 'center', 0); ctx.restore();
  }
  const p = E.inCubic(prog(u, TL.s2 + 0.7, TL.s2 + 1.6));                              // la page du 24 s'arrache
  if (p < 1) { ctx.save(); ctx.translate(p * 760, -p * 260 + p * p * 500); ctx.rotate(p * 0.9); shadow(ctx, 40 * p, 20 * p, 0.3); leaf(ctx, '24', 'jeudi'); noShadow(ctx); ctx.restore(); }
  ctx.restore(); ctx.restore();
}

// ---------------------------------------------------------------- S3 : le visuel d'horaires (u s3..s4)
const ROWS = [['Jeudi 24', '9 h - 17 h'], ['Vendredi 25', 'Fermé'], ['Samedi 26', '9 h - 19 h'], ['Jeudi 31', '9 h - 17 h'], ['Vendredi 1er', 'Fermé']];
function hoursCard(ctx, u, x, y) {
  const w = 780, h = 800;
  shadow(ctx, 80, 34, 0.35); box(ctx, x, y, w, h, 34, '#17382f'); noShadow(ctx);
  ctx.save(); rrect(ctx, x, y, w, h, 34); ctx.clip();
  const g = ctx.createRadialGradient(x + 640, y + 60, 0, x + 640, y + 60, 620); g.addColorStop(0, 'rgba(214,169,106,0.34)'); g.addColorStop(1, 'rgba(214,169,106,0)'); ctx.fillStyle = g; ctx.fillRect(x, y, w, h);
  ctx.restore();
  text(ctx, 'Nos horaires', x + 52, y + 104, font(66, 900, D), C.white, 'left', -2);
  text(ctx, 'de fêtes', x + 52, y + 182, font(78, 400, A), C.gold);
  ROWS.forEach((r, i) => {
    const q = springU(u, TL.s3 + 0.5 + i * 0.5, SPRING.bouncy); if (q <= 0.001) return;
    const ry = y + 228 + i * 108, closed = r[1] === 'Fermé';
    ctx.save(); ctx.globalAlpha = clamp(q * 1.5); ctx.translate((1 - q) * 160, 0);
    box(ctx, x + 36, ry, w - 72, 94, 20, closed ? C.red : 'rgba(255,253,248,0.12)');
    text(ctx, r[0], x + 64, ry + 63, font(44, 700, D), C.white);
    text(ctx, r[1], x + w - 64, ry + 63, font(44, 900, D), closed ? C.white : C.gold, 'right');
    ctx.restore();
  });
}
function sHours(ctx, u) {
  fill(ctx, C.paper);
  ctx.save(); M.zoomAbout(ctx, 1 + 0.06 * prog(u, TL.s3, TL.s4), 540, 900);
  springLine(ctx, "Un visuel d’horaires,", X0 - 2, 310, font(88, 900, D), C.ink, u, TL.s3 + 0.1, { track: -4, drop: 110, cfg: SPRING.snappy });
  accent(ctx, "et c’est clair.", 425, 108, C.gold2, u, TL.s3 + 2.7);
  const k = springU(u, TL.s3 + 0.1, SPRING.snappy);
  hoursCard(ctx, u, 150, 530 + (1 - k) * 900);
  ctx.restore();
  honest(ctx, W - X0 + 10, 470, clamp(k * 1.4));
}

// ---------------------------------------------------------------- S4 : le prix, vraie capture du site (u s4..end)
const TAB = [0, 0, 2381, 568], TABZ = [0, 192, 795, 190];      // grille « Les autres créations » / zoom sur « Visuel réseaux sociaux 15 € »
function sPrice(ctx, u, IMG) {
  ctx.save(); M.zoomAbout(ctx, 1 + 0.05 * prog(u, TL.s4, TL.end) + 0.012 * Math.sin(u * 3.2), 540, 900);
  fill(ctx, C.paper);
  kicker(ctx, 'TARIF AFFICHÉ SUR LE SITE', 280, C.gold2, clamp(springU(u, TL.s4 + 0.1, SPRING.gentle) * 1.4));
  springLine(ctx, 'Un visuel', X0 - 2, 420, font(120, 900, D), C.ink, u, TL.s4 + 0.2, { track: -4, drop: 110, cfg: SPRING.snappy });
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
    const sx = w / src[2], cx = x + (710 - src[0]) * sx, cy = y + (270 - src[1]) * sx;
    ctx.save(); ctx.strokeStyle = C.red; ctx.lineWidth = 9; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.ellipse(cx, cy, 74 * sx, 46 * sx, -0.03, -2.4, -2.4 + p * M.TAU * 1.04); ctx.stroke(); ctx.restore();
  }
  springLine(ctx, '15 €', X0 - 4, 1060, font(230, 900, D), C.olive, u, TL.s4 + 2.0, { stagger: 0.06, drop: 180, track: -10, cfg: SPRING.wobbly });
  const kc = springU(u, TL.s4 + 2.0, SPRING.bouncy);                       // le visuel vendu, en petit, à côté du prix
  if (kc > 0.001) { ctx.save(); ctx.translate(775 + (1 - kc) * 500, 955); ctx.rotate(0.05 + 0.012 * Math.sin(u * 2)); ctx.scale(0.36, 0.36); hoursCard(ctx, 99, -390, -400); ctx.restore(); honest(ctx, W - X0 + 10, 742, clamp(kc * 1.4)); }
  const k3 = springU(u, TL.s4 + 3.0, SPRING.gentle), k4 = springU(u, TL.s5 + 0.2, SPRING.bouncy);
  ctx.save(); ctx.globalAlpha = clamp(k3 * 1.4); text(ctx, 'Post ou story, pour vos réseaux.', X0, 1165 - (1 - k3) * 40, font(48, 800, D), C.ink); ctx.restore();
  ctx.save(); ctx.globalAlpha = clamp(k4 * 1.4); ctx.translate((1 - k4) * -300, 0);
  box(ctx, X0, 1205, 800, 112, 56, C.green); check(ctx, X0 + 58, 1261, 38, prog(u, TL.s5 + 0.5, TL.s5 + 1.5), C.white, C.green);
  text(ctx, 'Vous validez avant de payer', X0 + 118, 1277, font(46, 800, D), C.white); ctx.restore();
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
  text(ctx, 'Commentez HORAIRES', X0, 750 - (1 - t1) * 40, font(80, 400, A), C.gold);
  text(ctx, 'Visuel réseaux 15 € · validé avant paiement', X0, 840 - (1 - t1) * 30, font(42, 600, D), C.white);
  text(ctx, 'Graphiste à Sarrians · Vaucluse', X0, 905 - (1 - t1) * 30, font(36, 500, D), C.muted);
  ctx.restore();
  const br = 1 + 0.035 * bump(u, T + 2, 0.6) + 0.03 * bump(u, T + 4, 0.6);
  ctx.save(); ctx.translate(PILL.x + PILL.w / 2, PILL.y + PILL.h / 2); ctx.scale(br, br); ctx.translate(-(PILL.x + PILL.w / 2), -(PILL.y + PILL.h / 2));
  box(ctx, PILL.x, PILL.y, PILL.w, PILL.h, PILL.h / 2, C.gold);
  ctx.globalAlpha = clamp(springU(u, T + 0.2, SPRING.gentle) * 1.5);
  text(ctx, 'Écrivez-moi en privé', PILL.x + 60, PILL.y + PILL.h / 2 + 20, font(58, 800, D), C.ink);
  arrowNE(ctx, PILL.x + PILL.w - 100, PILL.y + PILL.h / 2 - 21, 40, C.ink, 7);
  ctx.restore();
  ctx.save(); ctx.globalAlpha = clamp(springU(u, T + 1.0, SPRING.gentle) * 1.4);
  text(ctx, 'Devis gratuit, sans engagement', W / 2, 1300, font(40, 600, D), C.muted, 'center'); ctx.restore();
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
  images: { tab: 'assets/shots/live_creations.png' },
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
  if (u < TL.s3) { slide(ctx, springU(u, TL.s2, SPRING.snappy), () => sHook(ctx, TL.s2 - 0.05, IMG), () => sDay(ctx, u, IMG), 'v'); return; }
  if (u < TL.s4) { slide(ctx, springU(u, TL.s3, SPRING.snappy), () => sDay(ctx, TL.s3 - 0.05, IMG), () => sHours(ctx, u, IMG), 'h'); return; }
  if (u < eb) { slide(ctx, springU(u, TL.s4, SPRING.snappy), () => sHours(ctx, TL.s4 - 0.05, IMG), () => sPrice(ctx, u, IMG), 'h'); return; }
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
