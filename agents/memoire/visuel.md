# Mémoire agent visuel
Une ligne par apprentissage : date · technique/script · source · résultat réel (ou "à tester").
2026-12-12 · test Maison Garance (fictif) : HTML/SVG + node Playwright (/opt/node-tools, google-chrome) → PDF A5 bleed 154x216 mm, carte 91x61 mm, PNG 1080x1350 · source : build.py dans agents/tests/2026-12-12/visuel/ · résultat : pdfinfo 437.04x612.96 pt (+0,5 pt d'arrondi Chrome) et 258x173.04 pt. Python playwright absent, utiliser node.
2026-12-12 · logo SVG d'épi de blé : un 1er jet trop petit et vert sur vert était illisible ; corrigé en dessin plein cadre (viewBox 100, pas de scale imbriqué) · à regarder à 80 dpi avant de conclure. Polices locales seulement Inter + DejaVu Serif (Google Fonts bloqué).
