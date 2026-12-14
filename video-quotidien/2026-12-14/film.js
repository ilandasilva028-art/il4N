// IL4N — Vidéo du 14/12 « Horaires de fêtes ». Fonction pure du temps : window.seek(t) peint l'image t.
// Temps en beats (u), 128 bpm, 28 beats (13,1 s).
import * as M from './lib/motion.js';
import { SUBS } from './subs.js';

const { W, H, E, prog, lerp, clamp, springU, SPRING, wobble, font, layout, glyph, text, fill, cover, crop, rrect, shake, mix, bump } = M;

const C = { night: '#111018', night2: '#1b1825', paper: '#f4f0e8', white: '#fffdf8', ink: '#17131d', gold: '#d6a96a', gold2: '#9a663e', muted: '#a49eaa', ink2: '#6d6870' };
const D = 'Display', A = 'Accent';
const X0 = 76;

const HITS = [
  [0, 'Votre client', 'impact'],
  [1.2, 'vos horaires', 'pop', { pitch: 'D6' }],
  [4.3, 'résultat', 'pop', { pitch: 'A5' }],
  [5.5, 'rien', 'whoosh', { len: 0.3, from: 400, to: 1800 }],
  [6.8, 'croix', 'boing', { pitch: 'D5', to: 'A4' }],
  [10.4, 'tap', 'click'],
  [11.2, 'coche', 'blip', { pitch: 'A5' }],
  [13.0, 'whip', 'whoosh', { len: 0.4, from: 2400, to: 500 }],
  [13.5, 'carte prix', 'thud'],
  [16.4, 'cercle', 'blip', { pitch: 'A5' }],
  [20.4, 'validez', 'pop', { pitch: 'D6' }],
  [24.5, 'volet', 'whoosh', { len: 0.3, from: 400, to: 1800 }],
  [25.4, 'carte de fin', 'impact'],
  [26.0, 'logo', 'bell', { pitch: 'D6' }],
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

// ---------------------------------------------------------------- téléphone (exemple fictif)
const PH = { x: 170, y: 760, w: 740, h: 590 };      // visible jusqu'à 1350 (zone de sécurité)
function fit(ctx, str, size, weight, fam, maxW, track = 0) { let s = size; for (; s > 40; s -= 4) { ctx.font = font(s, weight, fam); if (ctx.measureText(str).width + track * str.length <= maxW) break; } return font(s, weight, fam); }
const QUERY = 'boulangerie des halles horaires';
function resultCard(ctx, x, y, w, name, sub, chipText, chipBg, chipFg, a = 1, dim = 0) {
  ctx.save(); ctx.globalAlpha = a;
  box(ctx, x, y, w, 188, 24, '#ffffff'); ctx.strokeStyle = '#e6e0d4'; ctx.lineWidth = 2; rrect(ctx, x, y, w, 188, 24); ctx.stroke();
  text(ctx, name, x + 28, y + 56, font(40, 800, D), dim ? '#9a949f' : C.ink);
  text(ctx, sub, x + 28, y + 100, font(28, 500, D), '#8a848f');
  ctx.font = font(28, 800, D); const cw = ctx.measureText(chipText).width + 44;
  box(ctx, x + 28, y + 122, cw, 48, 24, chipBg); text(ctx, chipText, x + 50, y + 156, font(28, 800, D), chipFg);
  ctx.restore();
}
function phone(ctx, u) {
  const { x, y, w, h } = PH;
  const k = springU(u, 0.2, SPRING.snappy);
  const oy = (1 - k) * 700;
  ctx.save(); ctx.translate(0, oy);
  shadow(ctx, 80, 30, 0.55); box(ctx, x - 16, y - 16, w + 32, h + 30, 70, '#2a2733'); noShadow(ctx);
  ctx.save(); rrect(ctx, x, y, w, h + 14, 56); ctx.clip();
  fill(ctx, '#f6f2ea'); ctx.fillStyle = '#f6f2ea'; ctx.fillRect(x, y, w, h + 14);
  // barre de recherche + frappe
  box(ctx, x + 32, y + 50, w - 64, 84, 42, '#ffffff'); ctx.strokeStyle = '#e1dacd'; ctx.lineWidth = 2; rrect(ctx, x + 32, y + 50, w - 64, 84, 42); ctx.stroke();
  ctx.beginPath(); ctx.arc(x + 82, y + 90, 14, 0, M.TAU); ctx.lineWidth = 5; ctx.strokeStyle = '#8a848f'; ctx.stroke();
  ctx.beginPath(); ctx.moveTo(x + 92, y + 100); ctx.lineTo(x + 104, y + 112); ctx.stroke();
  const n = Math.floor(prog(u, 0.9, 3.9) * QUERY.length);
  const typed = QUERY.slice(0, n) + ((n < QUERY.length && Math.floor(u * 3) % 2 === 0) ? '|' : '');
  text(ctx, typed, x + 126, y + 104, font(34, 600, D), C.ink);
  // résultats
  const sc = E.inOutCubic(prog(u, 10.2, 11.1));                       // le 2e résultat monte à la place du 1er
  const a1 = E.outCubic(prog(u, 4.3, 5.0));
  resultCard(ctx, x + 32, y + 168 - sc * 70, w - 64, 'Boulangerie des Halles', 'Boulangerie · près de vous', 'Horaires : non renseignés', '#fde4dc', '#b3331b', a1 * (1 - 0.55 * sc), sc);
  const a2 = E.outCubic(prog(u, 5.4, 6.0));
  resultCard(ctx, x + 32, y + 168 + 208 - sc * 70, w - 64, 'Boulangerie Aubert', 'Boulangerie · près de vous', 'Ouvert · 24 déc. 7 h – 19 h', '#dcefe0', '#1f6b3a', a2);
  // « Aucun horaire trouvé » : coche et croix
  const pk = prog(u, 6.8, 7.6);
  if (pk > 0) {                                                       // la croix sur le 1er résultat
    const cx = x + w - 90, cy = y + 168 + 40 - sc * 70, s = E.outBack(clamp(pk * 1.6), 2.2) * 26;
    ctx.save(); ctx.globalAlpha = 1 - 0.55 * sc; ctx.strokeStyle = '#b3331b'; ctx.lineWidth = 9; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(cx - s, cy - s); ctx.lineTo(cx + s, cy + s); ctx.moveTo(cx + s, cy - s); ctx.lineTo(cx - s, cy + s); ctx.stroke(); ctx.restore();
  }
  // le doigt : appui sur le 2e résultat
  const tp = prog(u, 10.4, 11.2);
  if (tp > 0 && tp < 1) { ctx.save(); ctx.globalAlpha = 0.5 * (1 - tp); ctx.beginPath(); ctx.arc(x + w * 0.55, y + 168 + 208 + 94 - 70 * sc, 20 + 80 * tp, 0, M.TAU); ctx.fillStyle = C.gold2; ctx.fill(); ctx.restore(); }
  const ck = prog(u, 11.2, 12.0);
  if (ck > 0) check(ctx, x + w - 90, y + 168 + 208 + 40 - 70 * sc, 34, ck, '#1f6b3a', '#fff');
  ctx.restore(); ctx.restore();
}

// ---------------------------------------------------------------- S1-S3 : la recherche (u 0..12.5)
function sSearch(ctx, u) {
  ctx.save(); M.zoomAbout(ctx, 1 + 0.055 * prog(u, 0, 13.4), 540, 1050);       // poussée lente continue : jamais d'image immobile
  fill(ctx, C.night); halo(ctx, 800, 560, 760, 0.14);
  kicker(ctx, 'POV · LE 24 DÉCEMBRE', 250, C.gold, E.outCubic(prog(u, -0.2, 0.7)));
  // texte 1
  const o1 = E.inCubic(prog(u, 5.3, 5.8));
  if (o1 < 1) {
    ctx.save(); ctx.globalAlpha = 1 - o1; ctx.translate(0, -o1 * 60);
    ctx.font = font(100, 900, D); springLine(ctx, 'Votre client', X0 - 2, 390, font(112, 900, D), C.white, u, -0.25, { track: -4, drop: 150 });
    springLine(ctx, 'cherche', X0 - 2, 505, font(112, 900, D), C.white, u, 0.3, { track: -4, drop: 150 });
    const f2 = font(120, 400, A), L2 = layout(ctx, 'vos horaires ?', f2, -2);
    L2.glyphs.forEach((g, j) => { const k = springU(u, 1.0 + j * 0.035, SPRING.bouncy); if (k <= 0.001) return; glyph(ctx, g.ch, X0 + g.cx, 640 + (1 - k) * 140, f2, C.gold, clamp(k, 0, 1.3), clamp(k, 0, 1.3)); });
    ctx.restore();
  }
  // texte 2 : « Et il ne trouve rien. »
  const o2 = E.inCubic(prog(u, 8.3, 8.8));
  if (u > 5.4 && o2 < 1) {
    ctx.save(); ctx.globalAlpha = 1 - o2; ctx.translate(0, -o2 * 60);
    springLine(ctx, 'Et il ne', X0 - 2, 430, font(130, 900, D), C.white, u, 5.55, { track: -4, drop: 120, cfg: SPRING.snappy });
    const f2 = font(140, 400, A), L = layout(ctx, 'trouve rien.', f2, -2);
    L.glyphs.forEach((g, j) => { const k = springU(u, 6.2 + j * 0.03, SPRING.wobbly); if (k <= 0.001) return; const sq = 0.08 * wobble(u - 7, 2.4, 4); glyph(ctx, g.ch, X0 + g.cx, 590 + (1 - k) * 130, f2, '#ff8a6d', clamp(k) * (1 + sq), clamp(k) * (1 - sq)); });
    ctx.restore();
  }
  // texte 3 : « Alors il va chez le voisin. »
  if (u > 8.4) {
    springLine(ctx, 'Alors il file', X0 - 2, 430, font(120, 900, D), C.white, u, 8.55, { track: -4, drop: 100, cfg: SPRING.snappy });
    const f2 = font(128, 400, A), L = layout(ctx, 'chez le voisin.', f2, -2);
    L.glyphs.forEach((g, j) => { const k = springU(u, 10.0 + j * 0.03, SPRING.bouncy); if (k <= 0.001) return; glyph(ctx, g.ch, X0 + g.cx, 590 + (1 - k) * 120, f2, C.gold, clamp(k, 0, 1.3), clamp(k, 0, 1.3)); });
  }
  phone(ctx, u);
  honest(ctx, W - X0 + 10, 664, clamp(springU(u, 0.9, SPRING.gentle) * 1.4));
  ctx.restore();
}

// ---------------------------------------------------------------- S4 le prix, vraie capture du site (u 12.5..19.5)
const CAP = [0, 30, 1030, 760];            // haut de la carte : titre + prix + « Offre de Noël −10 % »
function sPrice(ctx, u, IMG) {
  ctx.save(); M.zoomAbout(ctx, 1 + 0.05 * prog(u, 13.4, 24.9) + 0.012 * Math.sin(u * 3.2), 540, 900);   // dérive lente : jamais d'image immobile
  fill(ctx, C.paper);
  kicker(ctx, 'TARIF AFFICHÉ SUR LE SITE', 280, C.gold2, clamp(springU(u, 13.5, SPRING.gentle) * 1.4));
  springLine(ctx, 'Votre site', X0 - 2, 420, font(120, 900, D), C.ink, u, 13.6, { track: -4, drop: 110, cfg: SPRING.snappy });
  const k = springU(u, 13.65, SPRING.bouncy);
  const w = W - 2 * X0 + 20, h = w * CAP[3] / CAP[2];
  const x = X0 - 10, y = 500 + (1 - k) * 800;
  ctx.save(); ctx.globalAlpha = clamp(k * 2);
  shadow(ctx, 70, 26, 0.22); box(ctx, x, y, w, h, 34, C.night); noShadow(ctx);
  const z = E.inOutCubic(prog(u, 15.2, 16.4));                       // zoom sur le prix, puis cercle
  const ZW = 560, ZH = ZW * CAP[3] / CAP[2], ZX = 40, ZY = 440;
  const src = [lerp(CAP[0], ZX, z), lerp(CAP[1], ZY, z), lerp(CAP[2], ZW, z), lerp(CAP[3], ZH, z)];
  if (IMG.card) { ctx.save(); rrect(ctx, x, y, w, h, 34); ctx.clip(); crop(ctx, IMG.card, src, x, y, w, h); ctx.restore(); }
  ctx.restore();
  const p = E.inOutCubic(prog(u, 16.3, 17.0));
  if (p > 0) {
    const sx = w / src[2], cx = x + (365 - src[0]) * sx, cy = y + (600 - src[1]) * sx, rx = 215 * sx, ry = 82 * sx;
    ctx.save(); ctx.strokeStyle = C.gold; ctx.lineWidth = 9; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.ellipse(cx, cy, rx, ry, -0.05, -2.4, -2.4 + p * M.TAU * 1.04); ctx.stroke(); ctx.restore();
  }
  const k2 = springU(u, 20.4, SPRING.gentle);
  ctx.save(); ctx.globalAlpha = clamp(k2 * 1.4);
  text(ctx, 'Vous validez avant de payer.', X0, 1262 - (1 - k2) * 40, font(54, 800, D), C.ink);
  text(ctx, 'Offre de Noël −10 % · jusqu’au 31 décembre', X0, 1325 - (1 - k2) * 30, font(36, 600, D), C.ink2);
  ctx.restore();
  ctx.restore();
}

// ---------------------------------------------------------------- S5 carte de fin (u 19.5..27)
const PILL = { x: X0, y: 1150, w: W - 2 * X0, h: 140 };
function sEnd(ctx, u) {
  fill(ctx, C.night); halo(ctx, 800, 560, 760, 0.16);
  const T = 25.4;
  const L = springLine(ctx, 'il4n', X0 - 6, 600, font(170, 900, D), C.white, u, T, { stagger: 0.06, drop: 140, track: -8 });
  const kd = springU(u, T + 0.5, SPRING.wobbly);
  if (kd > 0) { ctx.beginPath(); ctx.arc(X0 - 6 + L.width + 26, 588, 17 * kd, 0, M.TAU); ctx.fillStyle = C.gold; ctx.fill(); }
  const t1 = springU(u, T + 0.7, SPRING.gentle);
  ctx.save(); ctx.globalAlpha = clamp(t1 * 1.4);
  text(ctx, 'Pour qu’on vous trouve.', X0, 790 - (1 - t1) * 40, font(80, 400, A), C.gold);
  text(ctx, 'Site 261 € · vous validez avant', X0, 880 - (1 - t1) * 30, font(42, 600, D), C.white);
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
  images: { card: 'assets/shots/live_site_card.png' },
  hits: HITS,
  draw(ctx, u, t, IMG) { drawScene(ctx, u, t, IMG); subtitles(ctx, t); },
});
function drawScene(ctx, u, t, IMG) {
  if (u < 13.4) { sSearch(ctx, u); return; }
  if (u < 24.9) {
    const k = springU(u, 13.4, SPRING.snappy);
    if (k < 0.995) { ctx.save(); ctx.translate(-k * W, 0); sSearch(ctx, Math.min(u, 13.3)); ctx.restore(); }
    ctx.save(); ctx.translate((1 - Math.min(1, k)) * W, 0); sPrice(ctx, u, IMG); ctx.restore();
    return;
  }
  const m = E.inOutCubic(prog(u, 24.9, 25.4));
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
