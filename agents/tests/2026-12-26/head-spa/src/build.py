import pathlib
s=pathlib.Path(__file__).parent; d=s.parent
(d/'index.html').write_text((s/'page.html').read_text().replace('/*APP*/',(s/'app.js').read_text()))
