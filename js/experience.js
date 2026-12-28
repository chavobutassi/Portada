// "Experience" y "Stack" comparten ruta: el menú marca el que corresponde
(function () {
  var nav = document.querySelectorAll('header nav a');
  function mark() {
    var want = location.hash === '#stack' ? '/experience#stack' : '/experience';
    nav.forEach(function (a) {
      if (a.getAttribute('href') === want) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
    });
  }
  window.addEventListener('hashchange', mark); mark();
})();
