// Noël, version adulte : images photoréalistes (Blender), lumière de bougie. Un geste : retourner le téléphone, écran contre table.
import { THREE, W, H, E, v3, alea, rrect, prog, lerp, clamp, bump, font, text, TAU, M } from './lib/kit.js';
import { SUBS } from './subs.js';
import { V, MOTS } from './voix.js';
const T = V.map((v) => v[0]), OR = '#f0cf8e', IV = '#fbf3e4', dit = (m, d, a = 0) => MOTS.find(([w, t]) => w.startsWith(m) && t >= a)?.[1] ?? d;
const POS = dit('posiez', T[0] + 0.6) + 0.02, FERME = T[1] - 0.12, H24 = dit('vingt', T[1] + 1.1) - 0.08, FAM = T[2] - 0.12, VOT = dit('votre', T[2] + 0.6) - 0.05, NOE = T[3] - 0.12, TOU = dit('à', T[3] + 0.9, T[3]) - 0.05, FIN = T[4] - 0.14, CTA = dit('écrivez', T[4] + 0.9) - 0.05;
const IM = {}, PX = W / 0.86; // pixels par mètre, vue de table complète
const BOU = [[-0.135, 0.235], [0.14, 0.25], [-0.12, -0.255], [0.135, -0.235], [0, 0.66], [0.01, -0.66]];
const cache = (w = W, h = H) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')]; };
const vac = (t, i = 0) => 0.93 + 0.045 * Math.sin(t * 11.3 + i * 2.1) + 0.035 * Math.sin(t * 17.9 + i * 4.7) + 0.03 * Math.sin(t * 5.1 + i); // flamme qui vacille
let ecr, tamp, tg, R3, sc3, ca3, ma3, tex = (i) => { const x = new THREE.Texture(i); x.needsUpdate = true; x.minFilter = THREE.LinearFilter; x.generateMipmaps = false; return x; };
// ---- écran verrouillé : les messages s'empilent
const NOT = [['Message', 'Vous êtes ouvert aujourd’hui ?', '#3fae6a'], ['Appel manqué', 'Numéro inconnu', '#d9534a'], ['E-mail', 'Demande de devis', '#4a86d9'], ['Agenda', 'Rappel : inventaire', '#d99a3a'], ['Message', 'C’est urgent !', '#3fae6a'], ['Avis', 'Un client attend une réponse', '#8a6bd1']];
function ecran(t) {
  const [c, g] = ecr, w = c.width, h = c.height; const f = g.createLinearGradient(0, 0, w * 0.4, h); f.addColorStop(0, '#24496b'); f.addColorStop(0.55, '#16304c'); f.addColorStop(1, '#0b1a2c'); g.fillStyle = f; g.fillRect(0, 0, w, h);
  text(g, 'vendredi 25 décembre', w / 2, 130, font(30, 600, 'Int'), 'rgba(255,255,255,.85)', 'center'); text(g, '20:47', w / 2, 262, font(140, 600, 'Int'), '#fff', 'center');
  for (let i = 0; i < 7; i++) { const t0 = -0.55 + i * 0.2, q = E.outCubic(prog(t, t0, t0 + 0.22)); if (q <= 0) continue; let r = 0; for (let j = i + 1; j < 7; j++) r += E.outCubic(prog(t, -0.55 + j * 0.2, -0.33 + j * 0.2)); const y = 330 + r * 128 - 60 * (1 - q); if (y > h) continue; const [a, b, k] = NOT[i % 6]; g.globalAlpha = q; rrect(g, 24, y, w - 48, 114, 30); g.fillStyle = 'rgba(238,243,250,.93)'; g.fill(); rrect(g, 46, y + 27, 60, 60, 16); g.fillStyle = k; g.fill(); g.beginPath(); g.arc(76, y + 57, 13, 0, TAU); g.fillStyle = 'rgba(255,255,255,.92)'; g.fill(); text(g, a, 128, y + 51, font(27, 800, 'Int'), '#121a24', 'left'); text(g, b, 128, y + 88, font(25, 600, 'Int'), '#3a4656', 'left'); g.globalAlpha = 1; }
  return c;
}
// ---- vue de dessus : z = zoom (1 = table entière), a = angle, éclairage des bougies par b (0..1) ou par vague
function table(ctx, t, { z, a, x = 0, y = 0, nuit = 1, bou = 1, vague }) {
  const [c, g] = tamp; g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1; g.fillStyle = '#000'; g.fillRect(0, 0, W, H);
  const pose = (k) => { k.translate(W / 2, H / 2); k.rotate(a); k.scale(z, z); k.translate(x * PX, y * PX); }, pres = clamp((z - 2.6) / 1.0), lp = W * 0.2 / 0.86, hp = lp * 16 / 9;
  g.save(); pose(g); g.globalAlpha = nuit; g.drawImage(IM.nuit, -W / 2, -H / 2, W, H); if (pres > 0) { g.globalAlpha = nuit * pres; g.drawImage(IM.presn, -lp / 2, -hp / 2, lp, hp); }
  g.globalCompositeOperation = 'lighter';
  if (vague === undefined) { g.globalAlpha = bou * vac(t); if (pres < 1) { g.globalAlpha = bou * vac(t) * (1 - pres); g.drawImage(IM.bougies, -W / 2, -H / 2, W, H); } if (pres > 0) { g.globalAlpha = bou * vac(t) * pres; g.drawImage(IM.presb, -lp / 2, -hp / 2, lp, hp); } }
  else { const [d, k] = IM.vague; k.setTransform(1, 0, 0, 1, 0, 0); k.globalCompositeOperation = 'source-over'; k.clearRect(0, 0, W, H); [2, 3, 0, 1, 5, 4].forEach((n, i) => { const [bx, by] = BOU[n], q = E.outBack(prog(t, vague + i * 0.11, vague + i * 0.11 + 0.4)); if (q <= 0) return; const r = 700 * Math.min(1.05, q), X = W / 2 + bx * PX, Y = H / 2 - by * PX, l = k.createRadialGradient(X, Y, 0, X, Y, r); const v = vac(t, i); l.addColorStop(0, `rgba(255,255,255,${v})`); l.addColorStop(0.35, `rgba(255,255,255,${0.8 * v})`); l.addColorStop(1, 'rgba(255,255,255,0)'); k.fillStyle = l; k.globalCompositeOperation = 'source-over'; k.fillRect(0, 0, W, H); }); k.globalCompositeOperation = 'source-in'; k.drawImage(IM.bougies, 0, 0, W, H); g.globalAlpha = bou; g.drawImage(d, -W / 2, -H / 2); }
  g.restore();
  // halos vivants autour des flammes
  g.save(); pose(g); g.globalCompositeOperation = 'lighter'; BOU.forEach(([bx, by], i) => { const on = vague === undefined ? bou : prog(t, vague + [2, 3, 0, 1, 5, 4].indexOf(i) * 0.11, vague + [2, 3, 0, 1, 5, 4].indexOf(i) * 0.11 + 0.3); const r = 95 * vac(t * 1.3, i * 3), X = bx * PX, Y = -by * PX, l = g.createRadialGradient(X, Y, 0, X, Y, r); l.addColorStop(0, `rgba(255,190,110,${0.34 * on * vac(t, i * 5)})`); l.addColorStop(1, 'rgba(255,150,60,0)'); g.fillStyle = l; g.fillRect(X - r, Y - r, 2 * r, 2 * r); }); g.restore();
  ctx.drawImage(c, 0, 0); return pose;
}
// ---- le téléphone : q = 0 écran visible, q = 1 dos visible ; h = hauteur au-dessus de la table
function telephone(ctx, t, pose, q, h, ambiance) {
  const w = 0.15 * PX, ht = w * 1.5, face = Math.cos(q * Math.PI), im = face >= 0 ? IM.tel_ecran : IM.tel_dos; ctx.save(); pose(ctx);
  if (h > 0.01) { ctx.save(); ctx.globalAlpha = 0.5 * Math.min(1, h * 2); ctx.filter = `blur(${10 + 16 * h}px)`; ctx.fillStyle = '#000'; const sw = 0.0735 * PX * Math.max(0.16, Math.abs(face)); rrect(ctx, -sw / 2 + 16 * h, -0.0757 * PX + 14 * h, sw, 0.1515 * PX, 10); ctx.fill(); ctx.restore(); }
  const s = 1 + 0.2 * h; ctx.scale(s * Math.max(0.05, Math.abs(face)), s); ctx.rotate(0.05 * Math.sin(q * Math.PI)); ctx.save(); if (h > 0.01) { rrect(ctx, -0.0372 * PX, -0.0762 * PX, 0.0744 * PX, 0.1524 * PX, 0.0125 * PX); ctx.clip(); } ctx.drawImage(im, -w / 2, -ht / 2, w, ht); ctx.restore();
  if (face >= 0) { const ew = 0.0692 * PX, eh = 0.1472 * PX; ctx.save(); rrect(ctx, -ew / 2, -eh / 2, ew, eh, 0.0098 * PX); ctx.clip(); ctx.globalAlpha = 1; ctx.drawImage(ecr[0], -ew / 2, -eh / 2, ew, eh); const r = ctx.createLinearGradient(-ew / 2, -eh / 2, ew / 2, eh / 2); r.addColorStop(0, 'rgba(255,220,170,.16)'); r.addColorStop(0.35, 'rgba(255,255,255,0)'); r.addColorStop(1, 'rgba(0,0,0,.18)'); ctx.fillStyle = r; ctx.fillRect(-ew / 2, -eh / 2, ew, eh); ctx.fillStyle = '#05070a'; rrect(ctx, -ew * 0.14, -eh / 2 + eh * 0.018, ew * 0.28, eh * 0.026, eh * 0.013); ctx.fill(); ctx.restore(); }
  else { rrect(ctx, -0.0362 * PX, -0.0752 * PX, 0.0724 * PX, 0.1504 * PX, 0.0115 * PX); const g = ctx.createLinearGradient(-0.05 * PX, -0.07 * PX, 0.05 * PX, 0.07 * PX), p = ((t * 0.28) % 1.6) - 0.3; g.addColorStop(0, `rgba(255,170,90,${0.1 * ambiance})`); g.addColorStop(clamp(p, 0.02, 0.94), `rgba(255,214,160,${0.2 * ambiance})`); g.addColorStop(1, 'rgba(255,170,90,.02)'); ctx.fillStyle = g; ctx.fill(); }
  const bord = Math.sin(q * Math.PI); if (bord > 0.3) { ctx.globalAlpha = (bord - 0.3) * 0.5; rrect(ctx, -0.0368 * PX, -0.0758 * PX, 0.0736 * PX, 0.1516 * PX, 0.012 * PX); ctx.fillStyle = '#c8cdd4'; ctx.fill(); }
  ctx.restore();
}
// ---- la porte du commerce, la nuit
function porte(ctx, t) {
  const u = t - FERME, z = 1.10 + 0.075 * u, noir = E.inOutSine(prog(t, H24 - 0.1, H24 + 0.75)); ctx.save(); ctx.translate(W / 2 + 10 * Math.sin(t * 0.9), H / 2 + 10); ctx.scale(z, z); ctx.drawImage(IM.porte, -W / 2, -H / 2, W, H);
  ctx.save(); ctx.beginPath(); ctx.rect(-354, -766, 708, 1400); ctx.clip(); ctx.globalCompositeOperation = 'multiply'; const k = Math.round(255 * (1 - 0.86 * noir)); ctx.fillStyle = `rgb(${k},${Math.round(k * 0.97 + 6 * noir)},${Math.min(255, Math.round(k * 0.95 + 26 * noir))})`; ctx.fillRect(-360, -770, 720, 1410); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = 0.55; // reflets de la rue sur la vitre
  const g = ctx.createLinearGradient(-354 + 60 * u, 0, 200 + 60 * u, 500); g.addColorStop(0, 'rgba(120,150,210,0)'); g.addColorStop(0.45, 'rgba(120,150,210,.13)'); g.addColorStop(0.55, 'rgba(120,150,210,.03)'); g.addColorStop(1, 'rgba(120,150,210,0)'); ctx.fillStyle = g; ctx.fillRect(-360, -770, 720, 1410); ctx.restore();
  const an = 0.16 * Math.exp(-u * 0.75) * Math.cos(u * 5.2) + 0.008 * Math.sin(t * 2); ctx.save(); ctx.translate(0, -300); ctx.rotate(an); const w = 640, s = w / 0.5; ctx.save(); ctx.globalAlpha = 0.4; ctx.filter = 'blur(16px)'; ctx.fillStyle = '#000'; rrect(ctx, -250, 195, 512, 300, 20); ctx.fill(); ctx.restore(); ctx.drawImage(IM.panneau, -w / 2, 0.07 * s + 0.225 * s - 0.0 - (0.225 + 0.265) * s + 0.0, w, w * 0.9); ctx.restore(); ctx.restore();
  for (let i = 0; i < 150; i++) { const p = alea(i + 3), v = 90 + 260 * p, r = 1.6 + 8 * p * p * p, x = (alea(i) * 1300 + 34 * Math.sin(t * 1.2 + i) - 60 * t * p + 2600) % 1200 - 60, y = (alea(i + 50) * 2100 + v * (t + 5)) % 2100 - 90; ctx.globalAlpha = 0.8 - 0.55 * p; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fillStyle = '#eef3ff'; ctx.fill(); } ctx.globalAlpha = 1;
}
// ---- ras de table : vrai mouvement de caméra grâce à la profondeur
function ras(ctx, t) {
  const u = t - FAM; ma3.uniforms.d.value.set(0.050 * (u - 0.9), 0.010 * Math.sin(u)); ma3.uniforms.z.value = 1.10 + 0.035 * u; R3.render(sc3, ca3); ctx.drawImage(R3.domElement, 0, 0); ctx.save(); ctx.globalCompositeOperation = 'lighter';
  const x = (0.0 + 0.1) * W; [[0.735, 0.70, 330], [0.335, 0.545, 210], [0.73, 0.555, 190], [0.6, 0.465, 130], [0.33, 0.475, 110], [0.44, 0.42, 90]].forEach(([a, b, r], i) => { const R = r * vac(t * 1.2, i * 3), X = a * W, Y = b * H, l = ctx.createRadialGradient(X, Y, 0, X, Y, R); l.addColorStop(0, `rgba(255,170,90,${0.2 * vac(t, i * 7)})`); l.addColorStop(1, 'rgba(255,140,50,0)'); ctx.fillStyle = l; ctx.fillRect(X - R, Y - R, 2 * R, 2 * R); });
  poudre(ctx, t, 34, 0.5); ctx.restore();
}
function poudre(ctx, t, n, f) { for (let i = 0; i < n; i++) { const p = alea(i + 9), x = alea(i) * W + 40 * Math.sin(t * 0.7 + i), y = H - ((alea(i + 30) * H + (30 + 50 * p) * (t + 9)) % H), r = 2 + 5 * p, l = ctx.createRadialGradient(x, y, 0, x, y, r * 2); l.addColorStop(0, `rgba(255,205,130,${f * (0.35 + 0.35 * Math.sin(t * 3 + i * 2))})`); l.addColorStop(1, 'rgba(255,190,110,0)'); ctx.fillStyle = l; ctx.fillRect(x - r * 2, y - r * 2, r * 4, r * 4); } }
// ---- texte : chaque mot monte derrière une ligne, sans rebond
function titre(ctx, t, t0, t1, y, s, taille, { ital = true, coul = IV, or = false, pas = 0.07 } = {}) {
  if (t < t0 || t > t1 + 0.25) return; const f = font(taille, 600, ital ? 'Ital' : 'Serif4'); ctx.save(); ctx.font = f; const ms = s.split(' '), es = ctx.measureText(' ').width, la = ms.map((m) => ctx.measureText(m).width); let x = W / 2 - (la.reduce((a, b) => a + b, 0) + es * (ms.length - 1)) / 2; const so = E.inCubic(prog(t, t1, t1 + 0.22));
  ms.forEach((m, i) => { const q = E.outCubic(prog(t, t0 + i * pas, t0 + i * pas + 0.42)); ctx.save(); ctx.beginPath(); ctx.rect(x - 40, y - taille * 0.98, la[i] + 80, taille * 1.36); ctx.clip(); ctx.globalAlpha = q * (1 - so); ctx.translate(0, (1 - q) * taille * 0.9 - so * 26); ctx.shadowColor = 'rgba(0,0,0,.6)'; ctx.shadowBlur = 26; ctx.shadowOffsetY = 4; let c = coul; if (or) { c = ctx.createLinearGradient(W / 2 - 460, y - taille, W / 2 + 460, y); const p = clamp((t - t0) / 1.8, 0.02, 0.97); c.addColorStop(0, '#d9a552'); c.addColorStop(Math.max(0.01, p - 0.12), '#eec784'); c.addColorStop(p, '#fff6dd'); c.addColorStop(Math.min(0.99, p + 0.12), '#e6b768'); c.addColorStop(1, '#cf9843'); } text(ctx, m, x, y, f, c, 'left'); ctx.restore(); x += la[i] + es; }); ctx.restore();
}
const voile = (ctx, a, y0 = 0, y1 = 860) => { const g = ctx.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, `rgba(8,5,6,${a})`); g.addColorStop(0.55, `rgba(8,5,6,${a * 0.72})`); g.addColorStop(1, 'rgba(8,5,6,0)'); ctx.fillStyle = g; ctx.fillRect(0, y0, W, y1 - y0); };
function legende(ctx, t) { const g = SUBS.find((s) => t >= s.t0 && t < s.t1); if (!g) return; const f = font(48, 600, 'Int'); ctx.save(); ctx.font = f; const es = 14, la = g.words.map((w) => ctx.measureText(w.w ?? w.t ?? w.text).width), to = la.reduce((a, b) => a + b, 0) + es * (la.length - 1); let x = W / 2 - to / 2; ctx.shadowColor = 'rgba(0,0,0,.95)'; ctx.shadowBlur = 18; ctx.shadowOffsetY = 2; g.words.forEach((w, i) => { const s = w.w ?? w.t ?? w.text; ctx.globalAlpha = 0.28 + 0.72 * prog(t, w.a - 0.04, w.a + 0.1); for (let k = 0; k < 2; k++) text(ctx, s, x, 1405, f, IV, 'left'); x += la[i] + es; }); ctx.restore(); }
function init() {
  ecr = cache(660, 1404); tamp = cache(); IM.vague = cache(); R3 = new THREE.WebGLRenderer({ preserveDrawingBuffer: true }); R3.setSize(W, H, false); R3.outputColorSpace = THREE.LinearSRGBColorSpace; sc3 = new THREE.Scene(); ca3 = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 2); ca3.position.z = 1;
  ma3 = new THREE.ShaderMaterial({ uniforms: { im: { value: tex(IM.bas) }, pr: { value: tex(IM.prof) }, d: { value: new THREE.Vector2() }, z: { value: 1 } }, vertexShader: 'varying vec2 u; void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}', fragmentShader: 'varying vec2 u; uniform sampler2D im,pr; uniform vec2 d; uniform float z; void main(){ vec2 p=(u-vec2(.5,.45))/z+vec2(.5,.45); vec2 q=p; for(int i=0;i<8;i++){ float h=texture2D(pr,q).r; q=mix(q,p+d*(h-.45),.7);} gl_FragColor=vec4(texture2D(im,q).rgb,1.); }' }); sc3.add(new THREE.Mesh(new THREE.PlaneGeometry(2, 2), ma3));
}
const fondu = (t, a) => E.inOutSine(prog(t, a - 0.02, a + 0.26));
function plan(ctx, t, n) {
  if (n === 0) { // l'écran sonne, on retourne le téléphone, la lumière du téléphone laisse la place aux bougies, la caméra s'élève
    const q = E.inOutCubic(prog(t, POS, POS + 0.44)), h = Math.sin(clamp(prog(t, POS - 0.06, POS + 0.5)) * Math.PI), c = E.inOutCubic(prog(t, POS + 0.38, FERME + 0.35)), vib = (1 - prog(t, POS - 0.1, POS)) * (Math.sin(t * TAU * 1.9) > -0.25 ? 1 : 0), im = bump(t, POS + 0.46, 0.16); ecran(t);
    const z = lerp(6.5 - 0.35 * Math.min(t, POS), 5.3, c) * (1 - 0.012 * im), l = E.outCubic(prog(t, POS + 0.2, POS + 0.8)); const p = table(ctx, t, { z, a: -0.05 + 0.03 * t + 0.09 * c + 0.0035 * vib * Math.sin(t * TAU * 27), y: 0.021 - 0.006 * c, x: 0.0008 * vib * Math.sin(t * TAU * 31) / 3, nuit: lerp(0.5, 0.72, l), bou: lerp(0.35, 0.78, l) });
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(540, 1060, 150, 540, 1060, 900); g.addColorStop(0, `rgba(90,150,220,${0.42 * (1 - l) * (0.9 + 0.1 * Math.sin(t * 20))})`); g.addColorStop(1, 'rgba(60,110,200,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore(); telephone(ctx, t, p, q, h, l);
  } else if (n === 1) porte(ctx, t); else if (n === 2) ras(ctx, t);
  else if (n === 3) { const u = t - NOE, k = E.inOutSine(prog(t, NOE, FIN + 0.3)), p = table(ctx, t, { z: lerp(1.52, 1.07, k), a: lerp(-0.09, 0.02, k), nuit: 0.62, bou: 1.12, vague: NOE + 0.02 }); telephone(ctx, t, p, 1, 0, 1); ctx.save(); ctx.globalCompositeOperation = 'lighter'; poudre(ctx, t, 40, 0.6 * prog(t, NOE + 0.3, NOE + 1)); ctx.restore(); }
  else { const u = t - FIN, k = E.outCubic(prog(t, FIN, FIN + 3.4)), p = table(ctx, t, { z: lerp(1.9, 2.5, k), a: 0.05 - 0.035 * u, y: 0.10, nuit: 0.5, bou: 0.95 }); telephone(ctx, t, p, 1, 0, 1); ctx.save(); ctx.globalCompositeOperation = 'lighter'; poudre(ctx, t, 40, 0.6); ctx.restore(); }
}
const DEB = [-9, FERME, FAM, NOE, FIN]; let autre;
function draw(ctx, u, t) {
  let n = 0; DEB.forEach((d, i) => { if (t >= d - 0.02) n = i; }); const k = n ? fondu(t, DEB[n]) : 1;
  if (k < 1) { plan(ctx, t, n - 1); autre ??= cache(); const [c, g] = autre; g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; plan(g, t, n); ctx.save(); ctx.globalAlpha = k; const s = 1 + 0.05 * (1 - k); ctx.translate(540, 960); ctx.scale(s, s); ctx.drawImage(c, -540, -960); ctx.restore(); } else plan(ctx, t, n);
  const v = ctx.createRadialGradient(540, 960, 520, 540, 960, 1200); v.addColorStop(0, 'rgba(6,3,5,0)'); v.addColorStop(1, 'rgba(6,3,5,.62)'); ctx.fillStyle = v; ctx.fillRect(0, 0, W, H); voile(ctx, lerp(0.8, 0.86, prog(t, FIN, FIN + 0.3)), 0, lerp(800, 1000, prog(t, FIN, FIN + 0.3)));
  const b = ctx.createLinearGradient(0, 1240, 0, 1560); b.addColorStop(0, 'rgba(6,3,5,0)'); b.addColorStop(0.5, 'rgba(6,3,5,.5)'); b.addColorStop(1, 'rgba(6,3,5,.18)'); ctx.fillStyle = b; ctx.fillRect(0, 1240, W, 680);
  titre(ctx, t, -1, FERME, 290, 'Et si vous posiez', 132); titre(ctx, t, -1, FERME, 430, 'le téléphone ?', 158, { or: true });
  titre(ctx, t, FERME + 0.12, FAM, 270, 'La boutique attendra', 112); titre(ctx, t, H24, FAM, 415, 'vingt-quatre heures', 122, { or: true });
  titre(ctx, t, FAM + 0.08, NOE, 290, 'Profitez', 150); titre(ctx, t, VOT, NOE, 430, 'de votre famille', 140, { or: true });
  titre(ctx, t, NOE + 0.1, FIN, 340, 'Joyeux Noël', 204, { or: true, pas: 0.14 }); titre(ctx, t, TOU, FIN, 450, 'à tous les commerçants', 92);
  titre(ctx, t, FIN + 0.1, 99, 330, 'Et en janvier,', 132); const q = E.outCubic(prog(t, CTA, CTA + 0.5)); titre(ctx, t, CTA, 99, 470, 'écrivez-moi en privé', 116, { or: true });
  if (q > 0) { ctx.strokeStyle = OR; ctx.lineWidth = 2.5; ctx.globalAlpha = 0.9; ctx.beginPath(); ctx.moveTo(540 - 210 * q, 530); ctx.lineTo(540 + 210 * q, 530); ctx.stroke(); ctx.globalAlpha = 1; titre(ctx, t, CTA + 0.3, 99, 625, 'il4n Studio', 76, { ital: false }); }
  if (t > FERME + 0.12 && t < FAM + 0.1) { ctx.save(); ctx.shadowColor = '#000'; ctx.shadowBlur = 14; text(ctx, 'Exemple · commerce imaginaire', 540, 1330, font(28, 600, 'Int'), 'rgba(251,243,228,.86)', 'center'); ctx.restore(); } legende(ctx, t);
}
const noms = ['nuit', 'bougies', 'presn', 'presb', 'tel_ecran', 'tel_dos', 'porte', 'panneau', 'bas', 'prof'];
await Promise.all(noms.map((n) => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(); i.onerror = no; i.src = `img/${n}.${n.startsWith('tel') || n === 'panneau' || n === 'prof' ? 'png' : 'jpg'}`; IM[n] = i; })));
M.film({ fonts: [font(100, 600, 'Int'), font(100, 800, 'Int'), font(100, 600, 'Ital'), font(100, 600, 'Serif4')], images: {}, hits: [], samples: (t) => (Math.abs(t - POS - 0.22) < 0.3 ? 8 : 3), init, draw });
