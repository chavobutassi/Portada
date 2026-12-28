(function () {
  // Filtros (la categoría queda en la URL: /projects?cat=energy)
  var grid = document.querySelector('.grid'), buttons = document.querySelectorAll('[data-filter]');
  if (!grid) return;
  var count = 0;
  function label() { var w = { es: ' proyectos', it: ' progetti' }[document.documentElement.lang] || ' projects'; document.getElementById('count').textContent = count + w; }
  document.addEventListener('langchange', label);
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
    count = n; label();
    if (push) history.replaceState(null, '', cat === 'all' ? '/projects' : '/projects?cat=' + cat);
  }
  buttons.forEach(function (b) { b.addEventListener('click', function () { apply(b.dataset.filter, true); }); });
  apply(new URLSearchParams(location.search).get('cat') || 'all', false);
})();
