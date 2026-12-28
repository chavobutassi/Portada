// Vercel Web Analytics (mismo origen, sin cookies). No se envían nombres, correos ni contenido de formularios.
(function () {
  if (navigator.globalPrivacyControl || navigator.doNotTrack === '1') return;
  window.va = window.va || function () { (window.vaq = window.vaq || []).push(arguments); };

  // La URL registrada no lleva parámetros (salvo utm_*) ni anclas.
  window.va('beforeSend', function (event) {
    var u = new URL(event.url);
    Array.from(u.searchParams.keys()).forEach(function (k) { if (k.indexOf('utm_') !== 0) u.searchParams.delete(k); });
    u.hash = '';
    return Object.assign({}, event, { url: u.toString() });
  });

  var s = document.createElement('script');
  s.defer = true;
  s.src = '/_vercel/insights/script.js';
  document.head.appendChild(s);

  function track(name, data) { window.va('event', { name: name, data: data }); }

  function onClick(e) {
    if (e.type === 'auxclick' && e.button !== 1) return;
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a) return;
    var u = new URL(a.href, location.href), page = location.pathname;
    var project = u.origin === location.origin && u.pathname.match(/^\/projects\/([a-z0-9-]+)$/);
    if (/\/CV_[^/]*\.pdf$/.test(u.pathname)) track('cv_download', { page: page });
    else if (/(^|\.)linkedin\.com$/.test(u.hostname)) track('linkedin_click', { page: page });
    else if (u.hostname === 'github.com') track('github_click', { page: page });
    else if (project) track('project_open', { project: project[1] });
    else if (u.origin === location.origin && u.pathname === '/contact') track('contact_click', { page: page });
  }
  document.addEventListener('click', onClick);
  document.addEventListener('auxclick', onClick);
})();
