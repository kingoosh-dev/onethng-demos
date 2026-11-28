/* Neon: cinematic hero loader + chapter choreography, fitted title type, drop countdown, versus bars, most-wanted meter. */
(function () {
  'use strict';
  var doc = document;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var T = window.theme || {};
  function on(sel, fn) {
    var run = function (scope) {
      (scope || doc).querySelectorAll(sel).forEach(function (el) { if (el.dataset.nxReady) return; el.dataset.nxReady = '1'; try { fn(el); } catch (e) { console.error(e); } });
    };
    if (doc.readyState === 'loading') doc.addEventListener('DOMContentLoaded', function () { run(); }); else run();
    doc.addEventListener('shopify:section:load', function (e) { run(e.target); });
  }

  /* ---- Split a heading into words that can rise in one by one (keeps <em> and <br>) */
  function splitWords(el) {
    if (el.dataset.nxSplit) return;
    el.dataset.nxSplit = '1';
    var i = 0;
    (function walk(node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (child) {
        if (child.nodeType === 3) {
          var frag = doc.createDocumentFragment();
          child.textContent.split(/(\s+)/).forEach(function (part) {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.appendChild(doc.createTextNode(' ')); return; }
            var o = doc.createElement('span'); o.className = 'nx-w';
            var inner = doc.createElement('span'); inner.style.setProperty('--i', i++); inner.textContent = part;
            o.appendChild(inner); frag.appendChild(o);
          });
          child.replaceWith(frag);
        } else if (child.nodeType === 1 && child.tagName !== 'BR') walk(child);
      });
    })(el);
  }

  /* ---- Cinematic hero */
  var sceneLoad = null;
  function loadScene() {
    if (window.NeonCity) return Promise.resolve();
    if (!sceneLoad) sceneLoad = new Promise(function (res, rej) {
      var s = doc.createElement('script'); s.src = T.sceneUrl; s.async = true; s.onload = res; s.onerror = rej; doc.head.appendChild(s);
    });
    return sceneLoad;
  }
  function canWebGL() {
    try { var c = doc.createElement('canvas'); return !!(window.WebGLRenderingContext && (c.getContext('webgl2') || c.getContext('webgl'))); } catch (e) { return false; }
  }
  on('[data-nx-cine]', function (root) {
    root.querySelectorAll('[data-nx-words]').forEach(splitWords);
    var chaps = Array.prototype.slice.call(root.querySelectorAll('.nx-chap'));
    var num = root.querySelector('[data-nx-chap-num]');
    var sync = function () {
      var idx = 0;
      chaps.forEach(function (c, i) { if (c.classList.contains('is-active')) idx = i; });
      if (num) num.textContent = (idx < 9 ? '0' : '') + (idx + 1);
    };
    if ('MutationObserver' in window) chaps.forEach(function (c) { new MutationObserver(sync).observe(c, { attributes: true, attributeFilter: ['class'] }); });

    var canvas = root.querySelector('[data-nx-scene]');
    if (!canvas || !T.sceneUrl) return;
    var conn = navigator.connection;
    if ((conn && conn.saveData) || !canWebGL()) return;
    var start = function () {
      loadScene().then(function () {
        if (!window.NeonCity || !canvas.isConnected) return;
        var inst = window.NeonCity.mount(canvas, { reduceMotion: reduce });
        if (inst) root._nxScene = inst;
      }).catch(function () {});
    };
    var idle = window.requestIdleCallback || function (fn) { return setTimeout(fn, 200); };
    if (doc.readyState === 'complete') idle(start, { timeout: 1200 });
    else window.addEventListener('load', function () { idle(start, { timeout: 1200 }); }, { once: true });
  });
  doc.addEventListener('shopify:section:unload', function (e) {
    var r = e.target.querySelector('[data-nx-cine]');
    if (r && r._nxScene) { r._nxScene.destroy(); r._nxScene = null; }
  });

  /* ---- Fit giant words to the screen width */
  var fits = [];
  function fit(root) {
    var el = root.querySelector('[data-nx-fit-el]');
    if (!el) return;
    el.style.setProperty('--fit', 1);
    var prev = el.style.transform; el.style.transform = 'none';
    var avail = (el.parentElement.clientWidth || window.innerWidth) * 0.94;
    var w = el.scrollWidth;
    el.style.transform = prev;
    el.style.setProperty('--fit', Math.min(1, avail / Math.max(1, w)).toFixed(3));
  }
  on('[data-nx-fit]', function (root) {
    fits.push(root); fit(root);
    if (doc.fonts && doc.fonts.ready) doc.fonts.ready.then(function () { fit(root); });
  });
  var rt;
  window.addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(function () { fits.forEach(function (r) { if (r.isConnected) fit(r); }); }, 150); });

  /* ---- Drop countdown */
  on('[data-nx-drop]', function (root) {
    var at = Date.parse(root.dataset.at);
    var before = root.querySelector('[data-nx-before]'), after = root.querySelector('[data-nx-after]');
    var nums = {}; root.querySelectorAll('[data-u]').forEach(function (n) { nums[n.dataset.u] = n; });
    var pad = function (n) { return (n < 10 ? '0' : '') + n; };
    var last = {};
    function set(u, v) {
      var el = nums[u]; if (!el) return;
      var t = pad(v); if (last[u] === t) return;
      last[u] = t; el.textContent = t;
      if (!reduce) { el.classList.remove('is-tick'); void el.offsetWidth; el.classList.add('is-tick'); }
    }
    function live() { root.classList.add('is-live'); if (before) before.hidden = true; if (after) after.hidden = false; ['d', 'h', 'm', 's'].forEach(function (u) { set(u, 0); }); }
    if (isNaN(at)) { live(); return; }
    var timer;
    function tick() {
      var ms = at - Date.now();
      if (ms <= 0) { clearInterval(timer); live(); return; }
      var s = Math.floor(ms / 1000);
      set('d', Math.floor(s / 86400)); set('h', Math.floor(s % 86400 / 3600)); set('m', Math.floor(s % 3600 / 60)); set('s', s % 60);
    }
    tick(); timer = setInterval(tick, 1000);
  });

  /* ---- Versus bars */
  on('[data-nx-boss]', function (root) {
    var rounds = Array.prototype.slice.call(root.querySelectorAll('[data-nx-round]'));
    if (!rounds.length) return;
    var done = 0;
    function hit(r) {
      if (r.classList.contains('is-on')) return;
      r.classList.add('is-on'); done++;
      if (done === rounds.length) setTimeout(function () { root.classList.add('is-ko'); }, reduce ? 0 : 1400);
    }
    if (!('IntersectionObserver' in window) || reduce) { rounds.forEach(hit); return; }
    var io = new IntersectionObserver(function (es) { es.forEach(function (en) { if (en.isIntersecting) { hit(en.target); io.unobserve(en.target); } }); }, { threshold: 0.6 });
    rounds.forEach(function (r) { io.observe(r); });
  });

  /* ---- Most wanted: stars light up one at a time */
  on('[data-nx-wanted]', function (root) {
    var stars = Array.prototype.slice.call(root.querySelectorAll('[data-nx-star]'));
    var level = Math.max(1, Math.min(5, parseInt(root.dataset.level, 10) || 5));
    var light = function () { stars.forEach(function (s, i) { if (i < level) setTimeout(function () { s.classList.add('is-on'); }, reduce ? 0 : 250 + i * 260); }); };
    if (!('IntersectionObserver' in window)) { light(); return; }
    var io = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { light(); io.disconnect(); } }, { threshold: 0.45 });
    io.observe(root.querySelector('.nx-mw__meter') || root);
  });
})();
