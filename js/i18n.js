// Selector ES / EN / IT común a todas las páginas. El italiano se descarga solo si se elige.
(function () {
  var LANGS = ['es', 'en', 'it'];
  var home = window.HOME_EN;                       // la Home está escrita en español; el resto, en inglés
  var els = document.querySelectorAll(home ? '[data-i]' : '[data-es]');
  var base = Array.prototype.map.call(els, function (e) { return e.textContent; });
  var attrs = [];                                  // atributos legibles por lectores de pantalla
  document.querySelectorAll('[aria-label],img[alt]').forEach(function (e) {
    ['aria-label', 'alt'].forEach(function (a) { var v = e.getAttribute(a); if (v) attrs.push([e, a, v]); });
  });
  var metas = document.querySelectorAll('meta[name="description"]');
  var meta = metas[0], metaBase = meta && meta.content, titleBase = document.title;
  var titleEl = document.querySelector('title'), want = 'en';

  function en(i) { return home ? home[els[i].dataset.i] : base[i]; }
  function paint(l) {
    var it = window.IT || {}, esA = window.ES_ATTR || {};
    function tr(s) { return l === 'it' ? (it[s] || s) : l === 'es' ? (esA[s] || s) : s; }
    Array.prototype.forEach.call(els, function (e, i) {
      e.textContent = l === 'it' ? tr(en(i)) : l === 'es' ? (home ? base[i] : e.dataset.es) : en(i);
    });
    attrs.forEach(function (a) { a[0].setAttribute(a[1], tr(a[2])); });
    if (home) {
      var T = window.HOME_META;
      document.title = T[l].title; if (meta) meta.content = T[l].desc;
    } else {
      document.title = l === 'es' ? titleEl.dataset.es : tr(titleBase);
      if (meta) meta.content = tr(metaBase);
    }
    document.documentElement.lang = l;
    document.querySelectorAll('.lang button').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.lang === l)); });
    document.dispatchEvent(new CustomEvent('langchange', { detail: l }));
  }
  function load(src, ok) { var s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = ok; document.head.appendChild(s); }
  function setLang(l) {
    want = l;
    var needs = (l === 'it' && !window.IT) ? '/js/lang-it.js' : (l === 'es' && !window.ES_ATTR) ? '/js/lang-es.js' : null;
    if (needs) load(needs, function () { if (want === l) paint(l); }); else paint(l);
  }
  var saved = null, query = new URLSearchParams(location.search).get('lang');
  try { saved = localStorage.getItem('lang'); } catch (e) {}
  var nav = (navigator.language || '').slice(0, 2).toLowerCase();
  var first = LANGS.indexOf(query) >= 0 ? query : LANGS.indexOf(saved) >= 0 ? saved : LANGS.indexOf(nav) >= 0 ? nav : 'en';
  setLang(first);
  document.querySelectorAll('.lang button').forEach(function (b) {
    b.addEventListener('click', function () { setLang(b.dataset.lang); try { localStorage.setItem('lang', b.dataset.lang); } catch (e) {} });
  });
})();
