// Formulario de contacto. Solo confirma el envío cuando /api/contact responde que el correo salió.
(function () {
  var form = document.getElementById('contact-form'), btn = form.querySelector('button[type=submit]');
  var online = null, fields = ['name', 'email', 'reason', 'message'];
  function status(k) {
    form.querySelectorAll('[role=status] [data-status]').forEach(function (p) { p.hidden = p.dataset.status !== k; });
  }
  function setOnline(v) {
    online = v;
    form.querySelector('[data-status=offline]').hidden = v;
    form.querySelector('[data-label=send]').hidden = !v;
    form.querySelector('[data-label=mailto]').hidden = v;
  }
  fetch('/api/contact', { headers: { Accept: 'application/json' } })
    .then(function (r) { return r.ok ? r.json() : {}; })
    .then(function (d) { setOnline(d.configured === true); })
    .catch(function () { setOnline(false); });

  function valid(el) {
    var v = el.value.trim();
    if (el.name === 'name') return v.length >= 2;
    if (el.name === 'email') return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);
    if (el.name === 'message') return v.length >= 20;
    return v !== '';
  }
  function check(el) {
    var ok = valid(el);
    el.setAttribute('aria-invalid', String(!ok));
    document.getElementById('e-' + el.name).hidden = ok;
    return ok;
  }
  fields.forEach(function (n) {
    var el = form.elements[n];
    el.addEventListener('input', function () { if (el.getAttribute('aria-invalid') === 'true') check(el); });
  });

  function openMail(d) {
    var reason = form.elements.reason.selectedOptions[0].textContent;
    var body = d.message + '\n\n' + d.name + (d.company ? ' · ' + d.company : '') + '\n' + d.email;
    location.href = 'mailto:claudio.butassi@gmail.com?subject=' + encodeURIComponent(reason + ' — ' + d.name) + '&body=' + encodeURIComponent(body);
    status('mailto');
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var bad = fields.map(function (n) { return form.elements[n]; }).filter(function (el) { return !check(el); });
    if (bad.length) { status('invalid'); bad[0].focus(); return; }
    var data = {};
    ['name', 'email', 'company', 'reason', 'message', 'website'].forEach(function (n) { data[n] = form.elements[n].value.trim(); });
    if (!online) { openMail(data); return; }
    btn.disabled = true; status('sending');
    fetch('/api/contact', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) })
      .then(function (r) { return r.json().then(function (j) { if (!r.ok || j.ok !== true) throw new Error(); }); })
      .then(function () { form.reset(); fields.forEach(function (n) { form.elements[n].removeAttribute('aria-invalid'); }); status('sent'); if (window.va) window.va('event', { name: 'contact_sent' }); })
      .catch(function () { status('failed'); })
      .then(function () { btn.disabled = false; });
  });
})();
