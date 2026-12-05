#!/usr/bin/env python3
"""
Build site/index.html from three inputs, in the correct order:
  tools/base/index.html          the hand-written page (edit this, not the output)
  site/_zh-layer.html            the Chinese layer
  tools/base/…                   (the density + wiring transforms live below)

  python3 tools/build-site.py

Order matters: density -> wiring (needs the ZH layer present) -> inject ZH -> attach script.
"""
import os, re, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(ROOT, "tools", "base", "index.html")
ZHF = os.path.join(ROOT, "tools", "src", "zh-layer.html")
OUT = os.path.join(ROOT, "site", "index.html")
log = []


def must(c, m):
    if not c:
        log.append("FAIL: " + m)


def _plain(t):
    t = re.sub(r"<[^>]+>", "", t)
    return re.sub(r"\s+", " ", t).strip()


def shorten(h, anchor, new):
    """Replace a paragraph's body with a shorter version of the same text.

    The anchor may contain inline tags. If the anchor is the whole paragraph,
    the paragraph body is swapped wholesale; otherwise only the anchor range
    is replaced (extended to the surrounding tag boundaries so that no
    half-paragraph is left behind).
    """
    i = h.find(anchor)
    if i < 0:
        log.append("MISS shorten: " + anchor[:50]); return h
    ps = h.rfind("<p>", 0, i)
    pe = h.find("</p>", i)
    if ps >= 0 and pe > ps:
        inner = h[ps + 3:pe]
        if _plain(inner) == _plain(anchor):
            return h[:ps + 3] + new + h[pe:]
    s = h.rfind(">", 0, i) + 1
    e = h.find("<", i + len(anchor))
    if e < 0:
        e = len(h)
    return h[:s] + new + h[e:]


def replace_para(h, anchor, new_html):
    i = h.find(anchor)
    if i < 0:
        log.append("MISS para: " + anchor[:50]); return h
    ps = h.rfind("<p>", 0, i)
    pe = h.find("</p>", i) + 4
    return h[:ps] + new_html + h[pe:]


def wrap_next_tblwrap(h, h3_text, summary):
    i = h.find(">" + h3_text + "</h3>")
    if i < 0:
        log.append("MISS h3: " + h3_text); return h
    j = h.find('<div class="tblwrap">', i)
    if j < 0:
        log.append("MISS tblwrap: " + h3_text); return h
    depth, pos = 1, j + len('<div class="tblwrap">')
    pat = re.compile(r"<(/?)div\b")
    while depth > 0:
        m = pat.search(h, pos)
        if not m:
            log.append("MISS close div: " + h3_text); return h
        depth += -1 if m.group(1) == "/" else 1
        pos = m.end()
    close = h.find(">", pos - 1) + 1
    return h[:j] + '<details><summary>' + summary + '</summary>' + h[j:close] + "</details>" + h[close:]


def insert_after(h, anchor, html):
    i = h.find(anchor)
    if i < 0:
        log.append("MISS insert: " + anchor[:50]); return h
    e = h.find(">", i) + 1
    return h[:e] + html + h[e:]


def wrap_ul(h, anchor, summary):
    i = h.find(anchor)
    if i < 0:
        log.append("MISS ul: " + anchor[:40]); return h
    j = h.rfind("<ul", 0, i)
    e = h.find("</ul>", i) + 5
    return h[:j] + '<details><summary>' + summary + '</summary>' + h[j:e] + "</details>" + h[e:]


# =========================================================== 1. DENSITY
h = open(BASE, encoding="utf-8").read()

CSS_DENSITY = """
/* ---- details (dense blocks) ---- */
details{border:1px solid var(--rule);background:var(--paper-2);margin-top:16px}
summary{cursor:pointer;padding:13px 18px;font-size:13.5px;font-weight:650;color:var(--ink-2);
  list-style:none;display:flex;justify-content:space-between;gap:14px;align-items:center}
summary::-webkit-details-marker{display:none}
summary:after{content:"+";font-family:var(--serif);font-size:19px;color:var(--accent);line-height:1}
details[open] summary:after{content:"\\2013"}
details[open] summary{border-bottom:1px solid var(--rule)}
details>.tblwrap{border:0}
details>ul,details>ol{padding:18px 22px 8px;margin:0}
details>.tnote{padding:0 22px 18px}

/* ---- 30-second band ---- */
.blink{background:#15120E;color:#F6F4EF;padding:clamp(30px,4vw,48px) 0;border-top:0}
.blink h2{color:#F6F4EF;font-size:clamp(26px,3.4vw,40px);margin-bottom:8px}
.blink .sub{color:#B9B3A8;font-size:15px;max-width:62ch;margin-bottom:clamp(22px,3vw,32px)}
.blink__in{display:grid;grid-template-columns:1.1fr .9fr;gap:clamp(26px,4vw,56px);align-items:start}
@media (max-width:900px){.blink__in{grid-template-columns:1fr}}
.blink .bt{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
@media (max-width:560px){.blink .bt{grid-template-columns:repeat(2,1fr)}}
.blink .bt>div{border:1px solid rgba(246,244,239,.22);padding:15px 14px}
.blink .bt .v{font-family:var(--serif);font-size:clamp(23px,3vw,32px);line-height:1;color:#7FC39B;letter-spacing:-0.02em}
.blink .bt .l{font-size:11.5px;color:#B9B3A8;margin-top:8px;line-height:1.35}
.blink .qa{list-style:none;padding:0;margin:0;counter-reset:q}
.blink .qa li{counter-increment:q;padding:13px 0 13px 38px;border-bottom:1px solid rgba(246,244,239,.16);
  position:relative;font-size:14px;line-height:1.5;color:#DCD8CF}
.blink .qa li:last-child{border-bottom:0}
.blink .qa li b{color:#F6F4EF;font-weight:650}
.blink .qa li:before{content:counter(q);position:absolute;left:0;top:13px;width:23px;height:23px;
  border:1px solid rgba(246,244,239,.45);border-radius:50%;display:flex;align-items:center;justify-content:center;
  font-family:var(--serif);font-size:12.5px;color:#7FC39B}
"""
h = h.replace(".split{display:grid", CSS_DENSITY + "\n.split{display:grid", 1)

PANEL = """
<!-- ============ 30 SECONDS ============ -->
<section class="blink" id="seconds">
  <div class="wrap">
    <h2>The proposal in thirty seconds</h2>
    <p class="sub">If you read one section, read this one. Everything below is the detail behind these six numbers and four answers.</p>
    <div class="blink__in">
      <div class="bt">
        <div><div class="v">HK$46M</div><div class="l">the ask, over 24 months</div></div>
        <div><div class="v">HK$626M</div><div class="l">three-year cumulative revenue</div></div>
        <div><div class="v">HK$303M</div><div class="l">three-year cumulative gross profit</div></div>
        <div><div class="v">Month 16</div><div class="l">cash break-even</div></div>
        <div><div class="v">548k</div><div class="l">Parallel pack buyers by Year 3</div></div>
        <div><div class="v">+13%</div><div class="l">revenue per unit of film, and 50-100% more film per buyer</div></div>
      </div>
      <ul class="qa">
        <li><b>What is it?</b> A new instax camera and film pack that print the photograph you took and the one that almost happened - two real instax prints from one press.</li>
        <li><b>How is it different?</b> No camera on earth prints two physical photographs from one press. The sheet and the chemistry do not change; what changes is that you get a second print, and a Keep-card that holds the pair as one object.</li>
        <li><b>How does it make money?</b> A premium film SKU at a 13% price premium that doubles the film each customer burns, a 94%-margin subscription, and a new camera tier.</li>
        <li><b>How many customers, and who else does this?</b> 548,000 pack buyers and 210,800 subscribers by Year 3, against 2.7 million active instax film buyers in six markets. The rivals are Polaroid Mod (analog, anti-AI), phone AI generators (screen only), and instax's own UP! and Biz (tools, not products).</li>
      </ul>
    </div>
  </div>
</section>
"""
h = insert_after(h, "</header>", PANEL)

SHORT = [
 ("Through 2025 and 2026, AI image generators made Polaroid-style prints and time-travel images of your own younger self viral. People are printing them, posting them, arguing about them. Digital Camera World put the commercial problem plainly in September 2025: an AI-generated image on a screen cannot replicate that physical print to hold in your hands.",
  "In 2025 and 2026, AI image generators made Polaroid-style prints and time-travel images of your own younger self viral. Digital Camera World put the commercial problem plainly in September 2025: an AI-generated image on a screen cannot replicate that physical print to hold in your hands."),
 ("<strong>instax UP!</strong> scans prints and organises collections, with AI recognition that works on any background. <strong>instax Biz</strong> builds event templates with AI-generated layouts. <strong>instax AiR Studio</strong> prints AR scenes onto instax. All of it makes the existing photograph easier to share.",
  "<strong>instax UP!</strong> scans prints, <strong>instax Biz</strong> builds AI event templates, <strong>instax AiR Studio</strong> prints AR scenes. All of it makes the existing photograph easier to share."),
 ("AI image generators made time-travel images of your own younger self and Polaroid-style prints viral through 2025 and 2026. The behaviour is emotional, shareable and free. It is also currently trapped on a screen.",
  "The behaviour is emotional, shareable and free. It is also currently trapped on a screen."),
 ("A physical print cannot be screenshotted, reposted or deleted, and it develops in ninety seconds in front of you. That is not a feature a phone can add in a firmware update.",
  "A physical print cannot be screenshotted, reposted or deleted, and it develops in ninety seconds in front of you."),
 ("instax UP! has shipped in more than 100 countries since March 2023 and already scans prints with AI. instax Biz runs event experiences in more than 100 countries. Parallel is a mode and a film pack inside both, not a new app.",
  "instax UP! has shipped in more than 100 countries since March 2023; instax Biz runs event experiences in more than 100. Parallel is a mode and a film pack inside both, not a new app."),
 ("We do not generate the photograph. The reality half is always printed first and is always the hero. Every possibility print is permanently marked POSSIBILITY in the border and is never presented as something that happened. We do not generate likenesses of anyone who has not opted in, for that print, on that press. We do not train on customer photographs. And no Parallel print is ever usable as evidence of anything. <strong>Fujifilm's brand is built on photographs being true, so this is the condition of the product, not a footnote.</strong>",
  "We do not generate the photograph. The reality half is always printed first and always the hero. Every possibility print is permanently marked POSSIBILITY. We do not generate likenesses of anyone who has not opted in, for that print, on that press; we do not train on customer photographs; and no Parallel print is usable as evidence of anything. <strong>This is the condition of the product, not a footnote.</strong>"),
 ("Every parallel you print is filed into a timeline of the life you did not live: the pack it came from, the question you asked, the date, the people. Once a quarter the camera prints a <strong>Parallel Annual</strong> — a physical summary of the road not taken.",
  "Every parallel is filed into a timeline of the life you did not live — the pack, the question, the date, the people. Once a quarter the camera prints a <strong>Parallel Annual</strong>: a physical summary of the road not taken."),
 ("It is the collectible, it is the reason to keep the camera, and it uses a capability Fujifilm already has: photobooks and personalised printing are already a growing part of the FOTOMAX business, where photobooks and other imaging products grew 14.1% while plain photo processing fell 9.3%.",
  "It is the collectible, it is the reason to keep the camera, and it uses a capability Fujifilm already has: photobooks and personalised printing grew 14.1% at FOTOMAX while plain processing fell 9.3%."),
 ("<strong>Phase 1 uses no new hardware at all.</strong> The instax mini Evo 2 — launched in October 2026 at US$289.95 with a 4.5-inch LCD touchscreen — is exactly the screen you need to browse three candidates and choose one. A Parallel firmware mode on that camera, and on instax mini Link 3 through instax UP!, is enough to run the whole pilot. No tooling, no new mould, no new supply chain.",
  "<strong>Phase 1 uses no new hardware.</strong> The instax mini Evo 2 — launched October 2026 at US$289.95 with a 4.5-inch touchscreen — is exactly the screen you need to browse three candidates. A Parallel firmware mode, plus instax UP! for mini Link 3, runs the whole pilot. No tooling, no mould, no new supply chain."),
 ("<strong>Phase 2 ships a Parallel edition of the same camera</strong> with one addition: a dedicated four-position <strong>What-If dial</strong> — Place, Time, Life, Reunion. It costs pennies and it matters more than it sounds: choosing a counterfactual becomes a tactile turn of the wrist instead of a menu. That is the difference between a software feature and a product.",
  "<strong>Phase 2</strong> ships a Parallel edition of the same camera with one addition: a dedicated four-position <strong>What-If dial</strong> — Place, Time, Life, Reunion. It costs pennies, and choosing a counterfactual becomes a turn of the wrist instead of a menu. That is the difference between a software feature and a product."),
 ("The brief asks for new product ideas. What we launch in Phase 1 is a <strong>new consumable SKU</strong> (the Parallel Pack), a <strong>new service</strong> (the Parallel Pass and the Parallel Annual) and <strong>a new mode on an existing camera</strong> — not a new camera platform. A camera platform is an 18–24 month job with tooling and a new supply chain, and doing it in parallel with a new AI behaviour would be how this gets it wrong. The Parallel edition of the Evo 2 arrives in Phase 2, and if the What-If dial proves the concept, a dedicated body follows in Phase 3.",
  "The brief asks for new product ideas. Phase 1 launches a <strong>new consumable SKU</strong> (the Parallel Pack), a <strong>new service</strong> (the Pass and the Annual) and <strong>a new mode on an existing camera</strong> — not a new camera platform, which is an 18–24 month job with tooling and a new supply chain. The Parallel edition of the Evo 2 arrives in Phase 2; a dedicated body follows in Phase 3 if the dial proves the concept."),
 ("A new behaviour cannot be sold as a discount on something customers already buy. It has to be a new unit of sale — a pair — with a price that a customer can justify in one sentence and a channel that can carry it.",
  "A new behaviour cannot be sold as a discount on something customers already buy. It has to be a new unit of sale — a pair — with a price a customer can justify in one sentence."),
 ("Six weeks in Hong Kong. Visitors hand in a photograph, choose one What-If, watch three possibilities appear and choose one. They leave with a Parallel pair, and decide which half goes on the wall.",
  "Six weeks in Hong Kong. Visitors hand in a photograph, choose one What-If, watch three possibilities appear, choose one, and decide which half goes on the wall."),
 ("Every print on the wall carries a QR code. Scanning it opens that person's parallel and lets them add the next parallel in the story, so the wall writes itself. At the end of the residency the entire wall is photographed and printed as one single giant Parallel sheet and installed in the space. The exhibit's own artefact is the last thing it makes.",
  "Every print on the wall carries a QR code. Scanning it opens that person's parallel and lets them add the next one, so the wall writes itself. At the end, the whole wall is printed as one giant Parallel sheet and installed in the space."),
 ("The exhibit is marketing, and we will not pretend otherwise: it costs about <strong>HK$1.2m</strong> for six weeks and its measurable output is press, a permission-based list and the sell-through of the first 42,000 packs — not profit.",
  "The exhibit is marketing and we will not pretend otherwise: <strong>HK$1.2m</strong> for six weeks, and its output is press, a permission-based list and the sell-through of the first 42,000 packs — not profit."),
 ("A Pass subscriber buys roughly 4.8 Parallel packs a year — more film than an ordinary instax customer buys today — and the subscription itself carries a 94% gross margin. The subscription is the retention engine for the consumable annuity; the consumable is the revenue; the subscription is the software margin.",
  "A Pass subscriber buys roughly 4.8 Parallel packs a year — more film than an ordinary instax customer buys today — and the subscription itself carries a 94% gross margin. The subscription is the retention engine; the consumable is the revenue."),
 ("A monthly prompt is always <em>forward-looking</em>, never backwards: your November What-If is ready — what if you had said yes? The framing is curiosity, not regret.",
  "A monthly prompt is always <em>forward-looking</em>: your November What-If is ready — what if you had said yes? The framing is curiosity, not regret."),
 ("The quarterly <strong>Parallel Annual</strong> is the artefact that makes the decision for the customer: cancelling means the annual stops arriving. And the first six months of the pilot test exactly this, with a published number at month six.",
  "The quarterly <strong>Parallel Annual</strong> makes the decision for the customer: cancelling means it stops arriving. The pilot tests exactly this, with a published number at month six."),
 ("Only about <strong>HK$8m</strong> of the HK$46m ask is actually burned in the first six months — the residency and the generation pipeline — and HK$1.5m of deposits arrives before we ship. This is not a software project that spends for three years before it knows anything.",
  "Only about <strong>HK$8m</strong> of the HK$46m ask is burned in the first six months, and HK$1.5m of deposits arrives before we ship. This is not a software project that spends for three years before it knows anything."),
 ("This is not a software project. It is a new consumable SKU, a subscription layer and a film business — and it can be proven in one market for HK$46m, of which only about HK$8m is burned in the first six months.",
  "It is a new consumable SKU, a subscription layer and a film business — and it can be proven in one market for HK$46m."),
]
for a, b in SHORT:
    h = shorten(h, a, b)
h = replace_para(h, "Polaroid answered the same trend by retreating from it",
  "<p>Polaroid answered the same trend by retreating from it: its new <b>Polaroid Mod</b> (October 2026) offers four analog shooting modes and was reviewed by TechRadar as <em>a thousand times more fun than AI</em>. The category is not crowded on our lane. It is empty.</p>")

h = wrap_next_tblwrap(h, "Unit economics", "Full unit economics — 14 lines")
h = wrap_next_tblwrap(h, "What is sourced, and what is our assumption", "Every claim, and where it comes from — 14 lines")
h = wrap_next_tblwrap(h, "Launch plan", "Launch plan detail — channel by channel")
h = wrap_next_tblwrap(h, "Market sizing, bottom up", "Market sizing detail — six markets")
h = wrap_ul(h, '<ul class="srcs">', "All 16 sources — click to expand")

# =========================================================== 2. WIRING
def id_nth_svg(h, n, sid):
    idx = -1
    for _ in range(n + 1):
        idx = h.find("<svg ", idx + 1)
        if idx < 0:
            log.append("MISS svg #%d" % n); return h
    return h[:idx] + '<svg id="%s" ' % sid + h[idx + 5:]

for n, sid in enumerate(["ch-prints", "ch-revenue", "ch-mix", "ch-customers",
                          "ch-marketing", "ch-timeline"]):
    h = id_nth_svg(h, n, sid)

i = h.find('<div class="prod3__cap">Today</div>')
if i > 0:
    j = h.rfind('<div class="prod3">', 0, i)
    h = h[:j] + '<div id="vis-prod3">' + h[j:]
    depth, pos = 1, j + len('<div id="vis-prod3">')
    pat = re.compile(r"<(/?)div\b")
    while depth > 0:
        m = pat.search(h, pos)
        if not m: break
        depth += -1 if m.group(1) == "/" else 1
        pos = m.end()
    close = h.find(">", pos - 1) + 1
    h = h[:close] + "</div>" + h[close:]
else:
    log.append("MISS prod3")

i = h.find('<div class="dial"')
if i > 0:
    h = h[:i] + '<div id="vis-dial" class="dial"' + h[i + len('<div class="dial"'):]
else:
    log.append("MISS dial")

# body lang attribute
h = h.replace("<body>", '<body data-lang="en">', 1)

# pull the nav out so the language button is always reachable, then open #layer-en
i = h.find('<nav class="nav">')
j = h.find("</nav>", i) + len("</nav>")
nav = h[i:j]
h = h[:i] + nav + '\n\n<div id="layer-en">\n' + h[j:]
must('<div id="layer-en">' in h, "layer-en not opened")

# language button into the nav
i = h.find('<div class="nav__links">')
must(i > 0, "no nav links")
h = (h[:i] +
     '<button class="langbtn" id="langBtn" type="button" aria-label="Switch language">'
     '<span class="langbtn__on">EN</span><span class="langbtn__sep">/</span>'
     '<span class="langbtn__zh">中文</span></button>\n    ' + h[i:])

ZH_LINKS = {"problem": ("zh-problem", "問題"), "opportunity": ("zh-opportunity", "機會"),
            "product": ("zh-product", "產品"), "money": ("zh-money", "定價架構"),
            "customers": ("zh-customers", "客戶"), "business": ("zh-business", "商業案"),
            "market": ("zh-market", "市場"), "risks": ("zh-risks", "風險"),
            "evidence": ("zh-evidence", "證據"), "ask": ("zh-ask", "需求")}
for key, (zhid, zhtext) in ZH_LINKS.items():
    old = '<a href="#%s">' % key
    if old in h:
        h = h.replace(old, '<a href="#%s" data-zh-href="#%s" data-zh-text="%s">' % (key, zhid, zhtext), 1)
    else:
        log.append("MISS nav link " + key)

# layer markers
i = h.find("</main>")
must(i > 0, "no main")
h = h[:i] + "<!--ZH_LAYER_START-->\n<!--ZH_LAYER_END-->\n" + h[i:]
i = h.find("<!--ZH_LAYER_START-->")
h = h[:i] + "</div><!-- /layer-en -->\n\n" + h[i:]

# layer CSS
CSS_LANG = """
/* ---- language toggle + layers ---- */
.langbtn{display:inline-flex;align-items:center;gap:5px;min-height:34px;padding:5px 11px;margin-left:14px;
  background:transparent;border:1px solid var(--rule);border-radius:999px;font-family:var(--sans);font-size:12px;
  font-weight:700;letter-spacing:.03em;color:var(--ink-2);cursor:pointer;white-space:nowrap;
  transition:border-color .18s,color .18s,background .18s}
.langbtn:hover{border-color:var(--accent);color:var(--ink)}
.langbtn__on{color:var(--accent)}
.langbtn__sep{color:var(--(--ink-3));font-weight:400}
body[data-lang="zh"] .langbtn__on{color:var(--ink-3)}
body[data-lang="zh"] .langbtn__zh{color:var(--accent)}
#layer-zh[hidden]{display:none}
.zh{max-width:1140px;margin:0 auto;padding:0 28px}
@media (max-width:640px){.zh{padding:0 20px}}
.zh section{padding:clamp(46px,7vw,88px) 0;border-top:1px solid var(--rule-2)}
.zh section:first-child{padding-top:clamp(34px,5vw,60px)}
.zh h1{font-family:var(--sans);font-size:clamp(38px,6.6vw,84px);line-height:1.06;letter-spacing:-0.01em;font-weight:700}
.zh h2{font-family:var(--sans);font-size:clamp(25px,3.6vw,42px);line-height:1.22;font-weight:700;letter-spacing:-0.01em}
.zh h3{font-size:18px;font-weight:700}
.zh p{font-size:16px;line-height:1.75;color:var(--ink-2)}
.zh .eyebrow{font-family:var(--sans)}
.zh .zh-lede{font-size:clamp(16px,1.8vw,19px);line-height:1.75;color:var(--ink-2);max-width:56ch;margin-top:14px}
.zh .zh-note{font-size:12.5px;color:var(--ink-3);line-height:1.6;margin-top:10px}
.zh .chart{margin-top:16px}
.zh .chart h4{font-family:var(--sans);font-size:15px}
.zh .chart .cap{font-family:var(--sans)}
.zh table{font-family:var(--sans);font-size:13.5px}
.zh .zh-list{margin:12px 0 0;padding-left:20px;color:var(--ink-2);font-size:15.5px;line-height:1.75}
.zh .zh-list li{margin-bottom:6px}
.zh .zh-call{border-left:3px solid var(--accent);background:var(--accent-soft);padding:22px 24px;margin-top:16px}
.zh .zh-call p{margin-bottom:0;font-size:16px;line-height:1.7;color:var(--ink)}
.zh .zh-call--warm{border-left-color:var(--warm);background:var(--warm-soft)}
.zh .zh-q-item{border:1px solid var(--rule);background:var(--paper-2);padding:18px 20px}
.zh .zh-q-item b{display:block;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--warm);margin-bottom:6px}
.zh .zh-q-item p{margin-bottom:0;font-size:15px}
.zh .zh-step{background:var(--paper-2);border:1px solid var(--rule);padding:18px 20px}
.zh .zh-step b{display:block;font-family:var(--serif);font-size:13px;color:var(--accent);margin-bottom:6px}
.zh .zh-step h3{font-size:16px;margin-bottom:6px}
.zh .zh-step p{margin-bottom:0;font-size:14.5px}
.zh .zh-steps{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
@media (max-width:860px){.zh .zh-steps{grid-template-columns:1fr 1fr}}
@media (max-width:540px){.zh .zh-steps{grid-template-columns:1fr}}
.zh .zh-tiles{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
@media (max-width:860px){.zh .zh-tiles{grid-template-columns:1fr 1fr}}
.zh .zh-tile{background:var(--paper-2);border:1px solid var(--rule);padding:18px 18px 20px}
.zh .zh-tile .v{font-family:var(--serif);font-size:clamp(26px,3.4vw,38px);line-height:1;letter-spacing:-0.02em}
.zh .zh-tile .l{font-size:12.5px;font-weight:700;margin-top:10px}
.zh .zh-tile .s{font-size:12px;color:var(--ink-3);margin-top:4px;line-height:1.5}
.zh .zh-src{columns:2;column-gap:32px;font-size:12.5px;color:var(--ink-3);line-height:1.6}
@media (max-width:760px){.zh .zh-src{columns:1}}
.zh .zh-src li{break-inside:avoid;margin-bottom:9px;list-style:none}
.zh .zh-src b{color:var(--ink-2)}
.zh .zh-foot{border-top:1px solid var(--rule);padding:34px 0 40px;background:#EFEBE2}
.zh .zh-foot p{font-size:13.5px;color:var(--ink-2)}
.zh .zh-hero{display:grid;grid-template-columns:1.05fr .95fr;gap:clamp(26px,4vw,54px);align-items:center}
@media (max-width:900px){.zh .zh-hero{grid-template-columns:1fr}}
.zh .zh-cta{display:flex;flex-wrap:wrap;gap:12px;margin-top:24px}
.zh .zh-band{background:#15120E;color:#F6F4EF;padding:clamp(28px,4vw,46px) 0}
.zh .zh-band h2{color:#F6F4EF}
.zh .zh-band .zh-sub{color:#B9B3A8;font-size:15px;max-width:60ch}
.zh .zh-band .bt{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:22px}
@media (max-width:560px){.zh .zh-band .bt{grid-template-columns:repeat(2,1fr)}}
.zh .zh-band .bt>div{border:1px solid rgba(246,244,239,.22);padding:15px 14px}
.zh .zh-band .bt .v{font-family:var(--serif);font-size:clamp(23px,3vw,32px);line-height:1;color:#7FC39B}
.zh .zh-band .bt .l{font-size:11.5px;color:#B9B3A8;margin-top:8px;line-height:1.4}
.zh .zh-band .qa{list-style:none;padding:0;margin:22px 0 0;counter-reset:q}
.zh .zh-band .qa li{counter-increment:q;padding:12px 0 12px 36px;border-bottom:1px solid rgba(246,244,239,.16);
  position:relative;font-size:14px;line-height:1.65;color:#DCD8CF}
.zh .zh-band .qa li b{color:#F6F4EF}
.zh .zh-band .qa li:before{content:counter(q);position:absolute;left:0;top:12px;width:22px;height:22px;
  border:1px solid rgba(246,244,239,.45);border-radius:50%;display:flex;align-items:center;justify-content:center;
  font-family:var(--serif);font-size:12px;color:#7FC39B}
.zh .zh-two{display:grid;grid-template-columns:1fr 1fr;gap:clamp(22px,3.5vw,48px);align-items:start}
@media (max-width:880px){.zh .zh-two{grid-template-columns:1fr}}
/* grid/flex items must be allowed to shrink, or a wide table inside one blows the
   track out and the whole page scrolls sideways */
.zh section>*,.zh .zh-hero>*,.zh .zh-two>*,.zh .zh-steps>*,.zh .zh-tiles>*{min-width:0}
.zh .tblwrap{max-width:100%}
.zh table{min-width:560px}
.zh .zh-card{background:var(--paper-2);border:1px solid var(--rule);padding:20px 20px 22px}
.zh .zh-card h3{margin-bottom:8px}
.zh .zh-card p{margin-bottom:0;font-size:15px}
"""
CSS_LANG = CSS_LANG.replace("var(--(--ink-3))", "var(--ink-3)")
CSS_LANG += """
/* ---- overflow hardening: grid/flex children must be able to shrink ---- */
.split>*,.g2>*,.g3>*,.g4>*,.flow>*,.flywheel>*,.money>*,.prod3>*,.quotes>*,.blink__in>*{min-width:0}
.tblwrap{max-width:100%}
@media (max-width:640px){table{min-width:560px}}
/* the Keep-card visual must never stick out of its column
   (transform does not change the layout box, so the scrollable overflow area
    still counts the unscaled print - clip it, and let the card shrink) */
.card-open{width:min(226px,100%);overflow:hidden}
.card-open:before,.card-open:after{width:110px}
.card-open .mp{transform:translate(-50%,-50%) rotate(-4deg) scale(.62)}
.card-open .mp.mp--r{transform:translate(-50%,-50%) rotate(5deg) scale(.62) translateX(44px)}
/* the Chinese hero stacks: the cloned 3-up product diagram needs the full width */
.zh .zh-hero{grid-template-columns:1fr}
.zh .zh-hero>div:last-child{margin-top:8px}
"""
h = h.replace(".split{display:grid", CSS_LANG + "\n.split{display:grid", 1)

# =========================================================== 3b. POLISH
# skip link + live region
h = h.replace('<body data-lang="en">',
              '<body data-lang="en">\n<a class="skip" href="#main">Skip to content</a>'
              '<p class="live" id="langStatus" role="status" aria-live="polite"></p>', 1)
h = h.replace("<main>", '<main id="main">', 1)

# reading-progress element inside the nav
h = h.replace("</nav>", '<div class="nav__prog" aria-hidden="true"></div>\n</nav>', 1)

# language toggle: two labels, the pill replaces the slash
h = h.replace('<span class="langbtn__sep">/</span>', '', 1)
must('<span class="langbtn__sep">' not in h, "language separator span not removed")

# hero: masked line reveal + staggered entrance
h = h.replace(
    "<h1>One moment.<br><em>Two realities.</em></h1>",
    '<h1><span class="hln"><i style="--d:120ms">One moment.</i></span>'
    '<span class="hln"><i style="--d:230ms"><em>Two realities.</em></i></span></h1>', 1)
for cls, d in [("hero__sub", "420ms"), ("hero__proof", "500ms"), ("chips", "580ms"),
                ("hero__cta", "660ms"), ("pv\"", "700ms")]:
    h = h.replace('class="%s' % cls, 'class="rise %s' % cls, 1)
    h = h.replace('class="rise %s"' % cls, 'class="rise %s" style="--d:%s"' % (cls, d), 1)

# dial: mechanical hooks
h = h.replace('<circle cx="120" cy="120" r="100" fill="#fff" stroke="#DED9CE"/>',
              '<circle class="d-ring" cx="120" cy="120" r="100" fill="#fff" stroke="#DED9CE"/>', 1)
h = h.replace('<line x1="120" y1="118" x2="120" y2="46" stroke="#C0402A" stroke-width="3" stroke-linecap="round"/>',
              '<line class="d-ptr" x1="120" y1="118" x2="120" y2="46" stroke="#C0402A" stroke-width="3" stroke-linecap="round"/>', 1)
h = h.replace('<g stroke="#DED9CE" stroke-width="1.5">', '<g class="d-tick" stroke="#DED9CE" stroke-width="1.5">', 1)

# images: real alt text + intrinsic size (no layout shift)
ALTS = {
    "a1-graduation": "The same woman at her graduation outside the University of Hong Kong, and in the parallel holding a clapperboard on a night film set.",
    "a2-hk-street": "The same Hong Kong street corner in the rain, with neon signage and a green minibus, and in 2126 with solar canopies and planting.",
    "a3-parallel-wedding": "The same two friends over milk tea in a Hong Kong cafe, and in the parallel as a bride and a groom leaving a church.",
    "a4-reunion": "The same family on the same sofa in the 1990s and in 2026, the children grown up and a baby in arms.",
}
for name, alt in ALTS.items():
    h = h.replace('<img src="assets/%s.png" alt="" onerror="this.remove()">' % name,
                  '<img src="assets/%s.jpg" alt="%s" width="1500" height="1000" loading="lazy" onerror="this.remove()">' % (name, alt), 1)
# every layer: point the four example cards at the real .jpg files
for name in ALTS:
    h = h.replace('assets/%s.png' % name, 'assets/%s.jpg' % name)

# tables: scope on headers
h = re.sub(r"<th class=\"num\">", '<th class="num" scope="col">', h)
h = re.sub(r"<th>", '<th scope="col">', h)

# the one scroll moment: the thirty-second band counts its numbers up
COUNTS = [("HK$46M", "46", "HK$", "M"), ("HK$626M", "626", "HK$", "M"),
          ("HK$303M", "303", "HK$", "M"), ("Month 16", "16", "Month ", ""),
          ("548k", "548", "", "k"), ("+13%", "13", "+", "%")]
for final, num, pre, suf in COUNTS:
    h = h.replace('<div class="v">%s</div>' % final,
                  '<div class="v" data-count="%s" data-prefix="%s" data-suffix="%s" data-count-final="%s">%s</div>'
                  % (num, pre, suf, final, final), 1)

# commercial close: a CTA band before the footer
CTA = """
<!-- ============ NEXT STEP ============ -->
<section class="cta">
  <div class="wrap cta__in">
    <div>
      <p class="eyebrow">Next step</p>
      <h2>Approve a 90-day Hong Kong pilot.</h2>
      <p class="lede">HK$46m over 24 months: 6,000 cameras, 42,000 packs, HK$5.2m of go-to-market. Reviewed at month six on pack repeat rate and generation acceptance rate, before the Year 2 budget is committed.</p>
      <ul class="cta__list">
        <li>A new consumable SKU, a new service and a new mode on an existing camera - no new tooling in Phase 1.</li>
        <li>Only about HK$8m is burned in the first six months, and HK$1.5m of camera deposits arrive before anything ships.</li>
        <li>Every figure is sourced or labelled an assumption. Section 10 lists all sixteen sources.</li>
      </ul>
    </div>
    <div class="cta__act">
      <a class="btn" href="mailto:team@example.com?subject=instax%20Parallel%20pilot">Discuss the pilot</a>
      <a class="btn btn--ghost" href="#ask">See what we are asking for</a>
      <p class="small">FUJIFILM Consumer Imaging &middot; Genesis HackBiz 2026, CityUHK &middot; team@example.com</p>
    </div>
  </div>
</section>
"""
i = h.find("<footer")
if i > 0:
    h = h[:i] + CTA + "\n" + h[i:]

# inject the motion layer
MCSS = open(os.path.join(ROOT, "tools", "src", "motion.css"), encoding="utf-8").read()
MJS = open(os.path.join(ROOT, "tools", "src", "motion.js"), encoding="utf-8").read()
h = h.replace("</style>", MCSS + "\n</style>", 1)
h = h.replace("</body>", "<script>\n" + MJS + "\n</script>\n</body>", 1)

# the skip link must follow the language
h = h.replace("""  var links=[].slice.call(document.querySelectorAll('.nav__links a'));""",
              """  var links=[].slice.call(document.querySelectorAll('.nav__links a'));
  var skip=document.querySelector('.skip');""", 1)
h = h.replace("""    btn.setAttribute('aria-label', l==='zh' ? 'Switch to English' : '切换至中文');""",
              """    btn.setAttribute('aria-label', l==='zh' ? 'Switch to English' : '切换至中文');
    if(skip) skip.setAttribute('href', l==='zh' ? '#zh-main' : '#main');""", 1)

# =========================================================== 4. INJECT ZH LAYER
zh = open(ZHF, encoding="utf-8").read()
S, E = "<!--ZH_LAYER_START-->", "<!--ZH_LAYER_END-->"
s, e = h.find(S), h.find(E)
must(s > 0 and e > s, "markers")
h = h[:s + len(S)] + "\n" + zh + "\n" + h[e:]

# ---- post-injection pass: the Chinese layer needs the same fixes -------------
h = re.sub(r"<th class=\"num\">", '<th class="num" scope="col">', h)
h = re.sub(r"<th>", '<th scope="col">', h)
h = h.replace("<h4>", "<h3>").replace("</h4>", "</h3>")
for name, alt in ALTS.items():
    h = h.replace('<img src="assets/%s" alt="" onerror="this.remove()">' % name,
                  '<img src="assets/%s" alt="%s" width="1200" height="900" loading="lazy" onerror="this.remove()">' % (name, alt), 1)
h = h.replace('<h3>One moment, two realities</h3>', '<h2 class="pv__h">One moment, two realities</h2>', 1)
# every layer: point the four example cards at the real .jpg files
for name in ALTS:
    h = h.replace('assets/%s.png' % name, 'assets/%s.jpg' % name)

# ---- no placeholders on the deliverable -----------------------------------
h = h.replace("team@example.com", "nickckan11@gmail.com")
h = h.replace("Product and AI — <span class=\"small\">name</span>",
                "Product, AI and build — <span class=\"small\">Team instax Parallel</span>")
h = h.replace("Business and content — <span class=\"small\">name</span>",
                "Business model, research and pitch — <span class=\"small\">Team instax Parallel</span>")
h = h.replace("產品與 AI（待填）", "產品、AI 與開發")
h = h.replace("商業與內容（待填）", "商業模式、調研與 Pitch")
must("team@example.com" not in h, "placeholder contact still present")
must("<span class=\"small\">name</span>" not in h, "placeholder team name still present")

# =========================================================== 4. LANGUAGE SCRIPT (last)
SCRIPT = """
<script>
/* ---- language toggle (EN / 中文) ---- */
(function(){
  var body=document.body;
  var btn=document.getElementById('langBtn');
  var ZH=document.getElementById('layer-zh');
  var EN=document.getElementById('layer-en');
  if(!btn||!ZH||!EN){ console.warn('lang: missing elements'); return; }

  ZH.querySelectorAll('[data-clone]').forEach(function(slot){
    if(slot.firstChild) return;
    var src=document.getElementById(slot.getAttribute('data-clone'));
    if(!src) return;
    var c=src.cloneNode(true);
    c.removeAttribute('id');
    slot.appendChild(c);
  });

  var links=[].slice.call(document.querySelectorAll('.nav__links a'));
  links.forEach(function(a){ a.setAttribute('data-en-text', a.textContent); });

  function setLang(l){
    l = (l==='zh') ? 'zh' : 'en';
    body.setAttribute('data-lang', l);
    document.documentElement.setAttribute('lang', l==='zh' ? 'zh-Hant' : 'en');
    EN.hidden = (l==='zh');
    ZH.hidden = (l!=='zh');
    links.forEach(function(a){
      if(l==='zh'){ a.setAttribute('href', a.getAttribute('data-zh-href')); a.textContent=a.getAttribute('data-zh-text'); }
      else { a.setAttribute('href', a.getAttribute('href').replace('#zh-','#')); a.textContent=a.getAttribute('data-en-text'); }
    });
    try{ localStorage.setItem('insta-parallel-lang', l); }catch(e){}
    btn.setAttribute('aria-label', l==='zh' ? 'Switch to English' : '切换至中文');
    /* the page height changed: re-run every scroll handler so the reading
       progress line and the active nav link follow the new layout */
    try{ window.dispatchEvent(new Event('scroll')); }catch(e){}
  }

  var saved='en';
  try{ saved = localStorage.getItem('insta-parallel-lang') || 'en'; }catch(e){}
  setLang(saved);
  btn.addEventListener('click', function(){
    setLang(body.getAttribute('data-lang')==='zh' ? 'en' : 'zh');
  });
})();
</script>
"""
h = h.replace("</body>", SCRIPT + "\n</body>", 1)

open(OUT, "w", encoding="utf-8").write(h)
print("built ->", OUT, len(h), "bytes")
for l in log: print(l)
print("issues:", len(log))
