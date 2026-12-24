// « Dominos » : un mauvais horaire fait tout tomber, puis tout se relève. Un geste : renverser / relever.
// Les dominos grandissent le long d'un chemin qui, vu d'en haut, dessine une coche.
import { M, THREE, W, H, E, X, v3, alea, saut, col, mix, toile, mat, plat, mesh, groupe, monde, soleil, travel, flou, titres, calqueTitres, image, etiquette, sousTitres, bloc, bouton, rrect, prog, lerp, clamp, bump, font, text, TAU } from './lib/kit.js';
import { SUBS } from './subs.js';
import { V, MOTS } from './voix.js';
const A = 'Int', B = 'Titre', C = { fond: '#FFC319', encre: '#17130c', blanc: '#FFFDF6', rouge: '#E8321F', vert: '#0E9F5B', creme: '#FFF1C9' }, O = {}, N = 22;
const T = V.map((v) => v[0]), dit = (m, d) => MOTS.find(([w]) => w.startsWith(m))?.[1] ?? d;
const STOP = T[4], RE = STOP + 0.28, FIN = T[6] - 0.1, CLE = [0, 9, 15, 21], VERIF = [dit('horaires', T[5] + 0.2), dit('photos', T[5] + 0.9), dit('téléphone', T[5] + 1.6)], COCHE = dit('vérifiez', T[5] + 2);
const chemin = new THREE.CatmullRomCurve3([[-5.0, -1.2], [-3.6, 0.9], [-2.1, 2.7], [-0.75, 1.75], [1.2, -1.0], [3.3, -4], [5.6, -7.2]].map(([x, z]) => v3(x, 0, z)), false, 'catmullrom', 0.35);
const D = []; { let s = 0.15; const L = chemin.getLength(); for (let i = 0; i < N; i++) { const h = 0.62 * 1.068 ** i, u = Math.min(1, s / L); D.push({ h, p: chemin.getPointAt(u), d: chemin.getTangentAt(u).setY(0).normalize() }); s += 0.47 * h; } }
// heure de chute de chaque domino : les dominos clés tombent sur les mots
const REP = [[0, -0.12], [3, dit('horaire', 0.9)], [CLE[1], T[1] + 0.35], [CLE[2], T[2] + 0.3], [CLE[3], T[3] + 0.42]];
const quand = (i) => { let k = 0; while (k < REP.length - 2 && i > REP[k + 1][0]) k++; return lerp(REP[k][1], REP[k + 1][1], (i - REP[k][0]) / (REP[k + 1][0] - REP[k][0])); };
const front0 = (t) => { let k = 0; while (k < REP.length - 2 && t > REP[k + 1][1]) k++; return clamp(lerp(REP[k][0], REP[k + 1][0], (t - REP[k][1]) / (REP[k + 1][1] - REP[k][1])), 0, N - 1); };
const front = (t) => { let s = 0; for (let j = -4; j <= 4; j++) s += front0(t + j * 0.09); return s / 9; };
const releve = (i) => RE + (N - 1 - i) * 0.038;
const lieu = (w) => { const i = Math.min(N - 2, Math.floor(w)), k = w - i, a = D[i], b = D[i + 1]; return { p: a.p.clone().lerp(b.p, k), d: a.d.clone().lerp(b.d, k).normalize(), h: lerp(a.h, b.h, k) }; };
const suit = (t, av, cote, ht, dist) => { const { p, d, h } = lieu(front(t)), s = v3(d.z, 0, -d.x).multiplyScalar(-1); return { p: p.clone().addScaledVector(d, av * h * dist).addScaledVector(s, cote * h * dist).add(v3(0, ht * h * dist, 0)), c: p.clone().addScaledVector(d, 0.55 * h).add(v3(0, 0.72 * h, 0)), g: p.clone().addScaledVector(d, 0.1 * h).add(v3(0, 0.6 * h, 0)) }; };
const PLANS = [
  { t: -9, d: 0, f: (t) => ({ ...suit(t, -2.6, 2.3, 1.7, 1 + 0.1 * t), z: -0.06 }) },
  { t: T[1], d: 0.7, f: (t) => ({ ...suit(t, -2.3, 2.9, 1.9, 1.0), z: 0.05 }) },
  { t: T[2], d: 0.5, f: (t) => ({ ...suit(t, -2.7, 1.5, 2.2, 0.95), z: -0.07 }) },
  { t: T[3], d: 0.6, f: (t) => ({ ...suit(t, -2.5, 2.2, 1.5, 1.2), z: 0.04 }) },
  { t: STOP + 0.1, d: 0.5, f: (t) => { const q = E.inOutSine(prog(t, STOP, T[5])); return { p: v3(lerp(-1, -4.5, q), lerp(5.4, 4.2, q), lerp(8.5, 10.5, q)), c: v3(lerp(2.2, -0.2, q), 1.2, lerp(-3.5, -0.8, q)), g: v3(lerp(1.4, -0.6, q), 1.2, lerp(-3, -0.8, q)), z: -0.04 * (1 - q) }; } },
  { t: T[5] + 0.1, d: 0.8, f: (t) => { const q = prog(t, T[5], COCHE); return { p: v3(lerp(-0.7, 0.7, q), 4.6, 12.2 - 0.6 * q), c: v3(0, 3.15, 1), z: 0.03 - 0.05 * q }; } },
  { t: COCHE + 0.2, d: 1.1, f: (t) => { const q = prog(t, COCHE, FIN); return { p: v3(0.6, lerp(26, 24.6, q), lerp(5.5, 5.2, q)), c: v3(0.45, 0, -2.4), z: 0.03 * Math.sin(t * 1.4) }; } },
  { t: FIN, d: 1.0, f: (t) => ({ p: v3(0.35 + 0.3 * Math.sin(t), 14.5, 19.5), c: v3(0.3, 6.2, -2.4), z: 0 }) }];

const face = (fond, f) => toile(512, 1024, (g) => { g.fillStyle = fond; g.fillRect(0, 0, 512, 1024); g.lineJoin = g.lineCap = 'round'; f(g); });
const ecrit = (g, s, y, sz, c, p = B) => text(g, s, 256, y, font(sz, p === B ? 400 : 800, p), c, 'center');
const pastille = (g, x, y, r, c) => { g.fillStyle = c; g.beginPath(); g.arc(x, y, r, 0, TAU); g.fill(); };
const coche = (g, x, y, r, c = C.vert) => { pastille(g, x, y, r, c); g.strokeStyle = '#fff'; g.lineWidth = r * 0.26; g.beginPath(); g.moveTo(x - r * 0.42, y + r * 0.02); g.lineTo(x - r * 0.1, y + r * 0.36); g.lineTo(x + r * 0.46, y - r * 0.34); g.stroke(); };
const horloge = (g, x, y, r, c, a, b) => { g.strokeStyle = c; g.lineWidth = r * 0.16; g.beginPath(); g.arc(x, y, r, 0, TAU); g.stroke(); g.beginPath(); g.moveTo(x + Math.cos(b) * r * 0.62, y + Math.sin(b) * r * 0.62); g.lineTo(x, y); g.lineTo(x + Math.cos(a) * r * 0.42, y + Math.sin(a) * r * 0.42); g.stroke(); };
const visage = (g, y, c, joie) => { pastille(g, 196, y, 24, c); pastille(g, 316, y, 24, c); g.strokeStyle = c; g.lineWidth = 22; g.beginPath(); if (joie) g.arc(256, y + 60, 78, 0.25, Math.PI - 0.25); else g.arc(256, y + 175, 78, Math.PI + 0.35, -0.35); g.stroke(); };
function faces() {
  const F = {};
  F.avant = [face(C.blanc, (g) => { horloge(g, 256, 300, 135, C.encre, 0.5, -1.57); ecrit(g, 'OUVERT', 610, 104, C.vert); ecrit(g, '20 h', 760, 130, C.encre); g.strokeStyle = C.rouge; g.lineWidth = 34; g.beginPath(); g.moveTo(90, 800); g.lineTo(420, 640); g.stroke(); ecrit(g, 'FAUX', 920, 84, C.rouge); }),
    face(C.blanc, (g) => { visage(g, 270, C.encre, true); ecrit(g, 'J’ARRIVE', 620, 92, C.encre); g.strokeStyle = C.rouge; g.lineWidth = 34; g.beginPath(); g.moveTo(110, 790); g.lineTo(390, 790); g.moveTo(310, 710); g.lineTo(395, 790); g.lineTo(310, 870); g.stroke(); }),
    face(C.rouge, (g) => { g.strokeStyle = C.blanc; g.lineWidth = 12; g.beginPath(); g.moveTo(256, 170); g.lineTo(90, 400); g.moveTo(256, 170); g.lineTo(422, 400); g.stroke(); g.fillStyle = C.blanc; rrect(g, 40, 390, 432, 230, 30); g.fill(); ecrit(g, 'FERMÉ', 545, 108, C.rouge); visage(g, 760, C.blanc, false); }),
    face(C.encre, (g) => { ecrit(g, 'CHEZ', 280, 128, C.fond); ecrit(g, 'UN', 440, 150, C.blanc); ecrit(g, 'AUTRE', 600, 122, C.blanc); g.strokeStyle = C.rouge; g.lineWidth = 46; g.beginPath(); g.moveTo(90, 790); g.lineTo(400, 790); g.moveTo(300, 690); g.lineTo(408, 790); g.lineTo(300, 890); g.stroke(); })];
  F.apres = [face(C.blanc, (g) => { horloge(g, 256, 300, 135, C.vert, 2.1, -1.57); ecrit(g, 'HORAIRES', 580, 78, C.encre); coche(g, 256, 780, 120); }),
    face(C.blanc, (g) => { g.fillStyle = C.vert; rrect(g, 86, 200, 340, 250, 40); g.fill(); rrect(g, 190, 150, 132, 90, 20); g.fill(); pastille(g, 256, 325, 86, C.blanc); pastille(g, 256, 325, 52, C.vert); ecrit(g, 'PHOTOS', 590, 96, C.encre); coche(g, 256, 780, 120); }),
    face(C.blanc, (g) => { g.fillStyle = C.vert; rrect(g, 156, 120, 200, 330, 36); g.fill(); g.fillStyle = C.blanc; rrect(g, 178, 160, 156, 230, 12); g.fill(); pastille(g, 256, 420, 15, C.blanc); ecrit(g, 'TÉLÉ-', 560, 96, C.encre); ecrit(g, 'PHONE', 660, 96, C.encre); coche(g, 256, 830, 105); }),
    face(C.vert, (g) => { visage(g, 260, C.blanc, true); g.fillStyle = C.blanc; rrect(g, 34, 520, 444, 220, 30); g.fill(); ecrit(g, 'OUVERT', 668, 94, C.vert); })];
  return F;
}
const points = (a, b, fond, enc) => face(fond, (g) => { g.strokeStyle = enc; g.lineWidth = 10; g.beginPath(); g.moveTo(70, 512); g.lineTo(442, 512); g.stroke(); const P = { 1: [[0, 0]], 2: [[-1, -1], [1, 1]], 3: [[-1, -1], [0, 0], [1, 1]], 4: [[-1, -1], [1, -1], [-1, 1], [1, 1]], 5: [[-1, -1], [1, -1], [0, 0], [-1, 1], [1, 1]], 6: [[-1, -1], [1, -1], [-1, 0], [1, 0], [-1, 1], [1, 1]] }; P[a].forEach(([x, y]) => pastille(g, 256 + x * 128, 256 + y * 128, 46, enc)); P[b].forEach(([x, y]) => pastille(g, 256 + x * 128, 768 + y * 128, 46, enc)); });

function init() {
  const S = monde({ fond: C.fond, brume: [C.fond, 26, 70], reflets: ['#ffffff', '#ffe9a8', '#c98a10'], expo: 1.0 }); S.environmentIntensity = 0.55;
  soleil('#fff3d8', 3.1, [-7, 13, 5], 12); S.add(new THREE.HemisphereLight('#fff8e2', '#e2a010', 1.1));
  const sol = mesh(new THREE.PlaneGeometry(160, 160), mat('#ffbe12', 0.85), 0, 0, 0); sol.rotation.x = -Math.PI / 2; sol.castShadow = false; S.add(sol); O.F = faces();
  // la coche peinte au sol, qui se trace quand tout est relevé
  const n = 120, p = [], ix = []; for (let i = 0; i <= n; i++) { const u = (i / n) * 0.965, q = chemin.getPointAt(u), d = chemin.getTangentAt(u), l = lerp(0.75, 1.5, u); p.push(q.x + d.z * l, 0.015, q.z - d.x * l, q.x - d.z * l, 0.015, q.z + d.x * l); if (i < n) ix.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(ix); g.computeVertexNormals(); O.trait = mesh(g, mat(C.vert, 0.8, 0, { side: THREE.DoubleSide }), 0, 0, 0); O.trait.castShadow = false; O.n = n; S.add(O.trait);
  const boite = new THREE.BoxGeometry(1, 1, 1);
  O.dom = D.map(({ h, p, d }, i) => { const k = CLE.indexOf(i), ep = 0.15 * h, la = 0.56 * h, pv = groupe(), noir = i % 2, c = noir ? C.encre : C.blanc, enc = noir ? C.fond : C.encre;
    const te = k < 0 ? points(1 + Math.floor(alea(i) * 6), 1 + Math.floor(alea(i + 9) * 6), c, enc) : O.F.avant[k], mf = mat('#fff', 0.32, 0, { map: te }), mc = mat(k < 0 ? (noir ? '#2b2417' : '#efe4c6') : [C.blanc, C.blanc, '#b52213', '#2b2417'][k], 0.4), m = mesh(boite, [mc, mc, mc, mc, mf, mf], 0, h / 2, -ep / 2); m.scale.set(la, h, ep); pv.add(m); pv.position.copy(p).addScaledVector(d, ep / 2); const o = groupe(); pv.rotation.order = 'YXZ'; pv.rotation.y = Math.atan2(d.x, d.z); S.add(pv); return { pv, mf, mc, m, k, vert: [C.vert, C.vert, C.vert, '#0b7a45'][k] || (noir ? '#2b2417' : '#efe4c6') }; });
  // le client : un pion rouge à petits yeux
  const r = mat(C.rouge, 0.3), pr = [[0, 0], [0.34, 0], [0.36, 0.08], [0.24, 0.2], [0.15, 0.55], [0.2, 0.66], [0, 0.68]].map(([x, y]) => new THREE.Vector2(x, y)), te = mesh(new THREE.SphereGeometry(0.27, 28, 20), r, 0, 0.86, 0); O.yeux = [-1, 1].map((k) => groupe(mesh(new THREE.SphereGeometry(0.075, 14, 10), mat('#fff', 0.3), 0.1 * k, 0.92, 0.22), mesh(new THREE.SphereGeometry(0.038, 12, 8), mat('#111', 0.2), 0.105 * k, 0.92, 0.285)));
  O.client = groupe(mesh(new THREE.LatheGeometry(pr, 32), r), te, ...O.yeux); S.add(O.client);
  const n2 = C.encre, ro = '#D62412', ve = '#077A43';
  titres([['Un mauvais', 104, 76, 270, n2, -1, T[1] - 0.3], ['horaire', 138, 76, 412, ro, -1, T[1] - 0.26], ['sur Google…', 92, 76, 526, n2, -1, T[1] - 0.22], ['Il se déplace.', 96, 76, 290, n2, T[1], T[2] - 0.2], ['Porte', 130, 76, 300, n2, T[2], T[3] - 0.24], ['fermée.', 150, 76, 452, ro, T[2] + 0.14, T[3] - 0.2], ['Il va chez', 104, 76, 280, n2, T[3], STOP - 0.28], ['un autre.', 128, 76, 412, ro, T[3] + 0.25, STOP - 0.25], ['STOP !', 210, 76, 400, ro, STOP, T[5] - 0.25], ['On relève tout.', 96, 76, 530, n2, dit('relève', STOP + 0.7) - 0.1, T[5] - 0.22], ['Horaires', 124, 76, 290, ve, VERIF[0], COCHE - 0.2], ['Photos', 124, 76, 420, ve, VERIF[1], COCHE - 0.16], ['Téléphone', 124, 76, 550, ve, VERIF[2], COCHE - 0.12], ['À vérifier', 116, 76, 280, n2, COCHE, FIN - 0.22], ['aujourd’hui.', 116, 76, 408, ve, COCHE + 0.25, FIN - 0.18]],
    { police: B, graisse: 400, tranche: '#fff6d8', epais: 5, pose: (k, s, t, i) => ({ rx: -1.5 * (1 - k) + 1.6 * s, y: -0.35 * s, rz: 0.012 * Math.sin(t * 2 + i), e: 0.6 + 0.4 * k, o: clamp(k * 3) * (1 - s) }) });
}
function scene(t) {
  D.forEach((q, i) => { const o = O.dom[i], t0 = quand(i), du = 0.2 + 0.09 * q.h, rep = i === N - 1 ? Math.PI / 2 : 1.17, c = E.inQuad(clamp((t - t0) / du)), reb = t > t0 + du ? 0.05 * Math.exp(-(t - t0 - du) * 11) * Math.abs(Math.sin((t - t0 - du) * 24)) : 0, tr = releve(i), up = t < tr ? 0 : saut(t, tr, 150, 11);
    let a = rep * c - reb; a = lerp(a, 0, up); if (t < t0) a = 0.02 * Math.sin(t * 17 + i) * bump(t, t0 - 0.08, 0.16); if (t > STOP && t < tr) a += 0.02 * Math.sin(t * 60 + i) * prog(t, STOP + 0.05, STOP + 0.2); const vague = t > COCHE ? bump(t, COCHE + 0.35 + i * 0.035, 0.4) : 0; o.pv.position.y = 0.55 * vague * q.h * 0.4 + (i === N - 1 && a > 1.4 ? 0.02 : 0); o.pv.rotation.x = a + 0.12 * vague;
    if (o.k >= 0) { const ap = t > tr + 0.02, tx = (ap ? O.F.apres : O.F.avant)[o.k]; if (o.mf.map !== tx) { o.mf.map = tx; o.mf.needsUpdate = true; } } if (o.k >= 0 && o.k < 3) { const k0 = VERIF[o.k], v = saut(t, k0 - 0.12, 120, 13) * (1 - E.inOutCubic(prog(t, COCHE - 0.05, COCHE + 0.5))), b = q.p.clone().addScaledVector(q.d, 0.075 * q.h), y0 = Math.atan2(q.d.x, q.d.z); // la carte vérifiée saute de la file et se présente
      b.y = o.pv.position.y; b.lerp(v3([-1.36, 0, 1.36][o.k], 2.35 + 0.12 * Math.sin(t * 2.6 + o.k), 3.4), v); o.pv.position.copy(b); o.pv.scale.setScalar(lerp(1, 1.95 / q.h, v)); o.pv.rotation.y = y0 + (TAU - y0) * v + 0.1 * v * Math.sin(t * 2.2 + o.k); o.pv.rotation.x = lerp(o.pv.rotation.x, -0.08, v); } o.mc.color.copy(t > tr && o.k >= 0 ? col(o.vert) : col(o.k < 0 ? o.vert : [C.blanc, C.blanc, '#b52213', '#2b2417'][o.k])); });
  O.trait.geometry.setDrawRange(0, Math.floor(O.n * E.inOutCubic(prog(t, COCHE - 0.1, COCHE + 0.75))) * 6); O.trait.visible = t > COCHE - 0.05;
  // le client sautille à côté des dominos, bute sur la porte, s'en va, puis revient
  const cote = (w, l) => { const { p, d, h } = lieu(clamp(w, 0, N - 1)); return { p: p.clone().add(v3(-d.z * l, 0, d.x * l)), d, h }; }, m = O.client, s = 0.86; let p, dir, vit = 1;
  if (t < T[2] + 0.1) { const w = lerp(4, CLE[2] - 1.2, E.inOutSine(prog(t, 0.3, T[2] + 0.1))), q = cote(w, 1.25); p = q.p; dir = q.d; }
  else if (t < STOP + 0.4) { const a = cote(CLE[2] - 1.2, 1.25), k = E.inCubic(prog(t, T[3] + 0.1, STOP + 0.1)); vit = k > 0 && k < 1 ? 1 : 0; p = a.p.clone().add(v3(4.5 * k, 0, 1.6 * k)); dir = k > 0 ? v3(1, 0, 0.35) : a.d; }
  else { const b = cote(N - 2.2, 2.2).p, k = E.inOutSine(prog(t, STOP + 0.4, T[5] + 0.5)), a = v3(7.5, 0, 3); p = a.lerp(b, k); vit = 1; dir = k < 1 ? v3(-0.6, 0, -1) : v3(0, 0, 1); }
  const sa = Math.abs(Math.sin(t * 8.4)) * vit, ch = bump(t, T[2] + 0.28, 0.4); m.position.set(p.x, 0.42 * sa, p.z); m.rotation.y = Math.atan2(dir.x, dir.z); m.rotation.x = -0.45 * ch; m.rotation.z = 0.12 * Math.sin(t * 8.4) * vit; const ec = 1 + 0.12 * (sa - 0.5) * vit - 0.25 * ch; m.scale.set(s / Math.sqrt(ec), s * ec, s / Math.sqrt(ec));
}
function draw(ctx, u, t) {
  travel(PLANS, t); scene(t); const ch = [CLE[1], CLE[2], CLE[3]].reduce((s, i) => s + Math.exp(-Math.max(0, t - quand(i) - 0.35) * 9) * (t > quand(i) + 0.35 ? 1 : 0) * (i === 21 ? 0.12 : 0.04), 0); X.cam.position.y += ch * Math.sin(t * 70); X.cam.updateMatrixWorld();
  image(ctx, t, { eclat: 0.04, ombre: 'rgba(150,70,0,.28)' });
  { const f = prog(t, FIN, FIN + 0.35), g = ctx.createLinearGradient(0, 0, 0, 700); g.addColorStop(0, 'rgba(255,198,34,1)'); g.addColorStop(0.6, 'rgba(255,198,34,.88)'); g.addColorStop(1, 'rgba(255,200,40,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, 700); if (f) { ctx.save(); ctx.globalAlpha = f; const q = ctx.createLinearGradient(0, 500, 0, 1080); q.addColorStop(0, C.fond); q.addColorStop(1, 'rgba(255,195,25,0)'); ctx.fillStyle = q; ctx.fillRect(0, 0, W, 1080); ctx.restore(); } }
  if (t > STOP && t < STOP + 0.16) { ctx.fillStyle = `rgba(255,255,255,${0.75 * (1 - prog(t, STOP, STOP + 0.16))})`; ctx.fillRect(0, 0, W, H); }
  calqueTitres(ctx, t);
  // fin : le guide, puis le message privé
  bloc(ctx, t, FIN + 0.1, 400, (c) => { c.rotate(-0.035 + 0.012 * Math.sin(t * 2)); c.shadowColor = 'rgba(120,60,0,.4)'; c.shadowBlur = 30; c.shadowOffsetY = 14; c.fillStyle = C.blanc; rrect(c, -390, -190, 780, 380, 34); c.fill(); c.shadowColor = 'transparent'; text(c, 'GUIDE GRATUIT', 0, -88, font(62, 400, B), C.rouge, 'center'); text(c, 'Les 5 erreurs', 0, 18, font(74, 800, A), C.encre, 'center'); text(c, 'sur votre fiche Google', 0, 100, font(58, 800, A), C.encre, 'center'); });
  bloc(ctx, t, T[7] - 0.05, 730, (c) => bouton(c, 'Écrivez-moi en privé', A, C.encre, '#fff', t, 60)); bloc(ctx, t, T[7] + 0.3, 880, (c) => text(c, 'il4n Studio', 0, 0, font(64, 400, B), C.encre, 'center'));
  sousTitres(ctx, t, SUBS, { police: A, fond: '#17130c', cle: '#FFC319' });
}
M.film({ fonts: [font(100, 600, A), font(100, 800, A), font(100, 400, B)], images: {}, hits: [], samples: flou(PLANS), init, draw });
