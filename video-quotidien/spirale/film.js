// Bil's Hair, « la spirale » : la caméra descend en vrille autour d'une enseigne de barbier géante. Un geste : tourner.
import { M, THREE, W, H, E, X, v3, alea, saut, col, mix, toile, mat, plat, mesh, groupe, lueur, monde, soleil, vol, flou, titres, calqueTitres, image, etiquette, sousTitres, bloc, bouton, texImage, prog, lerp, clamp, bump, font, text, TAU } from './lib/kit.js';
import { SUBS } from './subs.js';
import { V } from './voix.js';
const A = 'Ant', G = 'Fig', C = { creme: '#F4EBDD', rouge: '#C8202E', noir: '#12100f', marine: '#1b2a4a', or: '#E3B36A' };
const [T0, T1, T2, T3, T4, T5] = V.map((v) => v[0]), FIN = T5 - 0.1, O = {};
// trois étages de prix, à trois angles de la colonne : la caméra vrille de l'un à l'autre
const ET = [{ t: T2, a: 5.6, y: 6 }, { t: T3, a: 10.4, y: -4 }, { t: T4, a: 15.2, y: -14 }], BAS = -33, RP = 2;
const PLANS = [
  { t: -9, d: 0, f: (t) => ({ a: -0.5 + t * 0.55, r: lerp(5.6, 6.6, E.outCubic(prog(t, 0, 1.4))), y: 25.5 - t * 0.9, c: v3(0, 24.6 - t * 0.9, 0), z: 0.2 - t * 0.12 }) },
  { t: T1, d: 0.75, f: (t) => { const q = prog(t, T1 - 0.3, T2); return { a: 1.2 + q * 3.1, r: 10.5 - 2 * q, y: 21 - q * 9, c: v3(0, 15 - q * 7, 0), z: -0.22 + 0.1 * q, fov: 58 }; } },
  ...ET.map((e, i) => ({ t: e.t, d: i ? 0.8 : 0.7, f: (t) => ({ a: e.a - 0.16 + (t - e.t) * 0.13, r: 10.2 - (t - e.t) * 0.2, y: e.y + 0.9 - (t - e.t) * 0.3, c: v3(-0.12 * Math.cos(e.a), e.y - 0.1, 0.12 * Math.sin(e.a)), z: [0.05, -0.05, 0.05][i] }) })),
  { t: FIN, d: 0.95, f: (t) => { const q = E.outCubic(prog(t, FIN, FIN + 3)); return { a: 18.85 + 0.16 * Math.sin((t - FIN) * 0.8), r: lerp(11.6, 10.6, q), y: BAS - 3.0, c: v3(0, BAS - 2.95, 0), z: 0 }; } }];

function colonne() {
  const s = toile(2048, 2048, (g) => { g.scale(4, 4); const im = ['#b3141f', '#cfc3b0', '#152340', '#cfc3b0']; for (let i = -4; i < 8; i++) { g.fillStyle = im[((i % 4) + 4) % 4]; g.beginPath(); const y = i * 128; g.moveTo(0, y); g.lineTo(512, y - 512); g.lineTo(512, y - 384); g.lineTo(0, y + 128); g.fill(); } }); s.wrapS = s.wrapT = THREE.RepeatWrapping; s.repeat.set(1, 5.2); O.raies = s;
  const m = mat('#fff', 0.38, 0, { map: s, emissive: col('#fff'), emissiveMap: s, emissiveIntensity: 0.12 }); X.S.add(mesh(new THREE.CylinderGeometry(RP, RP, 64, 72, 1, true), m, 0, 0, 0));
  X.S.add(mesh(new THREE.CylinderGeometry(RP + 0.22, RP + 0.22, 64, 72, 1, true), new THREE.MeshStandardMaterial({ color: '#fff', roughness: 0.04, metalness: 0.9, transparent: true, opacity: 0.13, depthWrite: false }), 0, 0, 0, false));
  const cr = (O.chrome = mat('#dcd6cc', 0.16, 1)); for (const y of [20, 12, 1, -9, -19, -27]) { X.S.add(mesh(new THREE.CylinderGeometry(RP + 0.34, RP + 0.34, 0.34, 72), cr, 0, y, 0)); for (const d of [-0.24, 0.24]) { const q = mesh(new THREE.TorusGeometry(RP + 0.3, 0.07, 10, 72), cr, 0, y + d, 0); q.rotation.x = Math.PI / 2; X.S.add(q); } }
  const bas = groupe(mesh(new THREE.CylinderGeometry(RP + 0.45, RP + 0.45, 0.7, 72), cr, 0, 0, 0), mesh(new THREE.CylinderGeometry(RP + 0.2, 0.9, 0.9, 72), cr, 0, -0.8, 0), mesh(new THREE.SphereGeometry(0.62, 32, 20), cr, 0, -1.5, 0)); bas.position.y = BAS + 1.7; X.S.add(bas);
}
function prix() { // plaques d'émail cintrées, qui tournent autour de la colonne avant de se caler
  O.prix = [['25 €', '30 minutes'], ['30 €', '1 heure'], ['20 €', 'au rasoir']].map(([p, d], i) => {
    const t = toile(900, 860, (g, w, h) => { g.fillStyle = '#e6dac6'; g.fillRect(0, 0, w, h); g.strokeStyle = C.noir; g.lineWidth = 10; g.strokeRect(34, 34, w - 68, h - 68); g.lineWidth = 3; g.strokeRect(54, 54, w - 108, h - 108); text(g, p, w / 2, 590, font(470, 700, A), i === 1 ? C.rouge : C.noir, 'center'); g.fillStyle = C.rouge; g.fillRect(w / 2 - 60, 664, 120, 8); text(g, d, w / 2, 756, font(66, 700, G), C.noir, 'center'); });
    const g = groupe(), an = 0.8, R0 = 2.75; const f = mesh(new THREE.CylinderGeometry(R0, R0, 2.1, 48, 1, true, -an / 2, an), mat('#fff', 0.22, 0, { map: t }), 0, 0, 0), b = mesh(new THREE.CylinderGeometry(R0 - 0.07, R0 - 0.07, 2.18, 48, 1, true, -an / 2 - 0.015, an + 0.03), mat('#8d1520', 0.4, 0.3, { side: THREE.DoubleSide }), 0, 0, 0); g.add(f, b); g.position.y = ET[i].y; X.S.add(g); return g; });
}
function outils() {
  const ch = mat('#e9e6e0', 0.14, 1), noir = mat('#171412', 0.35, 0.1), bois = mat('#5b2f1a', 0.45);
  const lame = () => { const s = new THREE.Shape(); s.moveTo(-0.1, 0); s.lineTo(0.12, 0); s.quadraticCurveTo(0.14, 1.1, 0.0, 2.0); s.quadraticCurveTo(-0.08, 1.1, -0.1, 0); return new THREE.ExtrudeGeometry(s, { depth: 0.05, bevelEnabled: true, bevelSize: 0.015, bevelThickness: 0.015, bevelSegments: 2 }); };
  const demi = (k) => { const g = groupe(mesh(lame(), ch, 0, 0, k * 0.04)); const b = mesh(new THREE.CylinderGeometry(0.06, 0.075, 0.95, 12), ch, 0.12 * k, -0.42, k * 0.04); b.rotation.z = 0.28 * k; const a = mesh(new THREE.TorusGeometry(0.3, 0.065, 12, 36), noir, 0.33 * k, -1.12, k * 0.04); g.add(b, a); return g; };
  const c1 = demi(1), c2 = demi(-1), ci = groupe(c1, c2, mesh(new THREE.CylinderGeometry(0.09, 0.09, 0.2, 20).rotateX(Math.PI / 2), mat(C.or, 0.2, 1), 0, 0, 0.03)); ci.userData = { c1, c2 };
  const pe = groupe(mesh(new THREE.BoxGeometry(3, 0.42, 0.13), noir, 0, 0.3, 0)); for (let i = 0; i < 34; i++) pe.add(mesh(new THREE.BoxGeometry(i < 17 ? 0.045 : 0.03, 0.62, 0.09), noir, -1.44 + i * 0.0873, -0.18, 0)); pe.children.forEach((m) => { m.material = mat('#8a4a1c', 0.35); });
  const ra = groupe(), man = mesh(new THREE.CapsuleGeometry(0.13, 1.7, 8, 18), bois, 0, -0.95, 0), la = mesh(new THREE.BoxGeometry(0.44, 1.75, 0.035), ch, 0.1, 0.95, 0), dos = mesh(new THREE.CylinderGeometry(0.05, 0.05, 1.78, 12), ch, -0.12, 0.95, 0); ra.userData = { l: groupe(la, dos) }; ra.add(man, ra.userData.l, mesh(new THREE.SphereGeometry(0.09, 16, 12), mat(C.or, 0.2, 1), 0, 0, 0.05));
  O.outils = [ci, pe, ra]; O.outils.forEach((o) => X.S.add(o));
}
function decor() {
  // rampe d'ampoules en hélice : tout le décor suit le geste
  const n = 220, b = (O.amp = new THREE.InstancedMesh(new THREE.SphereGeometry(0.2, 14, 10), plat({ color: '#ffd08a', toneMapped: false, fog: false }), n)), o = new THREE.Object3D(); O.hal = []; for (let i = 0; i < n; i++) { const a = i * 0.36, y = 34 - i * 0.36, r = 11.5 + 1.2 * Math.sin(i * 0.5); o.position.set(Math.sin(a) * r, y, Math.cos(a) * r); o.updateMatrix(); b.setMatrixAt(i, o.matrix); const h = lueur('#ff8a2b', 2.6, 0.5); h.position.copy(o.position); X.S.add(h); O.hal.push(h); } b.frustumCulled = false; X.S.add(b);
  // cloison sombre à cannelures, pour sentir la vitesse
  const p = toile(1024, 64, (g, w, h) => { for (let x = 0; x < w; x++) { const q = 0.5 + 0.5 * Math.sin((x / w) * TAU * 32); g.fillStyle = `rgb(${18 + 34 * q},${12 + 20 * q},${11 + 15 * q})`; g.fillRect(x, 0, 1, h); } }); p.wrapS = THREE.RepeatWrapping; p.repeat.set(4, 1); X.S.add(mesh(new THREE.CylinderGeometry(17, 17, 110, 96, 1, true), mat('#fff', 0.55, 0.1, { map: p, side: THREE.BackSide }), 0, -4, 0, false));
  // mèches coupées qui tombent
  const cu = new THREE.CatmullRomCurve3([...Array(7)].map((_, i) => { const u = i / 6; return v3(0.22 * Math.cos(u * 4.2), u * 0.55 - 0.27, 0.22 * Math.sin(u * 4.2)); })); O.mech = new THREE.InstancedMesh(new THREE.TubeGeometry(cu, 18, 0.011, 5), mat('#6b3d1f', 0.45, 0, { emissive: '#2a1206' }), 420); O.mech.frustumCulled = false; X.S.add(O.mech);
}
function init(ctx, IMG) {
  const S = monde({ fond: '#0c0908', brume: ['#120c0a', 12, 34], reflets: ['#fff1dc', '#a08a78', '#2a201b'], expo: 0.92 }); O.sol = soleil('#ffe6c4', 3.6, [5, 8, 9], 7); O.fr = new THREE.PointLight('#ff5b3a', 60, 30, 1.6); S.add(O.fr, new THREE.HemisphereLight('#ffd9b0', '#2a1510', 0.55));
  colonne(); prix(); outils(); decor();
  const l = texImage(IMG.logo); O.logo = mesh(new THREE.PlaneGeometry(4.1, 4.1 * 740 / 1200), plat({ map: l, transparent: true, toneMapped: false, fog: false }), 0, 0, 0, false); S.add(O.logo);
  const cr = C.creme, L = [['Envie d’une', 140, 76, 300, cr, -1, T1 - 0.28], ['nouvelle tête ?', 172, 76, 480, C.or, -1, T1 - 0.22], ['Suivez', 150, 76, 300, cr, T1, T2 - 0.34], ['la spirale !', 200, 76, 500, C.or, T1 + 0.22, T2 - 0.28], ['Coupe', 200, 76, 330, cr, T2, T3 - 0.32], ['coiffage, shampooing', 92, 76, 446, C.or, T2 + 0.3, T3 - 0.28], ['Avec', 130, 76, 290, cr, T3, T4 - 0.32], ['la barbe', 190, 76, 474, C.or, T3 + 0.15, T4 - 0.28], ['Rasage', 200, 76, 330, cr, T4, FIN - 0.34], ['à l’ancienne', 116, 76, 460, C.or, T4 + 0.25, FIN - 0.3]];
  titres(L, { police: A, graisse: 700, tranche: '#5e0f16', epais: 8, pose: (k, s, t) => { const f = (1 - k) * 2.3 + s * -1.7; return { x: Math.sin(f) * 7.5, z: -(1 - Math.cos(f)) * 7.5, y: (1 - k) * 1.2 - s * 1.5, ry: f + 0.07 * Math.sin(t * 1.6), rz: 0.02 * Math.sin(t * 1.3), o: Math.min(1, k * 1.6) * (1 - s) }; } });
}
function scene(t) {
  O.raies.offset.set(-t * 0.42 - 0.35 * E.inOutCubic(prog(t, T1 - 0.2, T2)), 0); const p = X.cam.position; O.sol.position.set(p.x * 0.55 + 4 * Math.cos(Math.atan2(p.x, p.z)), p.y + 5, p.z * 0.55 - 4 * Math.sin(Math.atan2(p.x, p.z))); O.sol.target.position.set(0, p.y - 0.6, 0); O.sol.target.updateMatrixWorld(); O.fr.position.set(-p.x * 0.9, p.y + 2, -p.z * 0.9);
  O.prix.forEach((g, i) => { const e = ET[i], k = saut(t, e.t - 0.12, 62, 11.5); g.visible = t > e.t - 0.15 && t < (ET[i + 1]?.t ?? FIN) + 0.4; g.rotation.y = e.a + (1 - k) * 3.4; g.position.y = e.y + (1 - k) * 2.6 + 0.04 * Math.sin(t * 2.2); g.scale.setScalar(1 + 0.05 * bump(t, e.t + 0.75, 0.2)); });
  O.outils.forEach((o, i) => { const e = ET[i], fin = ET[i + 1]?.t ?? FIN, u = prog(t, e.t - 0.1, fin + 0.15), k = saut(t, e.t + 0.1, 70, 12), a = e.a + lerp(1.7, 0.16, k) - 0.30 * u - 1.6 * E.inCubic(prog(t, fin - 0.3, fin + 0.2)), r = 4.35; o.visible = t > e.t - 0.1 && t < fin + 0.25; o.position.set(Math.sin(a) * r, e.y - 1.75 + 0.16 * Math.sin(t * 2.4) + (1 - k) * 2, Math.cos(a) * r); o.rotation.set(0, e.a, 0); if (!i) { o.rotateZ(0.95 + 0.12 * Math.sin(t * 2)); o.rotateX(-0.25); const q = 0.30 * Math.abs(Math.sin((t - e.t) * 8.2)); o.userData.c1.rotation.z = q; o.userData.c2.rotation.z = -q; o.scale.setScalar(0.62); } else if (i === 1) { o.rotateZ(-0.25 + 0.16 * Math.sin(t * 3.4)); o.rotateX(0.3); o.scale.setScalar(0.72); } else { o.rotateZ(-0.85 + 0.12 * Math.sin(t * 2.2)); o.rotateY(0.35); o.userData.l.rotation.z = lerp(3.0, 0, saut(t, e.t + 0.3, 90, 11)); o.scale.setScalar(0.72); } });
  if (t < T1 + 0.25) { // accroche : dès la première image, les ciseaux traversent l'écran en coupant
    const c = O.outils[0], q = E.inOutSine(prog(t, -0.35, T1 + 0.2)), v = v3(lerp(1.15, -1.5, q), lerp(-1.15, -0.55, q) + 0.08 * Math.sin(t * 9), -3.1).applyMatrix4(X.cam.matrixWorld), k = 0.36 * Math.abs(Math.sin(t * 9 + 0.9)); c.visible = true; c.position.copy(v); c.quaternion.copy(X.cam.quaternion); c.rotateZ(1.25 + 0.25 * q); c.rotateX(-0.2); c.userData.c1.rotation.z = k; c.userData.c2.rotation.z = -k; c.scale.setScalar(0.62); }
  O.amp.material.color.set('#ffd08a').multiplyScalar(1 - 0.93 * prog(t, FIN, FIN + 0.5)); O.hal.forEach((h, i) => { h.material.opacity = (1 - 0.9 * prog(t, FIN, FIN + 0.5)) * 0.32 + 0.34 * Math.max(0, Math.sin(t * 7 - i * 0.42)); });
  const o = new THREE.Object3D(); for (let i = 0; i < 420; i++) { const a = alea(i) * TAU + t * (0.5 + alea(i + 5)), r = 3 + 3.8 * alea(i + 9), y0 = p.y + 7 - ((alea(i + 20) * 14 + t * (2.4 + 2 * alea(i + 30)) + p.y) % 14 + 14) % 14; o.position.set(Math.sin(a) * r, y0, Math.cos(a) * r); o.rotation.set(t * 2.4 + i, t * 1.7 + i * 2, i); o.scale.setScalar(o.position.distanceTo(p) < 5.2 || t > FIN + 0.5 ? 0.0001 : 0.5 + 0.7 * alea(i + 40)); o.updateMatrix(); O.mech.setMatrixAt(i, o.matrix); } O.mech.instanceMatrix.needsUpdate = true;
  const q = saut(t, FIN + 0.3, 80, 11); O.logo.visible = t > FIN + 0.3; O.logo.position.set(-0.42, BAS - 2.0, 0.8); O.logo.rotation.y = (1 - q) * 3.6 + 0.13 * Math.sin((t - FIN) * 1.4); O.logo.scale.setScalar(Math.max(0.001, q)); }
function draw(ctx, u, t) {
  vol(PLANS, t); scene(t); image(ctx, t, { eclat: 0.24, ombre: 'rgba(8,3,2,.6)' });
  { const g = ctx.createLinearGradient(0, 0, 0, 760); const o = 0.78 * (1 - prog(t, FIN - 0.1, FIN + 0.3)); g.addColorStop(0, `rgba(14,6,5,${o})`); g.addColorStop(0.55, `rgba(14,6,5,${o * 0.72})`); g.addColorStop(1, 'rgba(14,6,5,0)'); ctx.globalCompositeOperation = 'source-over'; ctx.fillStyle = g; ctx.fillRect(0, 0, W, 760); }
  calqueTitres(ctx, t);
  bloc(ctx, t, FIN + 0.75, 1112, (c) => bouton(c, 'Réservez sur Planity ↗', G, C.rouge, '#fff', t, 54)); bloc(ctx, t, FIN + 0.95, 1240, (c) => text(c, '36 rue des Fourbisseurs, Avignon', 0, 0, font(40, 700, G), C.creme, 'center'));
  etiquette(ctx, 'Maquette il4n Studio · non publiée', G); sousTitres(ctx, t, SUBS, { police: G, fond: '#1a0f0d', cle: C.or });
}
M.film({ fonts: [font(100, 700, A), font(100, 400, G), font(100, 700, G)], images: { logo: 'assets/logo.png' }, hits: [], samples: flou(PLANS), init, draw });
