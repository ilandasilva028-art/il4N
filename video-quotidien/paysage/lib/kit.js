// Socle 3D des vidéos clientes il4n Studio : caméra qui vole sans coupe, titres en relief, lumière, sous-titres.
// Chaque film garde SON décor et SON geste ; ici, seulement ce qui se répète.
import * as M from './motion.js';
import * as THREE from './three.module.js';
export { M, THREE };
export const { W, H, E, prog, lerp, clamp, spring, bump, font, text, rrect, TAU } = M;
export const v3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
export const alea = (i) => { const v = Math.sin(i * 127.1 + 11.7) * 43758.5453; return v - Math.floor(v); };
export const saut = (t, t0, s = 150, d = 14) => (t <= t0 ? 0 : spring(t - t0, { stiffness: s, damping: d }));
export const col = (c) => new THREE.Color(c);
export const mix = (a, b, k) => col(a).lerp(col(b), clamp(k));
export const toile = (w, h, f) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); const x = new THREE.CanvasTexture(c); x.colorSpace = THREE.SRGBColorSpace; x.anisotropy = 4; return x; };
export const mat = (c, r = 0.6, m = 0, o = {}) => new THREE.MeshStandardMaterial({ color: col(c), roughness: r, metalness: m, ...o });
export const plat = (o) => new THREE.MeshBasicMaterial(o);
export const mesh = (g, m, x = 0, y = 0, z = 0, ombre = true) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = ombre; return o; };
export const groupe = (...e) => { const g = new THREE.Group(); if (e.length) g.add(...e); return g; };
export const X = {}; // scène, caméra, rendu
export const halo = () => (X.halo ||= toile(128, 128, (g) => { const r = g.createRadialGradient(64, 64, 0, 64, 64, 64); r.addColorStop(0, '#fff'); r.addColorStop(0.2, 'rgba(255,255,255,.5)'); r.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = r; g.fillRect(0, 0, 128, 128); }));
export const lueur = (c, s, o = 1) => { const m = new THREE.Sprite(new THREE.SpriteMaterial({ map: halo(), color: col(c), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: o })); m.scale.setScalar(s); return m; };

export function monde({ fond, brume, reflets = ['#ffffff', '#888888', '#222222'], expo = 1 }) {
  const c = document.createElement('canvas'); c.width = W; c.height = H;
  const R = (X.R = new THREE.WebGLRenderer({ canvas: c, antialias: true, alpha: true, preserveDrawingBuffer: true })); R.setSize(W, H, false); R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = expo;
  X.toile = c; const S = (X.S = new THREE.Scene()); S.background = col(fond); if (brume) S.fog = new THREE.Fog(col(brume[0]), brume[1], brume[2]);
  X.cam = new THREE.PerspectiveCamera(50, W / H, 0.1, 300); S.add(X.cam);
  // reflets : un petit studio photo (ciel, sol, deux boîtes de lumière), pour que le métal vive
  const e = new THREE.Scene(); e.add(mesh(new THREE.SphereGeometry(20, 24, 16), plat({ side: THREE.BackSide, map: toile(8, 128, (g) => { const q = g.createLinearGradient(0, 0, 0, 128); q.addColorStop(0, reflets[0]); q.addColorStop(0.5, reflets[1]); q.addColorStop(1, reflets[2]); g.fillStyle = q; g.fillRect(0, 0, 8, 128); }) }), 0, 0, 0));
  [[-9, 4, 6, 3, 12], [10, 2, 3, 2, 14], [0, 9, -9, 10, 3]].forEach(([x, y, z, w, h]) => { const b = mesh(new THREE.PlaneGeometry(w, h), plat({ color: col('#fff').multiplyScalar(6), side: THREE.DoubleSide }), x, y, z); b.lookAt(0, 0, 0); e.add(b); });
  const pm = new THREE.PMREMGenerator(R); S.environment = pm.fromScene(e, 0.03).texture; return S;
}
export function soleil(c, i, p, taille = 8) { const l = new THREE.DirectionalLight(c, i); l.position.set(...p); l.castShadow = true; l.shadow.mapSize.set(1536, 1536); Object.assign(l.shadow.camera, { left: -taille, right: taille, top: taille, bottom: -taille, near: 0.5, far: 60 }); l.shadow.bias = -0.0006; l.shadow.normalBias = 0.03; l.shadow.radius = 5; X.S.add(l, l.target); return l; }

// caméra : plans = [{t, d, f:(t)=>({a angle, r distance, y hauteur, c point regardé, z roulis, fov})}] ; on passe de l'un à l'autre en tournant autour du sujet
// garde le sujet du plan (g, sinon le point regardé) au milieu de l'image, sans tourner la caméra
function cadre(m, g) { m.clearViewOffset(); m.updateMatrixWorld(); const n = g.clone().project(m); if (Math.abs(n.x) > 1e-4 && Math.abs(n.x) < 1.5) m.setViewOffset(W, H, (n.x * W) / 2, 0, W, H); m.updateMatrixWorld(); }
export function vol(plans, t) {
  let i = 0; while (i + 1 < plans.length && t >= plans[i + 1].t - plans[i + 1].d * 0.45) i++;
  const plein = (q) => ({ z: 0, fov: 50, ...q, c: q.c.clone(), g: (q.g ?? q.c).clone() }), c = plein(plans[i].f(t));
  if (i) { const d = plans[i].d, k = E.inOutCubic(prog(t, plans[i].t - d * 0.45, plans[i].t + d * 0.55)); if (k < 1) { const p = plein(plans[i - 1].f(t)); for (const n of ['a', 'r', 'y', 'z', 'fov']) c[n] = lerp(p[n], c[n], k); c.c.lerpVectors(p.c, c.c, k); c.g.lerpVectors(p.g, c.g, k); } }
  const m = X.cam; m.position.set(Math.sin(c.a) * c.r, c.y, Math.cos(c.a) * c.r); m.fov = c.fov; m.up.set(0, 1, 0); m.lookAt(c.c); m.rotateZ(c.z); cadre(m, c.g); return c;
}
// variante libre : f(t) → {p position, c point regardé, z roulis, fov} ; pour suivre un objet qui se déplace
export function travel(plans, t) {
  let i = 0; while (i + 1 < plans.length && t >= plans[i + 1].t - plans[i + 1].d * 0.45) i++;
  const plein = (q) => ({ z: 0, fov: 50, ...q, p: q.p.clone(), c: q.c.clone(), g: (q.g ?? q.c).clone() }), c = plein(plans[i].f(t));
  if (i) { const d = plans[i].d, k = E.inOutCubic(prog(t, plans[i].t - d * 0.45, plans[i].t + d * 0.55)); if (k < 1) { const p = plein(plans[i - 1].f(t)); c.z = lerp(p.z, c.z, k); c.fov = lerp(p.fov, c.fov, k); c.c.lerpVectors(p.c, c.c, k); c.g.lerpVectors(p.g, c.g, k); c.p.lerpVectors(p.p, c.p, k); } }
  const m = X.cam; m.position.copy(c.p); m.fov = c.fov; m.up.set(0, 1, 0); m.lookAt(c.c); m.rotateZ(c.z); cadre(m, c.g); return c;
}
export const flou = (plans, extra = []) => (t) => (plans.some((p) => p.t > 0 && Math.abs(t - p.t) < p.d * 0.6) || extra.some((x) => Math.abs(t - x) < 0.2) ? 5 : 2);

// titres en relief accrochés à la caméra ; pose(k entrée 0→1, s sortie 0→1, t, i) est propre à chaque film
const DT = 10, PX = (2 * DT * Math.tan((25 * Math.PI) / 180)) / 1920;
let mots = [], poseMot, scM, caM;
export function titres(liste, { police, graisse = 800, tranche, epais = 7, pose }) {
  poseMot = pose; scM = new THREE.Scene(); caM = new THREE.PerspectiveCamera(50, W / H, 0.1, 100); mots = liste.map(([s, sz, x, y, c, a, b]) => {
    const f = font(sz * 2, graisse, police), g0 = document.createElement('canvas').getContext('2d'); g0.font = f; const w = Math.ceil(g0.measureText(s).width) + 40, h = sz * 3; if (w / 2 > 860) console.warn('titre trop large', s, w / 2);
    const mk = toile(w, h, (g) => text(g, s, 20, sz * 2.05, f, '#fff')), g = groupe(), geo = new THREE.PlaneGeometry((w / 2) * PX, (h / 2) * PX);
    for (let i = epais; i >= 0; i--) { const m = mesh(geo, plat({ map: mk, color: i ? col(tranche) : col(c), transparent: true, depthWrite: false, depthTest: false, fog: false, toneMapped: false }), 0, 0, -i * 0.035, false); m.renderOrder = 50 - i; g.add(m); }
    g.visible = false; scM.add(g); return { g, x: 0 /* toujours centré : x n'est plus lu */, y: (960 - y + sz * 0.3) * PX, a, b };
  });
}
export function animTitres(t) { mots.forEach(({ g, x, y, a, b }, i) => { a -= a > 0 ? 0.1 : 0; const k = a < 0 ? 1 : saut(t, a, 170, 20), s = E.inCubic(prog(t, b, b + 0.26)); g.visible = t >= a && s < 1; if (!g.visible) return; const p = { x: 0, y: 0, z: 0, rx: 0, ry: 0, rz: 0, e: 1, o: 1, ...poseMot(k, s, t, i) }; g.position.set(x + p.x, y + p.y, -DT + p.z); g.rotation.set(p.rx, p.ry, p.rz); g.scale.setScalar(Math.max(0.001, p.e)); g.children.forEach((m) => { m.material.opacity = clamp(p.o); }); }); }

// les titres sont rendus à part, par-dessus le décor (toujours lisibles, même sur un fond clair)
export function calqueTitres(ctx, t) { animTitres(t); if (!mots.some((m) => m.g.visible)) return; const R = X.R; R.setClearColor(0, 0); R.shadowMap.autoUpdate = false; R.render(scM, caM); R.shadowMap.autoUpdate = true; ctx.drawImage(X.toile, 0, 0); }

const grain = document.createElement('canvas'); grain.width = grain.height = 256; { const g = grain.getContext('2d'), im = g.createImageData(256, 256); for (let i = 0; i < im.data.length; i += 4) { im.data[i] = im.data[i + 1] = im.data[i + 2] = 255 * alea(i * 0.0137 + 3); im.data[i + 3] = 255; } g.putImageData(im, 0, 0); }
const petit = document.createElement('canvas'); petit.width = 135; petit.height = 240; const pg = petit.getContext('2d');
export function image(ctx, t, { eclat = 0.25, ombre = 'rgba(0,0,0,.4)', contraste = 2.3 } = {}) {
  X.R.render(X.S, X.cam); ctx.drawImage(X.toile, 0, 0);
  if (eclat) { pg.globalCompositeOperation = 'copy'; pg.filter = `brightness(.9) contrast(${contraste}) blur(3px)`; pg.drawImage(X.toile, 0, 0, 135, 240); pg.filter = 'none'; ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = eclat; ctx.imageSmoothingQuality = 'high'; ctx.drawImage(petit, 0, 0, W, H); ctx.restore(); }
  const v = ctx.createRadialGradient(540, 900, 820, 540, 960, 1300); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, ombre); ctx.fillStyle = v; ctx.fillRect(0, 0, W, H);
  ctx.save(); ctx.globalCompositeOperation = 'overlay'; ctx.globalAlpha = 0.06; const q = Math.floor(t * 30), dx = Math.floor(256 * alea(q)), dy = Math.floor(256 * alea(q + 0.5)); for (let x = -dx; x < W; x += 256) for (let y = -dy; y < H; y += 256) ctx.drawImage(grain, x, y); ctx.restore();
}
export function etiquette(ctx, s, police, fond = 'rgba(10,10,14,.72)') { const f = font(28, 600, police); ctx.font = f; const w = ctx.measureText(s).width + 42; rrect(ctx, 540 - w / 2, 1306, w, 46, 23); ctx.fillStyle = fond; ctx.fill(); text(ctx, s, 540, 1339, f, '#fff', 'center'); }
export function sousTitres(ctx, t, SUBS, { police, fond, cle, graisse = 800 }) { const g = SUBS.find((s) => t >= s.t0 && t < s.t1); if (!g) return; const f = font(54, graisse, police); ctx.font = f; let tot = 0; const ws = g.words.map((w) => { const m = ctx.measureText(w.w + ' ').width; tot += m; return m; }), y = 1430; const x0 = 547 - tot / 2; ctx.save(); ctx.globalAlpha = 0.84 * clamp((t - g.t0) / 0.06); rrect(ctx, x0 - 28, y - 60, tot + 42, 84, 42); ctx.fillStyle = fond; ctx.fill(); ctx.restore(); let x = x0; g.words.forEach((w, i) => { const k = clamp((t - w.a) / 0.12); { const act = k > 0 && t < (g.words[i + 1]?.a ?? g.t1), cx = x + ws[i] / 2 - 7, p = 0.86 + 0.14 * E.outBack(k); ctx.save(); ctx.globalAlpha = Math.max(0.35, Math.min(1, k * 2.5)); ctx.translate(cx, y - 18); ctx.scale(p, p); text(ctx, w.w, x - cx, 18, f, w.key ? cle : act ? '#fff' : 'rgba(255,255,255,.78)'); ctx.restore(); } x += ws[i]; }); }
// apparition d'un bloc 2D avec rebond, centré sur x = 540
export function bloc(ctx, t, t0, y, f, s = 230, d = 15) { const q = saut(t, t0, s, d); if (q <= 0) return; ctx.save(); ctx.translate(540, y); ctx.scale(q, q); f(ctx); ctx.restore(); }
export function bouton(ctx, s, police, fond, encre, t, taille = 58) { const f = font(taille, 800, police); ctx.font = f; const w = ctx.measureText(s).width + 110, q = 1 + 0.03 * Math.sin(t * 5); ctx.scale(q, q); ctx.shadowColor = fond; ctx.shadowBlur = 40; rrect(ctx, -w / 2, -64, w, 128, 64); ctx.fillStyle = fond; ctx.fill(); ctx.shadowBlur = 0; text(ctx, s, 0, taille * 0.34, f, encre, 'center'); }
export const charge = (u) => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = u; });
export const texImage = (i) => { const x = new THREE.Texture(i); x.colorSpace = THREE.SRGBColorSpace; x.anisotropy = 4; x.needsUpdate = true; return x; };
