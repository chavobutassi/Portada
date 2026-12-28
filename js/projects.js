(function () {
  // Idioma: misma preferencia que la portada
  var els = document.querySelectorAll('[data-es]'), btn = document.getElementById('lang');
  var EN = new Map(Array.prototype.map.call(els, function (e) { return [e, e.textContent]; }));
  function setLang(l) {
    els.forEach(function (e) { e.textContent = l === 'es' ? e.dataset.es : EN.get(e); });
    document.documentElement.lang = l; btn.textContent = l === 'es' ? 'EN' : 'ES';
  }
  var saved = null; try { saved = localStorage.getItem('lang'); } catch (e) {}
  setLang(saved === 'es' || saved === 'en' ? saved : ((navigator.language || 'en').toLowerCase().indexOf('es') === 0 ? 'es' : 'en'));
  btn.addEventListener('click', function () {
    var l = document.documentElement.lang === 'es' ? 'en' : 'es';
    setLang(l); try { localStorage.setItem('lang', l); } catch (e) {}
  });

  // Filtros (la categoría queda en la URL: /projects?cat=energy)
  var grid = document.querySelector('.grid'), buttons = document.querySelectorAll('[data-filter]');
  if (!grid) return;
  var valid = Array.prototype.map.call(buttons, function (b) { return b.dataset.filter; });
  function apply(cat, push) {
    if (valid.indexOf(cat) < 0) cat = 'all';
    var n = 0;
    grid.classList.toggle('filtered', cat !== 'all');
    grid.querySelectorAll('[data-cat]').forEach(function (el) {
      var show = cat === 'all' || el.dataset.cat === cat;
      el.hidden = !show; el.classList.remove('in');
      if (show) { void el.offsetWidth; el.classList.add('in'); if (el.classList.contains('card')) n++; }
    });
    buttons.forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.filter === cat)); });
    document.getElementById('count').textContent = n + ' projects';
    if (push) history.replaceState(null, '', cat === 'all' ? '/projects' : '/projects?cat=' + cat);
  }
  buttons.forEach(function (b) { b.addEventListener('click', function () { apply(b.dataset.filter, true); }); });
  apply(new URLSearchParams(location.search).get('cat') || 'all', false);
})();
