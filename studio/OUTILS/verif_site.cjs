#!/usr/bin/env node
/* IL4N · contrôle automatique d'un site vitrine (l'équivalent de verif_print.py pour le web).
   Usage : NODE_PATH=$(npm root -g) node verif_site.cjs chemin/vers/SITE/index.html [--rapport rapport.md] [--captures dossier] [--en-ligne]
   --en-ligne : le site va être publié → le « noindex » et le mode maquette deviennent des ERREURS.
   Sortie : liste OK / ATTENTION / ERREUR + note sur 100. Code de sortie 1 s'il reste une ERREUR. */
const fs = require('fs'), path = require('path'), http = require('http');
const { chromium, devices } = require('playwright');

const args = process.argv.slice(2);
const fichier = args.find(a => !a.startsWith('--') && /\.html?$/i.test(a));
if (!fichier || !fs.existsSync(fichier)) { console.error('Usage : node verif_site.cjs SITE/index.html [--rapport r.md] [--captures dossier] [--en-ligne]'); process.exit(2); }
const opt = n => { const i = args.indexOf(n); return i >= 0 ? args[i + 1] : null; };
const enLigne = args.includes('--en-ligne');
const racine = path.dirname(path.resolve(fichier)), page0 = path.basename(fichier);

// --- petit serveur local (comme en ligne : chemins relatifs, polices, images) ---
const types = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.avif': 'image/avif', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.json': 'application/json', '.xml': 'application/xml', '.txt': 'text/plain', '.ico': 'image/x-icon', '.mp4': 'video/mp4' };
const serveur = http.createServer((q, r) => {
  let p = decodeURIComponent(q.url.split('?')[0]); if (p.endsWith('/')) p += 'index.html';
  let f = path.join(racine, p); if (!f.startsWith(racine)) { r.writeHead(403); return r.end(); }
  if (!fs.existsSync(f) && fs.existsSync(f + '.html')) f += '.html';
  if (q.method !== 'GET' || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'content-type': types[path.extname(f).toLowerCase()] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
});

const res = []; // {niv:'ok'|'att'|'err', cat, msg}
const info = (cat, msg) => res.push({ niv: enLigne ? 'att' : 'info', cat, msg });
const ok = (cat, msg) => res.push({ niv: 'ok', cat, msg }), att = (cat, msg) => res.push({ niv: 'att', cat, msg }), err = (cat, msg) => res.push({ niv: 'err', cat, msg });
const ko = (n, x) => `${x} ${n > 1 ? 'éléments' : 'élément'}`;

(async () => {
  await new Promise(r => serveur.listen(0, '127.0.0.1', r));
  const base = `http://127.0.0.1:${serveur.address().port}/`, url = base + page0;
  const nav = await chromium.launch();

  // ================= ORDINATEUR =================
  const ctx = await nav.newContext({ viewport: { width: 1440, height: 900 } });
  const pg = await ctx.newPage();
  const erreursJS = [], reqs = [], manquants = [];
  pg.on('pageerror', e => erreursJS.push(e.message));
  pg.on('console', m => { if (m.type() === 'error') erreursJS.push(m.text()); });
  pg.on('response', async r => { const u = r.url(); if (!u.startsWith(base)) return; if (r.status() >= 400) manquants.push(u.replace(base, '')); else { try { reqs.push({ u: u.replace(base, ''), o: (await r.body()).length, t: r.request().resourceType() }); } catch (_) {} } });
  await pg.addInitScript(() => {
    window.__lcp = 0; window.__cls = 0;
    new PerformanceObserver(l => { for (const e of l.getEntries()) window.__lcp = e.startTime; }).observe({ type: 'largest-contentful-paint', buffered: true });
    new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) window.__cls += e.value; }).observe({ type: 'layout-shift', buffered: true });
  });
  await pg.goto(url, { waitUntil: 'networkidle' });
  await pg.waitForTimeout(600);

  const d = await pg.evaluate(() => {
    const q = s => document.querySelector(s), qa = s => [...document.querySelectorAll(s)];
    const meta = n => (q(`meta[name="${n}"]`) || q(`meta[property="${n}"]`) || {}).content || null;
    const vh = innerHeight;
    // contraste WCAG
    const rgba = c => { const m = (c || '').match(/[\d.]+/g); return m ? { r: +m[0], g: +m[1], b: +m[2], a: m[3] === undefined ? 1 : +m[3] } : null; };
    const lumi = o => { const [r, g, b] = [o.r, o.g, o.b].map(v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }); return .2126 * r + .7152 * g + .0722 * b; };
    // fond réel : on empile les fonds (semi-transparents compris) jusqu'au premier fond opaque ; image de fond → on ne juge pas
    const fond = el => { const couches = []; while (el) { const s = getComputedStyle(el); if (s.backgroundImage !== 'none') return null;
        const c = rgba(s.backgroundColor); if (c && c.a > 0) { couches.push(c); if (c.a >= .99) break; } el = el.parentElement; }
      let f = { r: 255, g: 255, b: 255 }; couches.reverse().forEach(c => { f = { r: c.r * c.a + f.r * (1 - c.a), g: c.g * c.a + f.g * (1 - c.a), b: c.b * c.a + f.b * (1 - c.a) }; }); return f; };
    const contrastes = [];
    qa('body *').forEach(el => {
      if ((!el.offsetParent && getComputedStyle(el).position !== 'fixed') || el.closest('[aria-hidden=true]')) return;
      const t = [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent.trim()).join(' ').trim(); if (t.length < 2) return;
      const s = getComputedStyle(el); if (s.visibility === 'hidden' || +s.opacity < .5) return;
      const c0 = rgba(s.color), f = fond(el); if (!c0 || !f) return;
      const c = { r: c0.r * c0.a + f.r * (1 - c0.a), g: c0.g * c0.a + f.g * (1 - c0.a), b: c0.b * c0.a + f.b * (1 - c0.a) }, lc = lumi(c), lf = lumi(f);
      const r = (Math.max(lc, lf) + .05) / (Math.min(lc, lf) + .05), px = parseFloat(s.fontSize), gros = px >= 24 || (px >= 18.66 && +s.fontWeight >= 700);
      if (r < (gros ? 3 : 4.5)) contrastes.push(`« ${t.slice(0, 40)} » (${r.toFixed(2)}:1)`);
    });
    const ld = qa('script[type="application/ld+json"]').map(s => { try { return JSON.parse(s.textContent); } catch (e) { return { __erreur: e.message }; } });
    const ids = new Set(qa('[id]').map(e => e.id));
    return {
      lang: document.documentElement.lang, titre: document.title, desc: meta('description'), robots: meta('robots'), viewport: meta('viewport'),
      canon: (q('link[rel=canonical]') || {}).href || null, og: { t: meta('og:title'), d: meta('og:description'), i: meta('og:image'), u: meta('og:url') },
      icone: !!q('link[rel~=icon]'), h1: qa('h1').map(h => h.textContent.trim()),
      titres: qa('h1,h2,h3,h4,h5,h6').map(h => +h.tagName[1]), ld,
      images: qa('img').map(i => { const r = i.getBoundingClientRect(); return { src: i.getAttribute('src'), alt: i.getAttribute('alt'), nw: i.naturalWidth, w: r.width, haut: r.top + scrollY, lazy: i.loading === 'lazy', dims: i.hasAttribute('width') && i.hasAttribute('height') }; }),
      liens: qa('a[href]').map(a => ({ h: a.getAttribute('href'), t: (a.textContent || a.getAttribute('aria-label') || (a.querySelector('img') || {}).alt || '').trim(), blank: a.target === '_blank', rel: a.rel })),
      ids: [...ids], vh,
      formulaires: qa('form').map(f => ({ nom: f.getAttribute('name'), netlify: f.hasAttribute('data-netlify') || f.hasAttribute('netlify'), traite: !!f.querySelector('input[type=hidden][name=form-name]'), miel: f.getAttribute('netlify-honeypot') || (f.querySelector('[name=bot-field]') && !f.hasAttribute('data-netlify') ? 'bot-field' : null), maquette: f.hasAttribute('data-maquette'), sansServeur: f.hasAttribute('data-sans-serveur'), action: f.getAttribute('action'),
        sansLib: [...f.elements].filter(e => /^(INPUT|SELECT|TEXTAREA)$/.test(e.tagName) && !/^(hidden|submit|button)$/.test(e.type) && !e.classList.contains('cache-robot') && !e.closest('.cache-robot') && !(e.labels && e.labels.length) && !e.getAttribute('aria-label')).map(e => e.name || e.type),
        fichiers: [...f.querySelectorAll('input[type=file]')].map(i => i.name), tel: !!f.querySelector('input[type=tel]') })),
      boutonsSansNom: qa('button,[role=button]').filter(b => !(b.textContent.trim() || b.getAttribute('aria-label') || b.title)).length,
      contrastes, debord: document.documentElement.scrollWidth - innerWidth,
      polices: [...document.fonts].map(f => f.display), fontsOK: document.fonts.status,
      lcp: window.__lcp, cls: window.__cls,
    };
  });

  // ---- RÉFÉRENCEMENT ----
  const C = 'Référencement';
  d.lang ? ok(C, `langue déclarée (${d.lang})`) : err(C, 'pas de langue : <html lang="fr">');
  const lt = (d.titre || '').length;
  if (!lt) err(C, 'pas de <title>'); else if (lt < 30 || lt > 70) att(C, `titre de ${lt} caractères (idéal 30–65) : « ${d.titre} »`); else ok(C, `titre ${lt} caractères`);
  const ld_ = (d.desc || '').length;
  if (!ld_) err(C, 'pas de meta description'); else if (ld_ < 70 || ld_ > 165) att(C, `description de ${ld_} caractères (idéal 120–160)`); else ok(C, `description ${ld_} caractères`);
  d.h1.length === 1 ? ok(C, 'un seul H1') : err(C, `${d.h1.length} H1 (il en faut exactement 1)`);
  const saut = d.titres.findIndex((n, i) => i && n > d.titres[i - 1] + 1);
  saut < 0 ? ok(C, 'titres dans l\'ordre (H1 → H2 → H3)') : att(C, `niveau de titre sauté (H${d.titres[saut - 1]} → H${d.titres[saut]})`);
  if (d.robots && /noindex/i.test(d.robots)) (enLigne ? err : info)(C, 'noindex présent : Google ignorera le site' + (enLigne ? '' : ' (normal pour une maquette, à retirer à la mise en ligne)')); else ok(C, 'indexable par Google');
  d.canon ? ok(C, 'adresse canonique') : info(C, 'pas de <link rel="canonical"> (à ajouter quand le nom de domaine est connu)');
  if (!d.og.t || !d.og.d || !d.og.i) att(C, 'aperçu de partage incomplet (og:title / og:description / og:image)');
  else if (!/^https?:\/\//.test(d.og.i)) info(C, 'og:image doit être une adresse complète (https://…) pour s\'afficher sur Facebook/WhatsApp');
  else ok(C, 'aperçu de partage complet');
  d.icone ? ok(C, 'icône d\'onglet') : att(C, 'pas d\'icône d\'onglet (favicon)');
  if (!d.ld.length) err(C, 'pas de données structurées (JSON-LD LocalBusiness)');
  d.ld.forEach(j => {
    if (j.__erreur) return err(C, 'JSON-LD illisible : ' + j.__erreur);
    const t = j['@type']; if (/^(FAQPage|WebSite|WebPage|BreadcrumbList|ItemList|Product|Event|Article)$/.test(t)) return ok(C, `JSON-LD ${t}`);
    const manque = ['name', 'telephone', 'address'].filter(k => !j[k]);
    manque.length ? att(C, `JSON-LD ${t} : manque ${manque.join(', ')}`) : ok(C, `JSON-LD ${t} (nom, téléphone, adresse)`);
    ['openingHoursSpecification', 'url', 'image', 'areaServed'].filter(k => !j[k]).forEach(k => info(C, `JSON-LD ${t} : « ${k} » absent (à ajouter si l'info est réelle)`));
  });
  ['robots.txt', 'sitemap.xml'].forEach(f => fs.existsSync(path.join(racine, f)) ? ok(C, f + ' présent') : info(C, `${f} absent (à créer à la mise en ligne)`));

  // ---- IMAGES ----
  const I = 'Images';
  const sansAlt = d.images.filter(i => i.alt === null);
  sansAlt.length ? err(I, `${ko(sansAlt.length, sansAlt.length)} sans attribut alt : ${sansAlt.map(i => i.src).join(', ')}`) : ok(I, 'toutes les images ont un alt');
  const lourdes = [...new Set(reqs.filter(r => r.t === 'image' && r.o > 250e3).map(r => `${r.u} (${Math.round(r.o / 1e3)} Ko)`))];
  lourdes.length ? att(I, 'images lourdes (> 250 Ko, à compresser / WebP) : ' + lourdes.join(', ')) : ok(I, 'aucune image > 250 Ko');
  const surdim = [...new Set(d.images.filter(i => i.w > 0 && i.nw > i.w * 2.5 && i.nw > 600).map(i => `${i.src} (${i.nw}px pour ${Math.round(i.w)}px)`))];
  surdim.length ? att(I, 'images bien plus grandes qu\'affichées : ' + surdim.join(', ')) : ok(I, 'tailles d\'images adaptées');
  const basses = d.images.filter(i => i.haut > d.vh * 1.2 && !i.lazy);
  basses.length ? att(I, `${ko(basses.length, basses.length)} sous la ligne de flottaison sans loading="lazy"`) : ok(I, 'chargement différé des images basses');
  const sansDims = d.images.filter(i => !i.dims);
  sansDims.length ? att(I, `${ko(sansDims.length, sansDims.length)} sans width/height (risque de décalage au chargement)`) : ok(I, 'dimensions des images déclarées');
  const nonWebp = [...new Set(reqs.filter(r => r.t === 'image' && /\.(jpe?g|png)$/i.test(r.u) && r.o > 60e3).map(r => r.u))];
  if (nonWebp.length) att(I, 'à convertir en WebP/AVIF : ' + nonWebp.join(', '));

  // ---- LIENS ----
  const L = 'Liens';
  const ancres = d.liens.filter(l => l.h.startsWith('#') && l.h.length > 1 && !d.ids.includes(l.h.slice(1)));
  ancres.length ? err(L, 'ancres cassées : ' + [...new Set(ancres.map(l => l.h))].join(', ')) : ok(L, 'ancres internes OK');
  const vides = d.liens.filter(l => l.h === '#' && !/logo/i.test(l.t));
  if (vides.length) info(L, `${ko(vides.length, vides.length)} vers « # » (page à créer : ${[...new Set(vides.map(l => l.t))].join(', ')})`);
  const locaux = d.liens.filter(l => !/^(#|https?:|mailto:|tel:|sms:|javascript:)/.test(l.h)).filter(l => { const p = l.h.split(/[?#]/)[0]; const f = path.join(racine, p); return p && !fs.existsSync(f) && !fs.existsSync(f + '.html') && !fs.existsSync(path.join(f, 'index.html')); });
  locaux.length ? err(L, 'fichiers liés introuvables : ' + locaux.map(l => l.h).join(', ')) : ok(L, 'liens locaux OK');
  const tels = [...new Set(d.liens.filter(l => l.h.startsWith('tel:')).map(l => l.h))];
  tels.forEach(t => /^tel:\+\d{8,15}$/.test(t) ? ok(L, `téléphone cliquable ${t}`) : att(L, `format de lien téléphone à corriger : ${t} (attendu tel:+33…)`));
  if (!tels.length) att(L, 'aucun numéro cliquable (tel:)');
  const mails = [...new Set(d.liens.filter(l => l.h.startsWith('mailto:')).map(l => l.h))];
  mails.forEach(m => /^mailto:[^@\s]+@[^@\s]+\.[a-z]{2,}$/i.test(m.split('?')[0]) ? ok(L, `e-mail cliquable ${m.slice(7)}`) : err(L, 'e-mail mal formé : ' + m));
  const blank = d.liens.filter(l => l.blank && !/noopener|noreferrer/.test(l.rel));
  blank.length ? att(L, `${ko(blank.length, blank.length)} target="_blank" sans rel="noopener"`) : ok(L, 'liens externes sûrs');
  const sansTexte = d.liens.filter(l => !l.t);
  if (sansTexte.length) att(L, `${ko(sansTexte.length, sansTexte.length)} sans texte ni aria-label : ${sansTexte.map(l => l.h).join(', ')}`);
  manquants.length ? err(L, 'fichiers demandés mais introuvables (404) : ' + [...new Set(manquants)].join(', ')) : ok(L, 'aucune ressource manquante');

  // ---- FORMULAIRES ----
  const F = 'Formulaires';
  d.formulaires.forEach((f, i) => {
    const n = f.nom || `n°${i + 1}`;
    f.sansServeur ? ok(F, `« ${n} » envoi par WhatsApp / e-mail (data-sans-serveur), sans serveur`) : f.netlify ? ok(F, `« ${n} » branché à Netlify Forms`) : f.traite ? att(F, `« ${n} » : page téléchargée depuis Netlify (attribut data-netlify retiré au déploiement) → le remettre dans la source avant de redéployer`) : err(F, `« ${n} » n'est relié à rien (ajouter name + data-netlify="true")`);
    if (f.netlify && !f.nom) err(F, 'formulaire Netlify sans attribut name');
    f.miel ? ok(F, `« ${n} » anti-spam (champ piège)`) : att(F, `« ${n} » sans champ anti-spam (netlify-honeypot)`);
    if (f.maquette) (enLigne ? err : info)(F, `« ${n} » en mode maquette (data-maquette) : envoi simulé` + (enLigne ? ' → à retirer' : ''));
    if (f.action && f.action.endsWith('.html')) att(F, `« ${n} » action « ${f.action} » : sur Netlify, utiliser l'adresse sans .html`);
    f.sansLib.length ? err(F, `« ${n} » champs sans libellé : ${f.sansLib.join(', ')}`) : ok(F, `« ${n} » tous les champs ont un libellé`);
    if (f.fichiers.length) ok(F, `« ${n} » envoi de photos (${f.fichiers.length} champ(s), 8 Mo max au total)`);
  });
  if (!d.formulaires.length) att(F, 'aucun formulaire de contact / devis');

  // ---- ACCESSIBILITÉ ----
  const A = 'Accessibilité';
  d.boutonsSansNom ? err(A, `${d.boutonsSansNom} bouton(s) sans nom (texte ou aria-label)`) : ok(A, 'tous les boutons ont un nom');
  d.contrastes.length ? att(A, `${d.contrastes.length} texte(s) peu contrasté(s) : ${d.contrastes.slice(0, 40).join(' · ')}${d.contrastes.length > 6 ? '…' : ''}`) : ok(A, 'contrastes de texte suffisants');

  // ---- PERFORMANCE ----
  const P = 'Performance';
  const poids = reqs.reduce((s, r) => s + r.o, 0);
  poids > 3e6 ? err(P, `page de ${(poids / 1e6).toFixed(1)} Mo (viser < 1,5 Mo)`) : poids > 1.5e6 ? att(P, `page de ${(poids / 1e6).toFixed(1)} Mo (viser < 1,5 Mo)`) : ok(P, `page légère : ${Math.round(poids / 1e3)} Ko, ${reqs.length} fichiers`);
  d.lcp > 2500 ? att(P, `plus grand élément affiché en ${Math.round(d.lcp)} ms en local (viser < 2 500)`) : ok(P, `affichage principal en ${Math.round(d.lcp)} ms (local)`);
  d.cls > .1 ? err(P, `décalages de mise en page : CLS ${d.cls.toFixed(3)} (viser < 0,1)`) : ok(P, `stabilité de la page : CLS ${d.cls.toFixed(3)}`);
  d.polices.some(x => x !== 'swap' && x !== 'optional') ? att(P, 'police sans font-display:swap') : ok(P, 'polices en font-display:swap');
  if (reqs.some(r => /fonts\.googleapis|fonts\.gstatic/.test(r.u))) att(P, 'polices Google chargées à distance (préférer des woff2 locales)');
  erreursJS.length ? err(P, 'erreurs JavaScript : ' + [...new Set(erreursJS)].slice(0, 4).join(' | ')) : ok(P, 'aucune erreur JavaScript');
  d.debord > 1 ? err(P, `débordement horizontal ordinateur : ${d.debord}px`) : ok(P, 'pas de débordement horizontal (ordinateur)');

  // ================= MOBILE (iPhone 13) =================
  const M = 'Mobile';
  const cm = await nav.newContext({ ...devices['iPhone 13'] });
  const pm = await cm.newPage(); const erreursM = [];
  pm.on('pageerror', e => erreursM.push(e.message));
  await pm.goto(url, { waitUntil: 'networkidle' }); await pm.waitForTimeout(400);
  const m = await pm.evaluate(async () => {
    const debord = document.documentElement.scrollWidth - innerWidth;
    // descendre toute la page pour déclencher les animations au défilement
    for (let y = 0; y < document.documentElement.scrollHeight; y += innerHeight * .7) { scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); }
    const debord2 = document.documentElement.scrollWidth - innerWidth; scrollTo(0, 0);
    const petitsTxt = [...document.querySelectorAll('p,li,a,span,label,small,td')].filter(e => e.offsetParent && !e.closest('[aria-hidden=true],[role=img]') && e.textContent.trim().length > 3 && [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) && parseFloat(getComputedStyle(e).fontSize) < 12).map(e => e.textContent.trim().slice(0, 30));
    const cibles = [...document.querySelectorAll('a,button,input,select,textarea')].filter(e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return r.width && r.height && s.visibility !== 'hidden' && !e.closest('p,li') && (r.height < 40 || r.width < 40) && e.type !== 'hidden' && e.type !== 'range'; }).map(e => (e.textContent || e.name || e.getAttribute('aria-label') || e.tagName).trim().slice(0, 25));
    return { debord, debord2, petitsTxt, cibles, vp: !!document.querySelector('meta[name=viewport]') };
  });
  m.vp ? ok(M, 'balise viewport') : err(M, 'pas de balise viewport : le site sera minuscule sur téléphone');
  Math.max(m.debord, m.debord2) > 1 ? err(M, `débordement horizontal sur téléphone : ${Math.max(m.debord, m.debord2)}px`) : ok(M, 'aucun débordement horizontal (iPhone 13, toute la page)');
  m.petitsTxt.length ? att(M, `${m.petitsTxt.length} texte(s) < 12 px : ${[...new Set(m.petitsTxt)].slice(0, 4).join(' · ')}`) : ok(M, 'textes lisibles (≥ 12 px)');
  m.cibles.length ? att(M, `${m.cibles.length} zone(s) tactile(s) < 40 px : ${[...new Set(m.cibles)].slice(0, 5).join(' · ')}`) : ok(M, 'zones tactiles assez grandes');
  erreursM.length ? err(M, 'erreurs JavaScript sur mobile : ' + erreursM[0]) : ok(M, 'aucune erreur JavaScript (mobile)');

  // ================= MOUVEMENT RÉDUIT =================
  const cr = await nav.newContext({ viewport: { width: 1280, height: 800 }, reducedMotion: 'reduce' });
  const pr = await cr.newPage(); const erreursR = [];
  pr.on('pageerror', e => erreursR.push(e.message));
  await pr.goto(url, { waitUntil: 'networkidle' });
  const cachés = await pr.evaluate(async () => { for (let y = 0; y < document.documentElement.scrollHeight; y += 600) { scrollTo(0, y); await new Promise(r => setTimeout(r, 30)); } await new Promise(r => setTimeout(r, 300));
    return [...document.querySelectorAll('h1,h2,h3,p,img')].filter(e => e.offsetParent && +getComputedStyle(e).opacity < .1).length; });
  const R = 'Mouvement réduit';
  erreursR.length ? err(R, 'erreur JS avec « réduire les animations » : ' + erreursR[0]) : ok(R, 'aucune erreur avec « réduire les animations »');
  cachés ? err(R, `${cachés} élément(s) restent invisibles quand les animations sont coupées`) : ok(R, 'tout le contenu reste visible sans animation');

  // ================= CAPTURES =================
  const cap = opt('--captures');
  if (cap) { fs.mkdirSync(cap, { recursive: true });
    await pg.evaluate(async () => { for (let y = 0; y < document.documentElement.scrollHeight; y += 500) { scrollTo(0, y); await new Promise(r => setTimeout(r, 40)); } scrollTo(0, 0); });
    await pg.waitForTimeout(500); await pg.screenshot({ path: path.join(cap, 'verif_ordi.png'), fullPage: true });
    await pm.evaluate(() => scrollTo(0, 0)); await pm.waitForTimeout(300); await pm.screenshot({ path: path.join(cap, 'verif_mobile.png'), fullPage: true }); }

  await nav.close(); serveur.close();

  // ================= RAPPORT =================
  const nE = res.filter(r => r.niv === 'err').length, nA = res.filter(r => r.niv === 'att').length;
  const note = Math.max(0, 100 - nE * 10 - nA * 2);
  const ico = { ok: '✅', att: '⚠️ ', err: '❌', info: 'ℹ️ ' };
  const lignes = [`# Contrôle du site · ${path.relative(process.cwd(), path.resolve(fichier))}`, '', `**Note : ${note}/100** · ${nE} erreur(s) · ${nA} point(s) d'attention · ${res.filter(r => r.niv === 'info').length} à faire à la mise en ligne · ${res.filter(r => r.niv === 'ok').length} OK${enLigne ? ' · mode MISE EN LIGNE' : ' · mode maquette'}`, ''];
  [...new Set(res.map(r => r.cat))].forEach(c => { lignes.push(`## ${c}`); ['err', 'att', 'info', 'ok'].forEach(n => res.filter(r => r.cat === c && r.niv === n).forEach(r => lignes.push(`- ${ico[n]} ${r.msg}`))); lignes.push(''); });
  lignes.push(nE ? '**Verdict : À CORRIGER** (erreurs ci-dessus).' : nA ? '**Verdict : CONFORME**, avec des points à améliorer.' : '**Verdict : CONFORME.**');
  const txt = lignes.join('\n'); console.log(txt);
  const rap = opt('--rapport'); if (rap) fs.writeFileSync(rap, txt + '\n');
  process.exit(nE ? 1 : 0);
})().catch(e => { console.error(e); serveur.close(); process.exit(3); });
