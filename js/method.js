(function () {
  var root = document.documentElement, mods = document.querySelectorAll('[data-module]'), tabs = document.querySelectorAll('[data-tab]');
  if (!mods.length) return;
  root.classList.add('tabs');

  // Un módulo por vez; la URL (/method#sql) conserva cuál se está viendo
  function show(move) {
    var id = location.hash.slice(1), found = false;
    mods.forEach(function (m) { if (m.dataset.module === id) found = true; });
    if (!found) id = mods[0].dataset.module;
    mods.forEach(function (m) { m.classList.toggle('on', m.dataset.module === id); });
    tabs.forEach(function (a) {
      if (a.dataset.tab === id) { a.setAttribute('aria-current', 'true'); a.parentNode.scrollLeft = a.offsetLeft - 24; }
      else a.removeAttribute('aria-current');
    });
    if (move) {
      var nav = document.querySelector('.modnav'), top = nav.getBoundingClientRect().top + window.scrollY - document.querySelector('header').offsetHeight;
      if (window.scrollY > top) window.scrollTo({ top: top, behavior: 'instant' });
    }
  }
  window.addEventListener('hashchange', function () { show(true); });
  show(false);

  function pick(buttons, panels, attr, value, state) {
    buttons.forEach(function (b) { b.setAttribute(state, String(b.dataset[attr] === value)); });
    panels.forEach(function (p) { p.classList.toggle('on', (p.dataset[attr] || p.id.slice(2)) === value); });
  }
  var stages = document.querySelectorAll('.stage'), details = document.querySelectorAll('.detail');
  stages.forEach(function (b) { b.addEventListener('click', function () { pick(stages, details, 'stage', b.dataset.stage, 'aria-expanded'); }); });
  var qb = document.querySelectorAll('button[data-q]'), qp = document.querySelectorAll('.query');
  qb.forEach(function (b) { b.addEventListener('click', function () { pick(qb, qp, 'q', b.dataset.q, 'aria-pressed'); }); });

  document.querySelectorAll('.copy').forEach(function (b) {
    b.addEventListener('click', function () {
      var label = b.firstElementChild, code = b.closest('.viewer').querySelector('code').textContent;
      if (!navigator.clipboard) return;
      navigator.clipboard.writeText(code).then(function () {
        var old = label.textContent; label.textContent = { es: 'Copiado', it: 'Copiato' }[root.lang] || 'Copied';
        setTimeout(function () { label.textContent = old; }, 1400);
      });
    });
  });
})();
