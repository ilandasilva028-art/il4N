// Un site pour un paysagiste : un vrai site filmé sur un vrai décor. Un geste : faire défiler, et le jardin pousse, à l'écran ET derrière l'ordinateur.
import { THREE, W, H, E, alea, rrect, prog, lerp, clamp, bump, font, text, TAU, M } from './lib/kit.js';
import { SUBS } from './subs.js';
import { V, MOTS } from './voix.js';
const T = V.map((v) => v[0]), BL = '#ffffff', LAV = '#e4d9ff', dit = (m, d, a = 0) => MOTS.find(([w, t]) => w.startsWith(m) && t >= a)?.[1] ?? d;
const REG = dit('regardez', T[0] + 0.7) - 0.05, DEF = T[1] - 0.1, JAR = dit('jardin', T[1] + 1.2) - 0.1, POU = dit('pousse', T[1] + 1.6) - 0.08, AVA = T[2] - 0.12, TOUT = dit('tout', T[2] + 1) - 0.05, DEV = T[3] - 0.12, TROIS = dit('trois', T[3] + 0.7) - 0.05, MEM = dit('même', T[3] + 1.7) - 0.05, FIN = T[4] - 0.12, CTA = dit('envoyez', T[4] + 1) - 0.05;
const COIN = window.COINS ?? [[0.02957, 0.3785], [0.97043, 0.3785], [0.91106, 0.64238], [0.08894, 0.64238]], IM = {}, cache = new Map(), z3 = (i) => String(clamp(Math.round(i), 0, 999)).padStart(3, '0');
const charge = (n) => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => no(new Error('image ' + n)); i.src = n; });
// ---- défilement du site : position dans l'accueil (0..159) selon la voix
const defile = (t) => t < AVA ? 5 * prog(t, 0, DEF) + 71 * E.inOutCubic(prog(t, DEF + 0.1, POU + 0.45)) : 0;
const site = (t) => { if (t < AVA) return 'h' + z3(defile(t)); if (t < DEV + 0.45) { const q = prog(t, AVA + 0.1, AVA + 0.62); if (q < 1) return 'd' + z3(29 * q); const g = prog(t, AVA + 0.62, DEV - 0.1); return 'g' + z3(60 * (g < 0.42 ? 0.5 + 0.5 * E.inOutSine(g / 0.42) - 0 : 1 - E.inOutSine((g - 0.42) / 0.58))); } return 'h' + z3(80 + 79 * E.inOutCubic(prog(t, FIN + 0.05, FIN + 1.25))); };
const mobile = (t) => t < DEV + 0.5 ? 'm' + z3(19 * E.inOutSine(prog(t, DEV - 0.1, DEV + 0.5))) : t < TROIS + 0.42 ? 'q0' : t < TROIS + 0.6 ? 'q0b' : t < TROIS + 1.0 ? 'q1' : t < TROIS + 1.18 ? 'q1b' : t < MEM + 0.75 ? 'q2' : 'q3';
const besoin = (t) => { const l = []; if (t < DEV + 0.4 || t > FIN - 0.1) l.push(site(t)); if (t > DEV - 0.1 && t < FIN + 0.4) l.push(mobile(t)); return l; };
let R3, sc3, ca3, qu, tx;
function homographie(s, d) { // 4 coins source (0..1) vers 4 coins image
  const A = [], b = []; s.forEach(([x, y], i) => { const [u, v] = d[i]; A.push([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.push(u); A.push([0, 0, 0, x, y, 1, -v * x, -v * y]); b.push(v); });
  for (let i = 0; i < 8; i++) { let p = i; for (let k = i + 1; k < 8; k++) if (Math.abs(A[k][i]) > Math.abs(A[p][i])) p = k; [A[i], A[p]] = [A[p], A[i]]; [b[i], b[p]] = [b[p], b[i]]; for (let k = 0; k < 8; k++) if (k !== i) { const f = A[k][i] / A[i][i]; for (let j = i; j < 8; j++) A[k][j] -= f * A[i][j]; b[k] -= f * b[i]; } }
  const h = b.map((v, i) => v / A[i][i]); return [...h, 1];
}
function ecran(ctx, im, pts, eclat = 1) { // pose l'image du site sur les 4 coins de l'écran, perspective exacte
  if (!im) return; tx.image = im; tx.needsUpdate = true; const h = homographie([[0, 0], [1, 0], [1, 1], [0, 1]], pts.map(([x, y]) => [(x / W) * 2 - 1, 1 - (y / H) * 2])); qu.material.uniforms.h.value.set(...h); qu.material.uniforms.e.value = eclat; R3.render(sc3, ca3); ctx.drawImage(R3.domElement, 0, 0, W, H);
}
// ---- l'ordinateur sur la table ; k1 = le jardin a poussé, k2 = le soir est tombé
function ordi(ctx, t, { z, x, y, r = 0, k1, k2 }) {
  const C = Math.cos(r), S = Math.sin(r), P = ([a, b]) => { const X = (a * W - x) * z, Y = (b * H - y) * z; return [W / 2 + X * C - Y * S, 880 + X * S + Y * C]; };
  const fond = (i, c = ctx) => { c.save(); c.translate(W / 2, 880); c.rotate(r); c.scale(z, z); c.translate(-x, -y); c.drawImage(i, 0, 0, W, H); c.restore(); };
  if (k1 < 1) fond(IM.avant); if (k1 > 0) { if (k1 < 1) { const [c, g] = IM.t; g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'source-over'; g.clearRect(0, 0, W, H); fond(IM.apres, g); g.globalCompositeOperation = 'destination-in'; const m = g.createLinearGradient(0, H, 0, 0), a = k1 * 1.3 - 0.3; m.addColorStop(clamp(a), '#000'); m.addColorStop(clamp(a + 0.3), 'rgba(0,0,0,0)'); g.fillStyle = m; g.fillRect(0, 0, W, H); ctx.drawImage(c, 0, 0); } else fond(IM.apres); }
  if (k2 > 0) { ctx.globalAlpha = k2; fond(IM.soir); ctx.globalAlpha = 1; }
  ecran(ctx, cache.get(site(t)), COIN.map(P), lerp(0.98, 1.02, k2)); const q = COIN.map(P); ctx.save(); ctx.beginPath(); q.forEach(([a, b], i) => (i ? ctx.lineTo(a, b) : ctx.moveTo(a, b))); ctx.closePath(); ctx.clip(); const g = ctx.createLinearGradient(q[0][0] + 220 * Math.sin(t * 0.5), q[0][1], q[2][0], q[2][1]); g.addColorStop(0, 'rgba(255,255,255,.10)'); g.addColorStop(0.32, 'rgba(255,255,255,.03)'); g.addColorStop(0.33, 'rgba(255,255,255,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore();
}
const PW = W / 0.19; // pixels par mètre sur la table, vue de dessus
function tel(ctx, t) {
  const u = t - DEV, z = 1.16 + 0.018 * u + 0.03 * E.outCubic(prog(t, TROIS, TROIS + 0.6)), r = -0.07 + 0.036 * u; ctx.save(); ctx.translate(W / 2, 965 + 130 * (1 - E.outCubic(prog(t, DEV, DEV + 0.55)))); ctx.rotate(r); ctx.scale(z, z); ctx.drawImage(IM.tel, -W / 2, -H / 2, W, H);
  const w = 0.0692 * PW, h = 0.1472 * PW, im = cache.get(mobile(t)); ctx.save(); rrect(ctx, -w / 2, -h / 2, w, h, 0.0098 * PW); ctx.clip(); if (im) ctx.drawImage(im, -w / 2, -h / 2, w, h); ctx.fillStyle = 'rgba(8,10,12,.95)'; rrect(ctx, -w * 0.14, -h / 2 + h * 0.012, w * 0.28, h * 0.022, h * 0.011); ctx.fill(); const g = ctx.createLinearGradient(-w / 2, -h / 2, w / 2, h / 2); g.addColorStop(0, 'rgba(255,240,210,.14)'); g.addColorStop(0.3, 'rgba(255,255,255,0)'); ctx.fillStyle = g; ctx.fillRect(-w / 2, -h / 2, w, h);
  // la touche : un rond net là où le doigt appuie
  [[TROIS + 0.4, 0.592], [TROIS + 0.98, 0.66], [MEM + 0.72, 0.705]].forEach(([a, y]) => { const k = prog(t, a - 0.16, a + 0.3); if (k <= 0 || k >= 1) return; ctx.globalAlpha = 1 - k; ctx.beginPath(); ctx.arc(-w * 0.1, -h / 2 + h * y, w * (0.03 + 0.16 * E.outCubic(k)), 0, TAU); ctx.lineWidth = 3; ctx.strokeStyle = '#6b52a6'; ctx.stroke(); ctx.fillStyle = 'rgba(107,82,166,.28)'; ctx.fill(); }); ctx.restore(); ctx.restore();
  // ombres de feuilles qui bougent
  ctx.save(); ctx.globalAlpha = 0.16; ctx.filter = 'blur(9px)'; ctx.fillStyle = '#2b2415'; for (let i = 0; i < 26; i++) { const x = alea(i) * 1300 - 100 + 16 * Math.sin(t * 1.4 + i), y = alea(i + 40) * 620 - 60 + 9 * Math.sin(t * 1.9 + i * 2); ctx.save(); ctx.translate(x, y); ctx.rotate(alea(i + 7) * 6 + 0.16 * Math.sin(t * 1.6 + i)); ctx.beginPath(); ctx.ellipse(0, 0, 62, 13, 0, 0, TAU); ctx.fill(); ctx.restore(); } ctx.restore();
}
function titre(ctx, t, t0, t1, y, s, taille, { coul = BL, pas = 0.06, pol = 'Marc', g = 600 } = {}) {
  t1 -= 0.17; if (t < t0 || t > t1 + 0.22) return; const f = font(taille, g, pol); ctx.save(); ctx.font = f; const ms = s.split(' '), es = ctx.measureText(' ').width, la = ms.map((m) => ctx.measureText(m).width); let x = W / 2 - (la.reduce((a, b) => a + b, 0) + es * (ms.length - 1)) / 2; const so = E.inCubic(prog(t, t1, t1 + 0.2));
  ms.forEach((m, i) => { const q = E.outCubic(prog(t, t0 + i * pas, t0 + i * pas + 0.34)); ctx.save(); ctx.beginPath(); ctx.rect(x - 30, y - taille * 1.02, la[i] + 60, taille * 1.36); ctx.clip(); ctx.globalAlpha = q * (1 - so); ctx.shadowColor = 'rgba(10,16,8,.8)'; ctx.shadowBlur = 34; ctx.shadowOffsetY = 3; text(ctx, m, x, y + (1 - q) * taille * 0.9 - so * 24, f, coul, 'left'); ctx.restore(); x += la[i] + es; }); ctx.restore();
}
function legende(ctx, t) { const g = SUBS.find((s) => t >= s.t0 && t < s.t1); if (!g) return; const f = font(48, 600, 'Int'); ctx.save(); ctx.font = f; const la = g.words.map((w) => ctx.measureText(w.w).width), to = la.reduce((a, b) => a + b, 0) + 14 * (la.length - 1); let x = W / 2 - to / 2; ctx.shadowColor = 'rgba(0,0,0,.95)'; ctx.shadowBlur = 18; ctx.shadowOffsetY = 2; g.words.forEach((w, i) => { ctx.globalAlpha = 0.3 + 0.7 * prog(t, w.a - 0.04, w.a + 0.1); for (let k = 0; k < 2; k++) text(ctx, w.w, x, 1405, f, '#fff', 'left'); x += la[i] + 14; }); ctx.restore(); }
function init() {
  const c = document.createElement('canvas'); c.width = W; c.height = H; IM.t = [c, c.getContext('2d')]; R3 = new THREE.WebGLRenderer({ alpha: true, antialias: true, preserveDrawingBuffer: true, premultipliedAlpha: false }); R3.setSize(W, H, false); R3.outputColorSpace = THREE.LinearSRGBColorSpace; R3.setClearColor(0, 0); sc3 = new THREE.Scene(); ca3 = new THREE.Camera(); tx = new THREE.Texture(); tx.minFilter = THREE.LinearFilter; tx.generateMipmaps = false; tx.anisotropy = 4;
  qu = new THREE.Mesh(new THREE.PlaneGeometry(1, 1, 1, 1).translate(0.5, 0.5, 0), new THREE.ShaderMaterial({ uniforms: { i: { value: tx }, h: { value: new THREE.Matrix3() }, e: { value: 1 } }, side: THREE.DoubleSide, vertexShader: 'uniform mat3 h; varying vec2 u; void main(){ u=vec2(position.x,1.-position.y); vec3 p=h*vec3(position.xy,1.); gl_Position=vec4(p.xy,0.,p.z); }', fragmentShader: 'uniform sampler2D i; uniform float e; varying vec2 u; void main(){ gl_FragColor=vec4(texture2D(i,u).rgb*e,1.); }' })); qu.frustumCulled = false; sc3.add(qu);
}
function plan(ctx, t, n) {
  if (n === 1) return tel(ctx, t);
  const pousse = E.inOutCubic(prog(t, DEF + 0.45, POU + 0.45)), a = E.inOutCubic(prog(t, DEF - 0.1, DEF + 0.8)), b = E.inOutCubic(prog(t, AVA - 0.05, AVA + 0.6)), f = E.inOutSine(prog(t, FIN - 0.1, FIN + 1.6)), s = E.inOutSine(prog(t, FIN + 0.35, FIN + 1.3));
  if (t < DEV + 0.4) ordi(ctx, t, { z: 1.05 + 0.16 * (1 - E.outCubic(prog(t, -0.25, 1.0))) + 0.035 * E.inOutSine(prog(t, 1.0, DEF)) - 0.035 * a + 0.07 * E.inOutSine(prog(t, JAR, AVA)) * (1 - b) + 0.03 * b + 0.022 * Math.max(0, t - AVA), x: 540 + 9 * Math.sin(t * 0.9), y: 900, r: 0.007 * Math.sin(t * 1.1 + 0.6), k1: pousse, k2: 0 });
  else ordi(ctx, t, { z: 1.17 - 0.12 * f + 0.012 * Math.max(0, t - FIN - 1.6), x: 540 + 9 * Math.sin(t * 0.8), y: 900, r: -0.007 * Math.cos(t * 0.9), k1: 1, k2: s });
}
let autre; const voile = (ctx, a, h) => { const g = ctx.createLinearGradient(0, 0, 0, h); g.addColorStop(0, `rgba(14,22,12,${a})`); g.addColorStop(0.6, `rgba(14,22,12,${a * 0.6})`); g.addColorStop(1, 'rgba(14,22,12,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, h); };
function draw(ctx, u, t) {
  const n = t < DEV ? 0 : t < FIN ? 1 : 2, d = [0, DEV, FIN][n], k = n ? E.inOutSine(prog(t, d, d + 0.24)) : 1;
  if (k < 1) { plan(ctx, t, n === 1 ? 0 : 1); if (!autre) { const c = document.createElement('canvas'); c.width = W; c.height = H; autre = [c, c.getContext('2d')]; } const [c, g] = autre; g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; plan(g, t, n); ctx.globalAlpha = k; ctx.drawImage(c, 0, 0); ctx.globalAlpha = 1; } else plan(ctx, t, n);
  voile(ctx, n === 1 ? 0.6 : 0.46, 740); const b = ctx.createLinearGradient(0, 1250, 0, 1560); b.addColorStop(0, 'rgba(14,18,10,0)'); b.addColorStop(0.5, n === 1 ? 'rgba(14,18,10,.5)' : 'rgba(14,18,10,.3)'); b.addColorStop(1, 'rgba(14,18,10,.12)'); ctx.fillStyle = b; ctx.fillRect(0, 1250, W, 670);
  titre(ctx, t, -1, DEF, 300, 'Paysagiste ?', 176); titre(ctx, t, REG - 5, DEF, 425, 'Regardez ce site.', 104, { coul: LAV });
  titre(ctx, t, DEF + 0.08, AVA, 290, 'On fait défiler…', 118); titre(ctx, t, JAR, AVA, 435, 'le jardin pousse', 132, { coul: LAV });
  titre(ctx, t, AVA + 0.06, DEV, 300, 'Avant, après', 158); titre(ctx, t, TOUT, DEV, 420, 'Tout le monde comprend', 84, { coul: LAV });
  titre(ctx, t, DEV + 0.08, FIN, 280, 'Le devis ?', 150); titre(ctx, t, TROIS, FIN, 405, 'Trois questions', 126, { coul: LAV });
  titre(ctx, t, FIN + 0.08, 99, 290, 'Vous voulez le vôtre ?', 98); const q = E.outCubic(prog(t, CTA, CTA + 0.4));
  if (q > 0) { ctx.save(); ctx.globalAlpha = q; ctx.translate(540, 395 + 26 * (1 - q)); const p = 1 + 0.014 * Math.sin(t * 4.2); ctx.scale(p, p); rrect(ctx, -440, -62, 880, 116, 58); ctx.fillStyle = '#fff'; ctx.fill(); text(ctx, 'Envoyez-moi SITE en privé', 0, 14, font(56, 800, 'Int'), '#33472a', 'center'); ctx.restore(); titre(ctx, t, CTA + 0.3, 99, 545, 'il4n Studio', 76); }
  ctx.save(); ctx.shadowColor = '#000'; ctx.shadowBlur = 14; text(ctx, 'Exemple · commerce imaginaire', 540, 1348, font(28, 600, 'Int'), 'rgba(255,255,255,.88)', 'center'); ctx.restore(); legende(ctx, t);
}
await Promise.all([['avant', 'ordi_avant'], ['apres', 'ordi_apres'], ['soir', 'ordi_soir'], ['tel', 'tel_apres']].map(async ([k, f]) => (IM[k] = await charge(`img/${f}.jpg`))));
await Promise.all(besoin(0).map(async (n) => cache.set(n, await charge(`seq/${n}.jpg`))));
await M.film({ fonts: [font(100, 600, 'Int'), font(100, 800, 'Int'), font(100, 600, 'Marc')], images: {}, hits: [], samples: 3, init, draw });
// les images du site sont chargées juste avant d'être dessinées, puis libérées
const sk = window.seek; window.seek = async (t) => { const l = [...new Set([...besoin(t + 0.5 / 60), ...besoin(t + 0.011), ...besoin(t + 1 / 60)])]; for (const n of l) if (!cache.has(n)) cache.set(n, await charge(`seq/${n}.jpg`)); for (const n of [...cache.keys()]) if (!l.includes(n)) cache.delete(n); sk(t); };
