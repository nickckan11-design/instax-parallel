/* ===================================================================
   instax Parallel — application layer
   1. language toggle (one page, text swapped in place)
   2. the comparison slider
   3. mobile drawer
   4. scroll reveals + count-ups
   5. reading progress + active nav link
   =================================================================== */
(function () {
  'use strict';

  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!reduce) document.documentElement.classList.add('motion');

  /* ------------------------------------------------------------------
     1. LANGUAGE — one DOM, the words change
     ------------------------------------------------------------------ */
  var body = document.body;
  var btn = document.getElementById('langBtn');

  function swapText(root) {
    var nodes = root.querySelectorAll('[data-zh]');
    for (var i = 0; i < nodes.length; i++) {
      var el = nodes[i];
      if (!el.getAttribute('data-en')) el.setAttribute('data-en', el.innerHTML);
      el.innerHTML = body.getAttribute('data-lang') === 'zh' ? el.getAttribute('data-zh') : el.getAttribute('data-en');
    }
    var alts = root.querySelectorAll('[data-zh-alt]');
    for (var j = 0; j < alts.length; j++) {
      var a = alts[j];
      if (!a.getAttribute('data-en-alt')) a.setAttribute('data-en-alt', a.getAttribute('alt') || '');
      a.setAttribute('alt', body.getAttribute('data-lang') === 'zh' ? a.getAttribute('data-zh-alt') : a.getAttribute('data-en-alt'));
    }
    var labels = root.querySelectorAll('[data-zh-aria]');
    for (var k = 0; k < labels.length; k++) {
      var l = labels[k];
      if (!l.getAttribute('data-en-aria')) l.setAttribute('data-en-aria', l.getAttribute('aria-label') || '');
      l.setAttribute('aria-label', body.getAttribute('data-lang') === 'zh' ? l.getAttribute('data-zh-aria') : l.getAttribute('data-en-aria'));
    }
  }

  function setLang(l) {
    l = (l === 'zh') ? 'zh' : 'en';
    body.setAttribute('data-lang', l);
    document.documentElement.setAttribute('lang', l === 'zh' ? 'zh-Hant' : 'en');
    swapText(document);
    try { localStorage.setItem('insta-parallel-lang', l); } catch (e) {}
    if (btn) btn.setAttribute('aria-label', l === 'zh' ? 'Switch to English' : '切换至中文');
    if (typeof window.__applyPair === 'function') window.__applyPair();
    if (typeof window.__splitWords === 'function') window.__splitWords();
    /* layout changed: re-run every scroll-dependent handler */
    try { window.dispatchEvent(new Event('scroll')); } catch (e) {}
  }

  var saved = 'en';
  try { saved = localStorage.getItem('insta-parallel-lang') || 'en'; } catch (e) {}
  setLang(saved);
  if (btn) btn.addEventListener('click', function () {
    setLang(body.getAttribute('data-lang') === 'zh' ? 'en' : 'zh');
  });

  /* ------------------------------------------------------------------
     2. COMPARISON SLIDER
     ------------------------------------------------------------------ */
  var cmp = document.getElementById('cmp');
  if (cmp) {
    var setX = function (pct) {
      pct = Math.max(0, Math.min(100, pct));
      cmp.style.setProperty('--x', pct.toFixed(2) + '%');
    };
    setX(50);
    var dragging = false;
    var fromEvent = function (e) {
      var r = cmp.getBoundingClientRect();
      var x = (e.touches ? e.touches[0].clientX : e.clientX) - r.left;
      setX((x / r.width) * 100);
    };
    var start = function (e) { dragging = true; fromEvent(e); if (e.cancelable) e.preventDefault(); };
    var move = function (e) { if (dragging) fromEvent(e); };
    var end = function () { dragging = false; };
    cmp.addEventListener('pointerdown', start);
    window.addEventListener('pointermove', move);
    window.addEventListener('pointerup', end);
    cmp.addEventListener('mousemove', function (e) { if (!dragging && e.buttons === 0) return; fromEvent(e); });

    /* pack tabs */
    var tabs = document.querySelectorAll('[data-cmp]');
    var imgs = { a: document.getElementById('cmpA'), b: document.getElementById('cmpB') };
    var capT = document.getElementById('cmpCap');
    var capB = document.getElementById('cmpCapB');
    var current = 'dream';

    var applyPair = function (key, animate) {
      var pair = window.__PAIRS__ && window.__PAIRS__[key];
      if (!pair) return;
      var zh = body.getAttribute('data-lang') === 'zh';
      var alt = zh ? (pair.zhAltA || pair.altA || '') : (pair.altA || '');
      current = key;
      /* both layers show the same diptych, cropped to one panel each */
      if (imgs.a) { imgs.a.src = pair.a; imgs.a.setAttribute('alt', alt); }
      if (imgs.b) { imgs.b.src = pair.a; imgs.b.setAttribute('alt', alt); }
      if (capT) capT.textContent = zh ? (pair.zhTitle || pair.title) : pair.title;
      if (capB) capB.textContent = zh ? (pair.zhTitleB || pair.titleB) : pair.titleB;
      for (var i = 0; i < tabs.length; i++) {
        tabs[i].setAttribute('aria-selected', tabs[i].getAttribute('data-cmp') === key ? 'true' : 'false');
      }
      if (animate && !reduce) {
        setX(100);
        requestAnimationFrame(function () {
          setTimeout(function () { setX(50); }, 30);
        });
      }
    };
    window.__applyPair = function () { applyPair(current, false); };
    for (var t = 0; t < tabs.length; t++) {
      tabs[t].addEventListener('click', function () { applyPair(this.getAttribute('data-cmp'), true); });
    }
    applyPair('dream', false);
    /* animate the reveal once, the first time it comes into view */
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          if (!e.isIntersecting) return;
          io.disconnect();
          if (reduce) { setX(50); return; }
          setX(100);
          setTimeout(function () { setX(50); }, 260);
        });
      }, { threshold: 0.35 });
      io.observe(cmp);
    }
  }

  /* ------------------------------------------------------------------
     3. MOBILE DRAWER
     ------------------------------------------------------------------ */
  var burger = document.getElementById('burger');
  if (burger) {
    burger.addEventListener('click', function () {
      var open = document.body.classList.toggle('menu-open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    var drawerLinks = document.querySelectorAll('.drawer a');
    for (var d = 0; d < drawerLinks.length; d++) {
      drawerLinks[d].addEventListener('click', function () {
        document.body.classList.remove('menu-open');
        if (burger) burger.setAttribute('aria-expanded', 'false');
      });
    }
  }

  /* ------------------------------------------------------------------
     4. WORD-BY-WORD HEADING REVEAL
     ------------------------------------------------------------------ */
  /* A heading is split into its original whitespace-separated segments.
     A segment that contains Chinese characters is broken into single
     characters (punctuation stays attached to the character before it);
     every other segment stays whole. The segments are re-joined with the
     original single spaces, so the wording never changes. */
  var CJK_ANY = /[\u3000-\u303f\u4e00-\u9fff\uff00-\uffef]/;
  var CJK_PUNCT = /^[\u3000-\u303f\uff00-\uffef\u2018\u2019\u201c\u201d\u00b7]$/;
  function segmentTokens(seg) {
    var out = [];
    var chars = Array.from(seg);
    var cur = '';
    for (var i = 0; i < chars.length; i++) {
      var ch = chars[i];
      if (CJK_PUNCT.test(ch) && cur) { cur += ch; }
      else { if (cur) out.push(cur); cur = ch; }
    }
    if (cur) out.push(cur);
    return out;
  }
  var wordHeads = [].slice.call(document.querySelectorAll('[data-wsplit]'));
  function splitWords() {
    for (var i = 0; i < wordHeads.length; i++) {
      var el = wordHeads[i];
      if (el.children.length) continue;              /* never split rich content */
      var text = (el.textContent || '').replace(/[\u3000]+/g, ' ').replace(/\s+/g, ' ').trim();
      if (!text) continue;
      var cjk = CJK_ANY.test(text);
      var step = cjk ? 24 : 14;
      var cap = cjk ? 640 : 460;
      var segs = text.split(' ');
      var html = '';
      var idx = 0;
      for (var s = 0; s < segs.length; s++) {
        if (!segs[s]) continue;
        var toks = CJK_ANY.test(segs[s]) ? segmentTokens(segs[s]) : [segs[s]];
        for (var j = 0; j < toks.length; j++) {
          var d = Math.min(cap, idx * step);
          idx++;
          html += '<span class="w" style="--d:' + d + 'ms">' + toks[j] + '</span>';
        }
        if (s < segs.length - 1) html += ' ';
      }
      el.innerHTML = html;
    }
  }
  splitWords();
  window.__splitWords = splitWords;

  /* ------------------------------------------------------------------
     5. CURSOR LIGHT — the hero and every card
     ------------------------------------------------------------------ */
  function spotlight(el) {
    if (!el) return;
    el.addEventListener('pointermove', function (e) {
      var r = el.getBoundingClientRect();
      el.style.setProperty('--mx', ((e.clientX - r.left) / r.width * 100).toFixed(1) + '%');
      el.style.setProperty('--my', ((e.clientY - r.top) / r.height * 100).toFixed(1) + '%');
    });
  }
  spotlight(document.querySelector('.hero'));
  var lit = [].slice.call(document.querySelectorAll('.card,.persona,.step,.risk'));
  for (var l = 0; l < lit.length; l++) spotlight(lit[l]);

  /* ------------------------------------------------------------------
     6. MAGNETIC BUTTONS
     ------------------------------------------------------------------ */
  var magnets = [].slice.call(document.querySelectorAll('.btn'));
  for (var m = 0; m < magnets.length; m++) {
    (function (b) {
      b.addEventListener('pointermove', function (e) {
        if (reduce) return;
        var r = b.getBoundingClientRect();
        var dx = (e.clientX - r.left - r.width / 2) * 0.14;
        var dy = (e.clientY - r.top - r.height / 2) * 0.22;
        b.style.transform = 'translate(' + dx.toFixed(1) + 'px,' + dy.toFixed(1) + 'px)';
      });
      b.addEventListener('pointerleave', function () { b.style.transform = ''; });
    })(magnets[m]);
  }

  /* ------------------------------------------------------------------
     7. SCROLL REVEALS + COUNT-UPS
     ------------------------------------------------------------------ */
  var reveals = document.querySelectorAll('.rev');
  if ('IntersectionObserver' in window) {
    var rio = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        e.target.classList.add('in');
        rio.unobserve(e.target);
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -8% 0px' });
    for (var r = 0; r < reveals.length; r++) rio.observe(reveals[r]);
  } else {
    for (var r2 = 0; r2 < reveals.length; r2++) reveals[r2].classList.add('in');
  }

  function countUp(el) {
    var to = parseFloat(el.getAttribute('data-count'));
    if (isNaN(to)) return;
    var pre = el.getAttribute('data-prefix') || '';
    var suf = el.getAttribute('data-suffix') || '';
    var final = el.getAttribute('data-count-final') || (pre + to + suf);
    if (reduce) { el.textContent = final; return; }
    var dur = 900, t0 = null;
    var step = function (ts) {
      if (!t0) t0 = ts;
      var p = Math.min(1, (ts - t0) / dur);
      var e = 1 - Math.pow(1 - p, 3);
      el.textContent = pre + Math.round(to * e).toLocaleString('en-US') + suf;
      if (p < 1) requestAnimationFrame(step);
      else el.textContent = final;
    };
    requestAnimationFrame(step);
  }
  var counters = [].slice.call(document.querySelectorAll('[data-count]'))
    .filter(function (n) { return !n.closest('.scrolly'); });
  if ('IntersectionObserver' in window) {
    var cio = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        countUp(e.target);
        cio.unobserve(e.target);
      });
    }, { threshold: 0.5 });
    for (var c = 0; c < counters.length; c++) cio.observe(counters[c]);
  } else {
    for (var c2 = 0; c2 < counters.length; c2++) counters[c2].textContent = counters[c2].getAttribute('data-count-final') || counters[c2].textContent;
  }

  /* ------------------------------------------------------------------
     8. THE THIRTY SECONDS, TOLD BY SCROLLING
     A sticky summary: each number and each answer lights up as the
     section scrolls past, and every number counts up on its way in.
     If the panel does not fit the viewport, or the visitor asked for
     less motion, it falls back to a plain static block.
     ------------------------------------------------------------------ */
  var scrolly = document.querySelector('.scrolly');
  if (scrolly) {
    var sticky = scrolly.querySelector('.scrolly__sticky');
    var steps = [].slice.call(scrolly.querySelectorAll('[data-step]'))
      .sort(function (a, b) {
        return parseInt(a.getAttribute('data-step'), 10) - parseInt(b.getAttribute('data-step'), 10);
      });
    var rail = scrolly.querySelector('.scrolly__rail i');
    var scrollyReady = false;

    function activate(step) {
      if (step.classList.contains('on')) return;
      step.classList.add('on');
      var n = step.querySelector('[data-count]');
      if (n) countUp(n);
    }
    function activateAll() {
      for (var i = 0; i < steps.length; i++) activate(steps[i]);
    }
    function scrollyProgress() {
      var rect = scrolly.getBoundingClientRect();
      var span = scrolly.offsetHeight - window.innerHeight;
      if (span <= 0) return 1;
      return Math.min(1, Math.max(0, -rect.top / span));
    }
    function paint() {
      if (!scrollyReady) return;
      var p = scrollyProgress();
      if (rail) rail.style.transform = 'scaleX(' + p.toFixed(4) + ')';
      for (var i = 0; i < steps.length; i++) {
        if (p >= i / steps.length) activate(steps[i]);
      }
    }
    function scrollyFit() {
      /* does the sticky panel fit on screen? if not, do not make it sticky */
      var panel = scrolly.querySelector('.scrolly__panel');
      var need = panel ? panel.scrollHeight : sticky.scrollHeight;
      var fits = need <= window.innerHeight - 120;
      if (fits && !reduce) {
        scrolly.classList.remove('scrolly--static');
        scrollyReady = true;
        paint();
      } else {
        scrolly.classList.add('scrolly--static');
        scrollyReady = false;
        activateAll();
      }
    }
    window.addEventListener('scroll', paint, { passive: true });
    window.addEventListener('resize', scrollyFit);
    scrollyFit();
    window.__scrollyPaint = paint;
  }

  /* ------------------------------------------------------------------
     5. READING PROGRESS + ACTIVE NAV LINK
     ------------------------------------------------------------------ */
  var prog = document.querySelector('.nav__prog');
  var secs = [].slice.call(document.querySelectorAll('main section[id]'));
  var navLinks = [].slice.call(document.querySelectorAll('.nav__links a'));
  var ticking = false;

  function onScroll() {
    var doc = document.documentElement;
    var max = doc.scrollHeight - window.innerHeight;
    if (prog) prog.style.transform = 'scaleX(' + (max > 0 ? Math.min(1, window.scrollY / max) : 0) + ')';

    /* the product drifts a little slower than the page */
    var art = document.querySelector('.stage__art');
    if (art) {
      var dy = Math.min(70, window.scrollY * 0.055);
      art.style.transform = 'translate3d(0,' + dy.toFixed(1) + 'px,0)';
    }

    var best = null, bd = 1e9;
    for (var i = 0; i < secs.length; i++) {
      var d = Math.abs(secs[i].getBoundingClientRect().top - 140);
      if (d < bd) { bd = d; best = secs[i].id; }
    }
    if (best) {
      for (var j = 0; j < navLinks.length; j++) {
        if (navLinks[j].getAttribute('href') === '#' + best) navLinks[j].setAttribute('aria-current', 'true');
        else navLinks[j].removeAttribute('aria-current');
      }
    }
  }
  window.addEventListener('scroll', function () {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(function () { onScroll(); ticking = false; });
  }, { passive: true });
  onScroll();

  /* hero entrance */
  function ready() {
    document.body.classList.add('is-ready');
    document.body.classList.add('is-loaded');
  }
  if (document.readyState === 'complete') requestAnimationFrame(ready);
  else window.addEventListener('load', function () { requestAnimationFrame(ready); });
})();
