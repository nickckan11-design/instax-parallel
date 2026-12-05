/* ===================================================================
   instax Parallel — motion controller
   One hero entrance, one scroll moment (the thirty-second band),
   a reading-progress line, live-region announcements, print handling.
   =================================================================== */
(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  /* mark the document as motion-capable BEFORE anything paints, so the CSS
     hidden start states only apply when the script is actually running */
  if (!reduce) document.documentElement.classList.add('motion');

  /* ---------- reading progress ---------- */
  var prog = document.querySelector('.nav__prog');
  var secs = [].slice.call(document.querySelectorAll('#layer-en > main section[id], #layer-en > section[id]'));
  var zhSecs = [].slice.call(document.querySelectorAll('#layer-zh section[id]'));
  var navLinks = [].slice.call(document.querySelectorAll('.nav__links a'));

  function onScroll() {
    var doc = document.documentElement;
    var max = doc.scrollHeight - window.innerHeight;
    if (prog) prog.style.transform = 'scaleX(' + (max > 0 ? Math.min(1, window.scrollY / max) : 0) + ')';

    /* current section in the nav, in whichever language is showing */
    var zh = document.body.getAttribute('data-lang') === 'zh';
    var list = zh ? zhSecs : secs;
    var best = null, bd = 1e9;
    list.forEach(function (s) {
      var d = Math.abs(s.getBoundingClientRect().top - 150);
      if (d < bd) { bd = d; best = s.id; }
    });
    if (best) {
      /* compare the bare section key on both sides:
         '#zh-money' -> 'money' and 'zh-money' -> 'money' */
      function key(s) { return (s || '').replace(/^#/, '').replace(/^zh-/, ''); }
      var want = key(best);
      navLinks.forEach(function (a) {
        if (key(a.getAttribute('href')) === want) a.setAttribute('aria-current', 'true');
        else a.removeAttribute('aria-current');
      });
    }
  }
  var ticking = false;
  window.addEventListener('scroll', function () {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(function () { onScroll(); ticking = false; });
  }, { passive: true });
  onScroll();

  /* ---------- the one scroll moment: the thirty-second band ---------- */
  var band = document.getElementById('seconds');
  function revealBand() { if (band) { band.classList.add('in'); countUp(band); } }
  if (band && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        revealBand();
        io.disconnect();
      });
    }, { threshold: 0.2 });
    io.observe(band);
    /* safety net: never leave the summary band invisible */
    setTimeout(revealBand, 2600);
  } else {
    revealBand();
  }

  /* ---------- number count-up (one time) ---------- */
  function countUp(scope) {
    var nodes = [].slice.call(scope.querySelectorAll('[data-count]'));
    if (!nodes.length) return;
    if (reduce) { nodes.forEach(function (n) { n.textContent = n.getAttribute('data-count-final') || n.textContent; }); return; }
    nodes.forEach(function (n) {
      var to = parseFloat(n.getAttribute('data-count'));
      var pre = n.getAttribute('data-prefix') || '';
      var suf = n.getAttribute('data-suffix') || '';
      var dec = (n.getAttribute('data-count').split('.')[1] || '').length;
      var t0 = null, dur = 900;
      function step(ts) {
        if (!t0) t0 = ts;
        var p = Math.min(1, (ts - t0) / dur);
        var e = 1 - Math.pow(1 - p, 3);
        var v = to * e;
        n.textContent = pre + (dec ? v.toFixed(dec) : Math.round(v).toLocaleString('en-US')) + suf;
        if (p < 1) requestAnimationFrame(step);
        else n.textContent = n.getAttribute('data-count-final') || (pre + to + suf);
      }
      requestAnimationFrame(step);
    });
  }

  /* ---------- hero entrance (once, on load) ---------- */
  function ready() {
    document.body.classList.add('is-ready');
    document.body.classList.add('is-loaded');
  }
  if (document.readyState === 'complete') requestAnimationFrame(ready);
  else window.addEventListener('load', function () { requestAnimationFrame(ready); });

  /* ---------- print: open every collapsed block, restore after ---------- */
  var wasOpen = [];
  window.addEventListener('beforeprint', function () {
    wasOpen = [].slice.call(document.querySelectorAll('details')).map(function (d) {
      var o = d.open; if (!o) d.open = true; return [d, o];
    });
  });
  window.addEventListener('afterprint', function () {
    wasOpen.forEach(function (p) { p[0].open = p[1]; });
    wasOpen = [];
  });

  /* ---------- announce the language switch ---------- */
  var status = document.getElementById('langStatus');
  var btn = document.getElementById('langBtn');
  if (btn && status) {
    btn.addEventListener('click', function () {
      var zh = document.body.getAttribute('data-lang') === 'zh';
      setTimeout(function () {
        status.textContent = zh ? 'Site language: English' : '網站語言：中文';
      }, 60);
    });
  }
})();
