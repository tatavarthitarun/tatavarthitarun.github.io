#!/usr/bin/env python3
"""Builds index.html (one self-contained file) from src/. Run: python3 build.py"""
import base64, json, pathlib
root = pathlib.Path(__file__).parent; src = root / 'src'
b64 = lambda n: base64.b64encode((src / 'fonts' / n).read_bytes()).decode()
m = (src / 'monkey.html').read_text()          # unchanged copy of ClaudeMeter/docs/monkey.html
for old, new in [
    ('var MT = 72, MR = 24, ML = 72, MB = 96;', 'var MT = 100, MR = 16, ML = 90, MB = 140;'),
    ('var CARD = { compact: { w: 300, h: 150 }, full: { w: 360, h: 720 } };', 'var CARD = { compact: { w: __W__, h: __H__ }, full: { w: __W__, h: __H__ } };'),
    ("document.body.style.background = '#8FA3B8';", ''),
    ('    if (bridge) return;\n    var c = CARD[mode];', '    return;\n    var c = CARD[mode];'),
    ('      setInterval(feed, 250);\n      feed();', '      parent.deskMonkey(window.monkey, window.frameElement);'),
]:
    assert m.count(old) == 1, old
    m = m.replace(old, new)
page = (src / 'index.html').read_text()
for key, val in [('{{POSTBOX}}', base64.b64encode((src / 'img/postbox.webp').read_bytes()).decode()), ('{{LATIN}}', b64('latin.woff2')), ('{{TELUGU}}', b64('tel.woff2')), ('{{MONKEY}}', json.dumps(m).replace('</', '<\\/'))]:
    assert page.count(key) == 1, key
    page = page.replace(key, val)
(root / 'index.html').write_text(page)
print('index.html', len(page) // 1024, 'KB')
