"""Contenido y armado de /contact y de la página 404."""

def build(T, t, page):
    def field(fid, label, control, err=None, optional=False):
        opt = f' <small>{T(t("(optional)","(opcional)"))}</small>' if optional else ""
        e = T(err, "p", "err").replace("<p ", f'<p id="e-{fid}" hidden ', 1) if err else ""
        return f'<div class="field"><label for="f-{fid}">{T(label)}{opt}</label>{control}{e}</div>'
    inp = lambda fid, typ, auto, extra: f'<input id="f-{fid}" name="{fid}" type="{typ}" autocomplete="{auto}" {extra}>'
    reasons = [("job", t("Job opportunity", "Oportunidad laboral")), ("project", t("Data or BI project", "Proyecto de datos o BI")),
               ("collaboration", t("Collaboration", "Colaboración")), ("other", t("Other", "Otro"))]
    select = ('<select id="f-reason" name="reason" required aria-describedby="e-reason">'
              + T(t("Choose an option", "Elegí una opción"), "option").replace("<option", '<option value=""', 1)
              + "".join(T(n, "option").replace("<option", f'<option value="{v}"', 1) for v, n in reasons) + "</select>")
    status = "".join(T(msg, "p", cls).replace("<p ", f'<p data-status="{k}" hidden ', 1) for k, cls, msg in [
        ("sending", "info", t("Sending your message…", "Enviando tu mensaje…")),
        ("sent", "ok", t("Message sent. Thank you, I will reply by email.", "Mensaje enviado. Gracias, voy a responder por email.")),
        ("failed", "bad", t("The message could not be sent. Please try again or write to claudio.butassi@gmail.com.", "No se pudo enviar el mensaje. Probá de nuevo o escribí a claudio.butassi@gmail.com.")),
        ("invalid", "bad", t("Please check the highlighted fields.", "Revisá los campos marcados.")),
        ("mailto", "info", t("Your email app should open with the message ready. It is not sent until you send it from there.", "Debería abrirse tu programa de correo con el mensaje listo. No se envía hasta que lo mandes desde ahí.")),
    ])
    form = f"""<form id="contact-form" class="panel" novalidate action="/api/contact" method="post">
{T(t("Send a message","Enviar un mensaje"),"h2")}
<p class="notice" data-status="offline" hidden>{T(t("Direct sending is not active yet. The button prepares the message in your email app.","El envío directo todavía no está activo. El botón prepara el mensaje en tu programa de correo."))}</p>
<noscript><p class="notice">{T(t("The form needs JavaScript. You can write to claudio.butassi@gmail.com.","El formulario necesita JavaScript. Podés escribir a claudio.butassi@gmail.com."))}</p></noscript>
<div class="two-f">{field("name", t("Name","Nombre"), inp("name","text","name",'required minlength="2" maxlength="80" aria-describedby="e-name"'), t("Enter your name.","Escribí tu nombre."))}
{field("email", t("Email"), inp("email","email","email",'required maxlength="120" aria-describedby="e-email"'), t("Enter a valid email address.","Escribí un email válido."))}
{field("company", t("Company","Empresa"), inp("company","text","organization",'maxlength="100"'), optional=True)}
{field("reason", t("Reason for contact","Motivo de contacto"), select, t("Choose a reason.","Elegí un motivo."))}</div>
{field("message", t("Message","Mensaje"), '<textarea id="f-message" name="message" rows="5" required minlength="20" maxlength="3000" aria-describedby="e-message"></textarea>', t("Write at least 20 characters.","Escribí al menos 20 caracteres."))}
<div class="hp" aria-hidden="true"><label>Website<input name="website" type="text" tabindex="-1" autocomplete="off"></label></div>
<button class="btn" type="submit"><span data-label="send" data-es="Enviar mensaje">Send message</span><span data-label="mailto" data-es="Abrir en mi correo" hidden>Open in my email app</span></button>
<div role="status" aria-live="polite">{status}</div>
{T(t("Your details are used only to reply. This site does not store your message.","Tus datos se usan solo para responderte. Este sitio no guarda tu mensaje."),"p","fine")}
</form>"""
    channels = [
        ("Email", "claudio.butassi@gmail.com", "mailto:claudio.butassi@gmail.com", t("Write an email","Escribir un email"), ""),
        ("LinkedIn", "linkedin.com/in/claudio-butassi", "https://www.linkedin.com/in/claudio-butassi", t("Open LinkedIn","Abrir LinkedIn"), ' target="_blank" rel="noopener"'),
        ("GitHub", "github.com/chavobutassi", "https://github.com/chavobutassi", t("Open GitHub","Abrir GitHub"), ' target="_blank" rel="noopener"'),
        ("CV", "PDF · Español", "/CV_Claudio_Butassi.pdf", t("Download CV","Descargar CV"), ' download'),
    ]
    ch = '<ul class="channels">' + "".join(
        f'<li><div><b>{n}</b><span>{v}</span></div><a class="btn alt" href="{u}"{x}>{T(a)}</a></li>' for n, v, u, a, x in channels) + "</ul>"
    chips = lambda xs: '<ul class="chips">' + "".join(T(x, "li") for x in xs) + "</ul>"
    roles = [t("Data Analyst"), t("BI Analyst"), t("Business Analyst"), t("Operations Analyst"), t("Energy Analytics")]
    modes = [t("Remote","Remoto"), t("Hybrid","Híbrido"), t("International opportunities","Oportunidades internacionales"), t("Open to relocation","Abierto a relocación")]
    facts = [(t("Citizenship","Ciudadanía"), t("Argentine and Italian","Argentina e italiana")), (t("Work authorization","Autorización de trabajo"), t("European Union","Unión Europea")),
             (t("Spanish","Español"), t("Native","Nativo")), (t("English","Inglés"), t("B2")), (t("Italian","Italiano"), t("Intermediate","Intermedio"))]
    dl = "<dl>" + "".join(f"<div>{T(a,'dt')}{T(b,'dd')}</div>" for a, b in facts) + "</dl>"
    body = f"""<div class="wrap">
<div class="intro"><div>{T(t("Let's talk about your data.","Hablemos de tus datos."),"h1")}
{T(t("Open to opportunities in Data Analytics, Business Intelligence, Energy Analytics and Operations.","Abierto a oportunidades en Data Analytics, Business Intelligence, Energy Analytics y Operaciones."),"p","lead")}</div></div>
<div class="contact-grid">{form}
<div class="side"><section class="panel" aria-labelledby="h-channels">{T(t("Direct channels","Canales directos"),"h2").replace("<h2",'<h2 id="h-channels"',1)}{ch}</section></div></div>
<div class="about"><section class="panel" aria-labelledby="h-av">{T(t("Professional availability","Disponibilidad profesional"),"h2").replace("<h2",'<h2 id="h-av"',1)}
{T(t("Available for","Disponible para"),"h3")}{chips(roles)}{T(t("Work arrangement","Modalidad"),"h3")}{chips(modes)}</section>
<section class="panel" aria-labelledby="h-int">{T(t("International profile","Perfil internacional"),"h2").replace("<h2",'<h2 id="h-int"',1)}{dl}</section></div>
</div><script src="/js/contact.js" defer></script>"""
    return page("/contact", t("Contact · Claudio Butassi", "Contacto · Claudio Butassi"),
                "Contact Claudio Butassi, Data and BI analyst: email, LinkedIn, GitHub and CV. Open to Data Analytics, BI, Energy Analytics and Operations roles.",
                "/assets/projects/vaca-muerta-og.jpg", body, ld='<link rel="stylesheet" href="/css/contact.css">\n', current="/contact")


def not_found(T, t, page):
    body = f"""<div class="wrap"><div class="intro"><div>{T(t("Page not found","Página no encontrada"),"h1")}
{T(t("The address does not exist or has moved.","La dirección no existe o cambió de lugar."),"p","lead")}
<div class="actions"><a class="btn" href="/">{T(t("Home","Inicio"))}</a><a class="btn alt" href="/projects">{T(t("Projects","Proyectos"))}</a><a class="btn alt" href="/contact">{T(t("Contact","Contacto"))}</a></div></div></div></div>"""
    return page("/404", t("Page not found · Claudio Butassi", "Página no encontrada · Claudio Butassi"), "This page does not exist.",
                "/assets/projects/vaca-muerta-og.jpg", body, current="", robots="noindex")
