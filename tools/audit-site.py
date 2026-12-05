#!/usr/bin/env python3
"""Static audit of site/index.html — bugs, a11y, structure, consistency."""
import re, sys, os, collections
from html.parser import HTMLParser

P = "/Users/Nick/Documents/hackbiz-2026/site/index.html"
h = open(P, encoding="utf-8").read()
issues = collections.OrderedDict()


def add(sev, cat, msg):
    issues.setdefault((sev, cat), []).append(msg)


# ---------- parse ----------
class T(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.ids = []
        self.tags = []
        self.imgs = []
        self.inputs = []
        self.buttons = []
        self.links = []
        self.ths = []
        self.h = []
        self.a_depth = 0
        self.a_text = {}
        self.counts = {}
        self.void = {"area","base","br","col","embed","hr","img","input","link","meta","source","track","wbr"}

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        self.tags.append(tag)
        self.counts[tag] = self.counts.get(tag, 0) + 1
        if "id" in d: self.ids.append((d["id"], tag))
        if tag == "img": self.imgs.append(d)
        if tag in ("input","textarea","select"): self.inputs.append((tag, d))
        if tag == "button": self.buttons.append(d)
        if tag == "a":
            self.links.append(d)
            self.a_depth += 1
            self.a_text[id(d)] = []
        if tag == "th": self.ths.append(d)
        if tag in ("h1","h2","h3","h4","h5","h6"): self.h.append((tag, self.get_starttag_text()))
        if tag not in self.void: self.stack.append(tag)

    def handle_data(self, data):
        if self.a_depth:
            for lst in self.a_text.values():
                lst.append(data)

    def handle_endtag(self, tag):
        if tag == "a" and self.a_depth: self.a_depth -= 1
        if tag in self.void: return
        if tag in self.stack:
            while self.stack:
                t = self.stack.pop()
                if t == tag: break

p = T(); p.feed(h)

# ---------- duplicate ids ----------
seen = collections.Counter(i for i, _ in p.ids)
for i, n in seen.items():
    if n > 1: add("BUG", "ids", "duplicate id \"%s\" (%d times)" % (i, n))

# ---------- images ----------
for d in p.imgs:
    if "alt" not in d: add("BUG", "a11y", "img without alt: %s" % d.get("src"))
    elif d.get("alt") == "" and "assets/" in d.get("src", ""):
        add("WARN", "a11y", "decorative empty alt on a real content image: %s" % d.get("src"))
    if "width" not in d and "height" not in d:
        add("WARN", "perf", "img without width/height (layout shift): %s" % d.get("src"))
    if d.get("src","").startswith("http"):
        add("BUG", "offline", "external image (breaks offline): %s" % d["src"])

# ---------- links ----------
for d in p.links:
    if "href" not in d: add("BUG", "a11y", "<a> without href")
    elif d["href"].strip() == "": add("BUG", "a11y", "empty href")
    elif d["href"].startswith("#"):
        if d["href"][1:] not in seen: add("BUG", "links", "dead anchor %s" % d["href"])
    elif d["href"].startswith("http"):
        add("WARN", "links", "external link: %s" % d["href"])
    if not d.get("title") and not any(c.strip() for c in (d.get("aria-label") or "").split()):
        txt = " ".join(p.a_text.get(id(d), [])).strip()
        if txt == "" and "aria-label" not in d:
            add("WARN", "a11y", "link with no discernible text: %s" % d.get("href"))

# ---------- headings ----------
prev = 0
for tag, raw in p.h:
    lvl = int(tag[1])
    if prev and lvl > prev + 1:
        add("WARN", "a11y", "heading level jump h%d -> h%d" % (prev, lvl))
    prev = lvl
if p.h and p.h[0][0] != "h1": add("WARN", "a11y", "first heading is not h1")

# ---------- buttons / inputs ----------
for d in p.buttons:
    if not d.get("aria-label") and not d.get("title") and "type" not in d:
        pass
for tag, d in p.inputs:
    if d.get("type") == "hidden": continue
    if not (d.get("aria-label") or d.get("id") or d.get("name")):
        add("WARN", "a11y", "form control with no label")

# ---------- tables ----------
for attrs in p.ths:
    if "scope" not in attrs: add("WARN", "a11y", "th without scope: %s" % (attrs.get("class") or "plain"))

# ---------- inline style / script hygiene ----------
if re.search(r"<script(?![^>]*src=)[^>]*>[^<]*\bvar\s", h):
    pass
if h.count("<script>") != h.count("</script>"): add("BUG", "markup", "unbalanced script tags")
if h.count("<style>") != h.count("</style>"): add("BUG", "markup", "unbalanced style tags")

# ---------- content consistency ----------
pairs = [
 ("HK$625.9m", "three-year cumulative revenue"),
 ("HK$303", "gross profit"),
 ("HK$175.1m", "EBITDA"),
 ("HK$46m", "the ask"),
 ("HK$2,499", "camera price (Duo-era leftover?)"),
 ("instax Moments", "old product name"),
 ("instax Duo", "old product name"),
 ("throne-jasmine-frost", "old deployment"),
 ("Lorem", "lorem"),
]
for needle, why in pairs:
    n = h.count(needle)
    if needle in ("HK$2,499", "instax Moments", "instax Duo", "throne-jasmine-frost", "Lorem"):
        if n: add("BUG", "content", "stale string \"%s\" appears %d time(s) (%s)" % (needle, n, why))
    else:
        if n == 0: add("WARN", "content", "expected figure \"%s\" not found (%s)" % (needle, why))

# ---------- repeated text inside a paragraph ----------
# A text transform that rewrites a paragraph can leave the original behind,
# which reads as a stutter. Catch any 45-character run that appears twice.
def _plain(t):
    t = re.sub(r"<[^>]+>", "", t)
    return re.sub(r"\s+", " ", t).strip()


for m in re.finditer(r"<(p|li|figcaption|td)[^>]*>(.*?)</\1>", h, re.S):
    t = _plain(m.group(2))
    if len(t) < 80:
        continue
    seen = set()
    for i in range(0, len(t) - 45, 10):
        k = t[i:i + 45]
        if k in seen:
            add("BUG", "content", "repeated text inside a <%s>: \"%s\"" % (m.group(1), k[:60]))
            break
        seen.add(k)

# ---------- required assets ----------
for m in ["a1-graduation.jpg", "a2-hk-street.jpg", "a3-parallel-wedding.jpg",
          "a4-reunion.jpg", "b1-wall.jpg", "b3-stack.jpg"]:
    if m not in h: add("BUG", "assets", "image slot missing: %s" % m)
for m in ["a1-graduation.jpg", "a2-hk-street.jpg", "a3-parallel-wedding.jpg",
          "a4-reunion.jpg", "b1-wall.jpg", "b3-stack.jpg"]:
    if not os.path.exists(os.path.join(os.path.dirname(P), "assets", m)):
        add("BUG", "assets", "image file missing on disk: %s" % m)
    if 'alt=""' in h and 'src="assets/%s"' % m in h:
        add("WARN", "a11y", "content image with empty alt: %s" % m)

# ---------- print / motion / a11y affordances ----------
if "@media print" not in h: add("WARN", "print", "no print stylesheet")
if "prefers-reduced-motion" not in h: add("BUG", "motion", "no prefers-reduced-motion handling")
if "skip" not in h.lower(): add("WARN", "a11y", "no skip-to-content link")
if "aria-current" not in h: add("WARN", "a11y", "nav does not mark the current section")
if ":focus-visible" not in h: add("WARN", "a11y", "no explicit :focus-visible styles")
if "aria-live" not in h: add("WARN", "a11y", "no live region to announce the language switch")
if "lang=" not in h: add("BUG", "i18n", "no lang attribute")

# ---------- contrast (read the real tokens out of the CSS) ----------
def lum(hexs):
    hexs = hexs.lstrip("#")
    c = [int(hexs[i:i+2], 16)/255 for i in (0, 2, 4)]
    c = [x/12.92 if x <= 0.03928 else ((x+0.055)/1.055)**2.4 for x in c]
    return 0.2126*c[0] + 0.7152*c[1] + 0.0722*c[2]
def ratio(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)

tokens = {}
for m in re.finditer(r"(--[a-z0-9-]+)\s*:\s*(#[0-9a-fA-F]{6})\s*[;}]", h):
    tokens[m.group(1)] = m.group(2)   # last wins = the cascade winner
def tok(name, default="#000000"):
    return tokens.get(name, default)

pairs = [(tok("--ink-3", "#7A7266"), tok("--paper", "#F6F4EF"), "body small text"),
         (tok("--ink-2", "#4B453C"), tok("--paper", "#F6F4EF"), "body text"),
         (tok("--ink-3", "#7A7266"), tok("--paper-2", "#FFFFFF"), "card small text"),
         (tok("--ink", "#15120E"), tok("--paper", "#F6F4EF"), "body text"),
         ("#B9B3A8", "#15120E", "dark band small text"),
         (tok("--accent", "#0E6B45"), tok("--paper", "#F6F4EF"), "accent on paper"),
         (tok("--warm", "#C0402A"), tok("--paper", "#F6F4EF"), "warm on paper")]
for fg, bg, use in pairs:
    try:
        r = ratio(fg, bg)
    except Exception:
        continue
    if r < 4.5:
        add("FAIL", "contrast", "%s on %s = %.2f:1 (needs 4.5) for %s" % (fg, bg, r, use))
    elif r < 7:
        add("INFO", "contrast", "%s on %s = %.2f:1 (passes 4.5, below 7) for %s" % (fg, bg, r, use))

# ---------- tag balance (count, do not stack-match) ----------
for tag in ("details", "main", "section", "table", "ul", "ol", "nav", "footer", "figure", "svg"):
    o = len(re.findall(r"<%s[\s>]" % tag, h))
    c = len(re.findall(r"</%s>" % tag, h))
    if o != c:
        add("BUG", "markup", "unbalanced <%s>: %d open, %d close" % (tag, o, c))

# ---------- report ----------
print("=" * 72)
print("AUDIT  %s   (%d bytes)" % (P, len(h)))
print("=" * 72)
if not issues:
    print("no issues found")
for (sev, cat), msgs in sorted(issues.items(), key=lambda kv: (kv[0][0] != "BUG", kv[0][1])):
    print("\n[%s] %s (%d)" % (sev, cat, len(msgs)))
    for m in msgs[:14]:
        print("   - " + m)
    if len(msgs) > 14: print("   ... +%d more" % (len(msgs) - 14))
print("\n" + "=" * 72)
print("counts:", {k: len(v) for k, v in issues.items()})
