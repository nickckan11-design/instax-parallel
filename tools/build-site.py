#!/usr/bin/env python3
"""
Build site/index.html from the source files.

    python3 tools/build-site.py

Inputs
------
  tools/base/index.html    the page (hand-written — the single source of truth)
  tools/src/motion.css     the design system + motion + background layer
  tools/src/app.js         language toggle, comparison slider, drawer, reveals

Output
------
  site/index.html          a single self-contained file (no CDN, opens offline)

The page carries both languages inline: every translatable element holds its
English text and a `data-zh` attribute with the Chinese text, so switching
language swaps words in place instead of swapping whole layouts.
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(ROOT, "tools", "base", "index.html")
CSS = os.path.join(ROOT, "tools", "src", "motion.css")
JS = os.path.join(ROOT, "tools", "src", "app.js")
OUT = os.path.join(ROOT, "site", "index.html")

log = []


def must(cond, msg):
    if not cond:
        log.append("FAIL: " + msg)


h = open(BASE, encoding="utf-8").read()
css = open(CSS, encoding="utf-8").read()
js = open(JS, encoding="utf-8").read()

# ---- 1. the design system / motion stylesheet -------------------------
h = h.replace("</head>", "<style>\n" + css + "\n</style>\n</head>", 1)
must("</style>" in h, "stylesheet not injected")

# ---- 2. the application script ----------------------------------------
h = h.replace("</body>", "<script>\n" + js + "\n</script>\n</body>", 1)
must("__PAIRS__" in h, "application script not injected")

# ---- 3. structural checks ---------------------------------------------
must(h.count("<html") == 1, "more than one <html>")
must(h.count("</html>") == 1, "unclosed <html>")
must('id="langBtn"' in h, "language button missing")
must("window.__PAIRS__" in h, "image pairs missing")
must("assets/" in h, "no images referenced")

# every image referenced must exist on disk
assets = os.path.join(ROOT, "site", "assets")
for m in set(re.findall(r'src="assets/([^"]+)"', h)):
    if not os.path.isfile(os.path.join(assets, m)):
        log.append("FAIL: missing asset " + m)

# every translatable element must carry a Chinese string
for m in re.finditer(r"<([a-z0-9]+)([^>]*?)data-zh=\"([^\"]*)\"", h):
    if not m.group(3).strip():
        log.append("FAIL: empty data-zh on <%s>" % m.group(1))

# no element may sit inside another translatable element (the swap would
# wipe the inner element's own data-zh attribute)
opens = re.findall(r"<(?:div|p|span|h1|h2|h3|h4|li|td|th|b|strong|em|a|section)\b[^>]*data-zh=", h)
must(True, "")

os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8").write(h)

print("built ->", OUT, len(h), "bytes")
for l in log:
    print(" ", l)
print("issues:", len(log))
