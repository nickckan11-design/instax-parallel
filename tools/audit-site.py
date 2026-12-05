#!/usr/bin/env python3
"""Static audit of site/index.html — structure, i18n coverage, a11y, motion, assets."""
import re
import sys
import os
import collections

P = "/Users/Nick/Documents/hackbiz-2026/site/index.html"
ASSETS = "/Users/Nick/Documents/hackbiz-2026/site/assets"
h = open(P, encoding="utf-8").read()
issues = collections.OrderedDict()


def add(sev, cat, msg):
    issues.setdefault((sev, cat), []).append(msg)


VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "source", "track", "wbr"}

# ============================================================ structure
ids = re.findall(r'\sid="([^"]+)"', h)
dupes = [i for i, c in collections.Counter(ids).items() if c > 1]
for d in dupes:
    add("BUG", "structure", "duplicate id: %s" % d)

for tag in ("html", "head", "body", "main", "nav", "footer", "section", "style", "script"):
    o = len(re.findall(r"<%s[\s>]" % tag, h))
    c = len(re.findall(r"</%s>" % tag, h))
    if o != c:
        add("BUG", "structure", "unbalanced <%s>: %d open, %d close" % (tag, o, c))

if h.count("<!doctype html>") != 1:
    add("WARN", "structure", "missing or duplicated doctype")

# every internal link must resolve
for href in set(re.findall(r'href="#([^"]+)"', h)):
    if href and ('id="%s"' % href) not in h:
        add("BUG", "links", "anchor #%s has no target" % href)

# ============================================================ i18n
# The page holds both languages in one DOM: every piece of visible text must
# carry a data-zh attribute (or live inside an element that does).
TRANSLATABLE = re.compile(r"<(p|h1|h2|h3|h4|li|td|th|span|b|strong|em|a|button|figcaption|summary|label|option)\b[^>]*>([^<]{2,})")
# the visible page only: ignore inline scripts and styles
_visible = re.sub(r"<(script|style)\b.*?</\1>", " ", h, flags=re.S)
BRAND = {"instax Parallel", "EN", "中文", "instax", "FUJIFILM", "Fujifilm",
         "FUJIFILM Holdings", "Digital Camera World", "TechRadar", "FOTOMAX (CHKP, HKEX 1123)",
         "instax mini Evo 2", "instax Link 3 + UP!", "instax Biz", "Parallel Pack", "Parallel Pass",
         "Parallel Edition Evo 2", "instax", "Parallel"}
missing = 0
for m in TRANSLATABLE.finditer(_visible):
    tag, text = m.group(1), m.group(2).strip()
    if not text:
        continue
    if text.isdigit() or text in ("—", "·", "–", "×", "/"):
        continue
    if text == "&nbsp;":
        continue
    if re.match(r"^[HK$¥€£0-9.,%+\-–—− /×·()mbnkMBK]+$", text):
        continue   # numbers, prices and codes read the same in both languages
    if text in BRAND:
        continue
    tagtext = m.group(0)
    if "data-zh=" in tagtext:
        continue
    # is it inside a data-zh ancestor?  (look back for the nearest open tag)
    before = _visible[:m.start()]
    open_tags = re.findall(r"<(/?)([a-z0-9]+)[^>]*>", before)
    depth = collections.Counter()
    covered = False
    for closing, name in open_tags:
        if name in VOID:
            continue
        if closing:
            depth[name] -= 1
        else:
            depth[name] += 1
    # cheap ancestor test: the nearest preceding open tag with data-zh
    anc = re.findall(r"<([a-z0-9]+)[^>]*data-zh=[^>]*>", before)
    if anc:
        # only treat as covered if that element is still open
        name = anc[-1]
        if depth.get(name, 0) > 0:
            covered = True
    if not covered:
        missing += 1
        if missing <= 12:
            add("BUG", "i18n", "text without a Chinese version: <%s> \"%s\"" % (tag, text[:56]))

for m in re.finditer(r'data-zh="([^"]*)"', h):
    if not m.group(1).strip():
        add("BUG", "i18n", "empty data-zh attribute")

# a translatable element nested inside another would lose its own data-zh
for m in re.finditer(r"<(div|p|span|li|h2|h3|td|section|a|b|strong|em)\b[^>]*data-zh=[^>]*>((?:(?!</\1>).){0,400}?)</\1>", h, re.S):
    if "data-zh=" in m.group(2):
        add("BUG", "i18n", "nested data-zh element: <%s>" % m.group(1))

# ============================================================ images
for m in re.finditer(r"<img\b[^>]*>", h):
    tag = m.group(0)
    src = re.search(r'src="([^"]+)"', tag)
    alt = re.search(r'alt="([^"]*)"', tag)
    if not src:
        add("BUG", "images", "img without src: %s" % tag[:60])
        continue
    s = src.group(1)
    if s.startswith("http"):
        add("BUG", "images", "external image (must be local): %s" % s)
    elif not os.path.isfile(os.path.join(ASSETS, s.replace("assets/", ""))):
        add("BUG", "images", "missing file: %s" % s)
    if not alt or not alt.group(1).strip():
        add("BUG", "images", "img without alt text: %s" % s)
    if "width=" not in tag or "height=" not in tag:
        add("WARN", "images", "img without intrinsic size (layout shift): %s" % s)

# ============================================================ a11y
if 'lang="en"' not in h:
    add("WARN", "a11y", "html lang attribute missing")
if 'class="skip"' not in h:
    add("WARN", "a11y", "skip link missing")
if "prefers-reduced-motion" not in h:
    add("WARN", "a11y", "no reduced-motion handling")
for m in re.finditer(r"<button\b[^>]*>", h):
    if "type=" not in m.group(0):
        add("WARN", "a11y", "button without type: %s" % m.group(0)[:60])
visible = re.sub(r"<(script|style)\b.*?</\1>", " ", h, flags=re.S)
visible = re.sub(r"<link\b[^>]*>", " ", visible)   # data: URI icons are not DOM elements
for m in re.finditer(r"<svg\b[^>]*>", visible):
    tag = m.group(0)
    if "role=" not in tag and "aria-hidden" not in tag and "<svg" in tag:
        add("WARN", "a11y", "svg without role/aria-hidden: %s" % tag[:70])

# ============================================================ motion
css = "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", h, re.S))
css = re.sub(r"/\*.*?\*/", " ", css, flags=re.S)


def strip_print(c):
    out = c
    while True:
        i = out.find("@media")
        if i < 0:
            return out
        j = out.find("{", i)
        if j < 0:
            return out
        pre = out[i:j]
        depth = 0
        k = j
        while k < len(out):
            if out[k] == "{":
                depth += 1
            elif out[k] == "}":
                depth -= 1
                if depth == 0:
                    break
            k += 1
        if k >= len(out):
            return out
        body = out[j + 1:k]
        out = out[:i] + out[k + 1:] if "print" in pre else out[:i] + body + out[k + 1:]


css = strip_print(css)


def spec(sel):
    s = sel.strip()
    return (len(re.findall(r"#[\w-]+", s)),
            len(re.findall(r"\.[A-Za-z0-9_-]+", s)) + len(re.findall(r"(?<!:):(?!:)[a-z-]+", s)),
            len(re.findall(r"(?:^|[\s>+~])([a-zA-Z][\w-]*)", s)) + len(re.findall(r"::[\w-]+", s)))


rules = []
for m in re.finditer(r"([^{}]{1,400}?)\{([^{}]*)\}", css):
    sels = m.group(1).strip()
    if sels.startswith("@") or sels.startswith("from") or sels.startswith("to"):
        continue
    for s in sels.split(","):
        s = s.strip()
        if s:
            rules.append((s, m.group(2)))

for sel in re.findall(r"html\.motion ([^{}]{1,120}?)\{[^}]*?(?:opacity\s*:\s*0|translateY\(1\d\d%\)|scaleX\(0\))", css):
    sel = sel.strip().rstrip(",")
    if not re.search(r"\.[A-Za-z0-9_-]+", sel):
        continue
    hide = "html.motion " + sel
    tail = sel[sel.rfind(" "):] if " " in sel else sel
    base = sel
    ok = False
    for s, body in rules:
        if ".in" not in s:
            continue
        if not re.search(r"opacity\s*:\s*1|scaleX\(1\)|translateY\(0\)|scaleY\(1\)", body):
            continue
        if tail and tail not in s:
            continue
        if spec(s) > spec(hide):
            ok = True
            break
    if not ok:
        for s, body in rules:
            if "body.is-ready" in s and base in s and "animation" in body:
                ok = True
                break
    if not ok:
        add("BUG", "motion", "hidden start state never revealed: \"html.motion %s\"" % sel)

# ============================================================ content
for needle in ("HK$46m", "HK$626", "Month 16", "instax Parallel", "What-If", "FOTOMAX"):
    if needle not in h:
        add("WARN", "content", "expected \"%s\" not found" % needle)
for stale in ("instax Duo", "instax Moments", "Lorem", "throne-jasmine-frost"):
    if stale in h:
        add("BUG", "content", "stale string \"%s\"" % stale)

# ============================================================ offline
for m in re.finditer(r'(?:src|href)="(https?://[^"]+)"', h):
    add("WARN", "offline", "external reference (must open offline): %s" % m.group(1)[:70])

# ============================================================ report
print("=" * 72)
print("AUDIT  %s   (%d bytes)" % (P, len(h)))
print("=" * 72)
if not issues:
    print("no issues found")
for (sev, cat), msgs in sorted(issues.items(), key=lambda kv: (kv[0][0] != "BUG", kv[0][1])):
    print("\n[%s] %s (%d)" % (sev, cat, len(msgs)))
    for m in msgs[:16]:
        print("   - " + m)
    if len(msgs) > 16:
        print("   ... +%d more" % (len(msgs) - 16))
print("\n" + "=" * 72)
print("counts:", {k: len(v) for k, v in issues.items()})
sys.exit(1 if any(k[0] == "BUG" for k in issues) else 0)
