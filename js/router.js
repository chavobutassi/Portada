// Vistas independientes por hash. Se conservan los anclajes existentes.
(function () {
  // Projects, Method, Experience y Contact tienen ruta propia: los anclajes anteriores redirigen.
  var MOVED = { proyectos: '/projects', energia: '/projects#energy', metodo: '/method',
                experiencia: '/experience', stack: '/experience#stack', contacto: '/contact' };
  var ROUTES = { inicio: 'home' };
  var views = document.querySelectorAll('[data-view]');
  var links = document.querySelectorAll('header nav a');
  function show() {
    var moved = MOVED[location.hash.slice(1)];
    if (moved) { location.replace(moved); return; }
    var view = ROUTES[location.hash.slice(1)] || 'home';
    views.forEach(function (v) { v.classList.toggle('is-active', v.dataset.view === view); });
    links.forEach(function (a) {
      if (ROUTES[a.hash.slice(1)] === view) a.setAttribute('aria-current', 'page');
      else a.removeAttribute('aria-current');
    });
    document.body.dataset.current = view;
    window.scrollTo({ top: 0, behavior: 'instant' });
  }
  window.addEventListener('hashchange', show);
  window.addEventListener('load', function () { window.scrollTo({ top: 0, behavior: 'instant' }); });
  show();
})();
