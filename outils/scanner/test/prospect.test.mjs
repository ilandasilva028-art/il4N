import test from 'node:test';
import assert from 'node:assert/strict';
import { extraireContacts, evaluerSite, normaliserTel, lienContact } from '../lib/prospect.mjs';

test('extrait emails et téléphones pros, ignore le bruit', () => {
  const html = `<a href="mailto:contact@plomberie-dupont.fr">écrire</a>
    <p>Tél : 04 72 84 91 85 — +33 6 12 34 56 78</p><img src="logo@2x.png">
    <script>var a="noreply@x.com"</script>`;
  const c = extraireContacts(html);
  assert.deepEqual(c.emails, ['contact@plomberie-dupont.fr']);
  assert.deepEqual(c.telephones.sort(), ['0472849185', '0612345678']);
});

test('normaliserTel gère +33 et 0033', () => {
  assert.equal(normaliserTel('+33 4 72 84 91 85'), '0472849185');
  assert.equal(normaliserTel('0033472849185'), '0472849185');
});

test('un vieux site non mobile obtient un score élevé avec constats', () => {
  const vieux = '<html><center>© 2016 Dupont</center><body>Bienvenue</body></html>';
  const r = evaluerSite(vieux, 'http://dupont.fr');
  assert.ok(r.score >= 10);
  assert.ok(r.constats.some((c) => c.includes('mobile')));
  assert.ok(r.constats.some((c) => c.includes('2016')));
});

test('un site récent et complet obtient un score faible', () => {
  const bon = `<html><head><title>Dupont électricien</title><meta name="viewport" content="width=device-width">
    <meta name="description" content="x"></head><body><a href="tel:0472849185">Appeler</a><form></form>
    <a href="/mentions-legales">Mentions légales</a></body></html>`;
  assert.equal(evaluerSite(bon, 'https://dupont.fr').score, 0);
});

test('trouve les liens contact et mentions', () => {
  const l = lienContact('<a href="/contact">Contact</a><a href="/blog">Blog</a><a href="/mentions-legales">ML</a>', 'https://a.fr/');
  assert.deepEqual(l, ['https://a.fr/contact', 'https://a.fr/mentions-legales']);
});

import { typeSite, detailsTechniques, proposition } from '../lib/prospect.mjs';

test('typeSite distingue annuaire, réseau social, gratuit et domaine propre', () => {
  assert.equal(typeSite('https://www.pagesjaunes.fr/pros/1'), 'annuaire');
  assert.equal(typeSite('https://www.facebook.com/dupont'), 'reseau_social');
  assert.equal(typeSite('https://dupont.wixsite.com/site'), 'gratuit');
  assert.equal(typeSite('https://dupont-elec.fr'), 'domaine_propre');
});

test('detailsTechniques repère WordPress ancien, lenteur et titre générique', () => {
  const html = '<title>Accueil</title><meta name="generator" content="WordPress 4.9.8">';
  const r = detailsTechniques(html, 4200);
  assert.ok(r.constats.some((c) => c.includes('WordPress 4.9')));
  assert.ok(r.constats.some((c) => c.includes('lent')));
  assert.ok(r.constats.some((c) => c.includes('générique')));
});

test('proposition choisit l\'offre selon le type et le score, sans inventer de constat', () => {
  assert.equal(proposition('annuaire', 0, []).offre, 'ignorer');
  assert.equal(proposition('reseau_social', 8, []).offre, 'creation');
  const refonte = proposition('domaine_propre', 9, ['pas de HTTPS', 'pas adapté au mobile']);
  assert.equal(refonte.offre, 'refonte');
  assert.ok(refonte.message.includes('pas de HTTPS'));
  assert.equal(proposition('domaine_propre', 4, ['x']).offre, 'tranquillite');
  assert.equal(proposition('domaine_propre', 0, []).offre, 'tranquillite_legere');
});
