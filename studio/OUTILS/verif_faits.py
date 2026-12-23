#!/usr/bin/env python3
"""IL4N · contrôle des faits d'une maquette de site.
Chaque téléphone, e-mail et adresse Instagram affichés doivent figurer dans la fiche
du client (studio/CLIENTS/<CLIENT>/CLAUDE.md). Sinon : erreur (« n'invente jamais »).
Usage : verif_faits.py SITE/.../index.html [...]   · code de sortie 1 si un fait n'est pas sourcé."""
import re, sys, pathlib
def chiffres(s): return re.sub(r'\D', '', s)
bad = 0
for f in sys.argv[1:]:
    p = pathlib.Path(f).resolve()
    fiche = next((a / 'CLAUDE.md' for a in p.parents if (a / 'CLAUDE.md').exists() and a.parent.name == 'CLIENTS'), None)
    if not fiche: print(f'ATTENTION {f} : pas de fiche client CLAUDE.md'); continue
    src = fiche.read_text(encoding='utf-8'); src_c = chiffres(src)
    html = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: m.group(0), p.read_text(encoding='utf-8'), flags=re.S)
    html = re.sub(r'placeholder="[^"]*"', '', html)
    vus = set()
    for m in re.finditer(r'(?<!\d)(?:\+33|0033|0)\s?[1-9](?:[\s.\-]?\d{2}){4}(?!\d)', html):
        n = chiffres(m.group(0)); n = '0' + n[-9:] if n.startswith(('33', '0033')) or m.group(0).startswith('+') else n
        vus.add(('tél.', m.group(0).strip(), n))
    for m in re.finditer(r'href="tel:([^"]+)"', html):
        n = chiffres(m.group(1)); n = '0' + n[-9:]; vus.add(('tél.', m.group(1), n))
    for m in re.finditer(r'[\w.+-]+@[\w-]+\.[\w.-]+', html):
        if not re.search(r'\.(png|jpg|webp|svg|js|css)$', m.group(0)): vus.add(('e-mail', m.group(0), m.group(0).lower()))
    for m in re.finditer(r'instagram\.com/([\w.]+)', html): vus.add(('instagram', m.group(1), m.group(1).lower()))
    EXEMPLES = {'0612345678', '0600000000', '0102030405', '0123456789', '0700000000'}  # numéros d'exemple évidents
    vus = {v for v in vus if v[2] not in EXEMPLES}
    for t, brut, cle in sorted(vus):
        ok = (cle in src.lower()) if t != 'tél.' else (cle in src_c)
        if not ok: bad = 1; print(f'ERREUR {f} : {t} « {brut} » absent de {fiche.relative_to(fiche.parents[3])} → à sourcer ou à retirer')
    if not any(1 for _ in vus): print(f'OK {f} : aucun téléphone / e-mail / Instagram affiché')
    elif not bad: print(f'OK {f} : {len(vus)} contact(s), tous dans la fiche client')
sys.exit(bad)
