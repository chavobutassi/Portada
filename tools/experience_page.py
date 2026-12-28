"""Contenido y armado de /experience."""
import html

def build(T, t, page, PROJECTS, ROOT):
    by = {p["slug"]: p for p in PROJECTS}
    ICON = {
        "data": '<path d="M4 19V11M10 19V5M16 19v-6M22 19H2"/>',
        "team": '<circle cx="9" cy="8" r="3"/><path d="M3 20c0-4 3-6 6-6s6 2 6 6M16 5a3 3 0 0 1 0 6M18 14c2 1 3 3 3 6"/>',
        "box": '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9zM4 7.5l8 4.5 8-4.5M12 12v9"/>',
        "plan": '<path d="M5 4h14v17H5zM9 2v4M15 2v4M8 11h8M8 15h5"/>',
        "shield": '<path d="M12 3l8 3v6c0 5-4 8-8 9-4-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
        "people": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-7 8-7s8 3 8 7"/>',
        "check": '<circle cx="12" cy="12" r="9"/><path d="M8 12l3 3 5-6"/>',
        "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
    }
    icon = lambda k: f'<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">{ICON[k]}</svg>'
    links = lambda slugs: " ".join(f'<a href="/projects/{s}">{T(by[s]["name"])}</a>' for s in slugs)
    tags = lambda xs: '<ul class="chips">' + "".join(T(x, "li") for x in xs) + "</ul>"

    # ---------- 1. Trayectoria ----------
    caps = [
        (t("Dashboard development", "Desarrollo de tableros"), ["vaca-muerta", "permian", "argo"]),
        (t("Data analysis", "Análisis de datos"), ["vaca-muerta", "greenedge"]),
        (t("ETL automation", "Automatización ETL"), ["vaca-muerta", "permian"]),
        (t("SQL queries", "Consultas SQL"), ["sosten", "vaca-muerta"]),
        (t("Data modeling", "Modelado de datos"), ["sosten", "greenedge"]),
        (t("Power BI"), ["vaca-muerta"]),
        (t("Python"), ["vaca-muerta", "permian", "gestion-hidrica"]),
        (t("KPI analysis", "Análisis de indicadores"), ["sosten", "gestion-hidrica", "field-ops-readiness"]),
        (t("Data quality", "Calidad de datos"), ["vaca-muerta", "permian"]),
    ]
    grid = '<ul class="caps">' + "".join(f'<li>{T(n,"b")}<span>{links(s)}</span></li>' for n, s in caps) + "</ul>"
    navy = [t("Leadership & team management", "Liderazgo y gestión de equipos"), t("Operational planning", "Planificación operativa"), t("Resource management", "Gestión de recursos"),
            t("Logistics coordination", "Coordinación logística"), t("Risk management", "Gestión de riesgos"), t("Decision support", "Apoyo a la decisión"),
            t("Process improvement", "Mejora de procesos"), t("Personnel administration", "Administración de personal")]
    intl = [t("International experience", "Experiencia internacional"), t("Multicultural environment", "Entorno multicultural"), t("Professional communication in English", "Comunicación profesional en inglés"),
            t("Team coordination", "Coordinación de equipos"), t("Adaptability", "Adaptabilidad"), t("United Nations experience", "Experiencia en Naciones Unidas")]

    def item(when, title, sub, text, extra):
        return f'<li><p class="when">{T(when)}</p><div class="card-x">{T(title,"h3")}{T(sub,"p","sub")}{T(text,"p")}{extra}</div></li>'
    line = '<ol class="timeline">' + "".join([
        item(t("2022 – Present", "2022 – hoy"), t("Data & BI Analyst · Independent", "Analista de Datos y BI · Independiente"),
             t("Independent project work, alongside my naval career. Not full-time corporate employment.", "Trabajo independiente por proyectos, en paralelo a mi carrera naval. No es un empleo corporativo de tiempo completo."),
             t("I design and build data products end to end: ingestion, quality control, modeling, dashboards and automated publishing. Each capability links to a project you can open.", "Diseño y construyo productos de datos de punta a punta: ingesta, control de calidad, modelado, tableros y publicación automatizada. Cada capacidad enlaza a un proyecto que se puede abrir."), grid),
        item(t("2010 – Present", "2010 – hoy"), t("Argentine Navy Officer · Marine Infantry", "Oficial de la Armada Argentina · Infantería de Marina"),
             t("Entered the Naval Academy in 2010. Active-duty officer.", "Ingreso a la Escuela Naval en 2010. Oficial en actividad."),
             t("In business terms: leading teams, planning with limited resources and keeping operations running. That includes coordinating logistics, administering personnel and giving decision makers timely information.", "En términos de empresa: conducir equipos, planificar con recursos limitados y sostener la operación. Incluye coordinar logística, administrar personal y dar a quienes deciden información a tiempo."), tags(navy)),
        item(t("2018"), t("UN Military Observer · UNFICYP, Cyprus", "Observador Militar de la ONU · UNFICYP, Chipre"),
             t("International assignment", "Asignación internacional"),
             t("Worked in a multinational United Nations mission, communicating professionally in English and coordinating with people from different cultures.", "Integré una misión multinacional de Naciones Unidas, con comunicación profesional en inglés y coordinación con personas de distintas culturas."), tags(intl)),
    ]) + "</ol>"

    # ---------- 2. Más allá de los datos ----------
    pairs = [
        ("team", t("Leadership", "Liderazgo"), t("Team management", "Gestión de equipos"), t("Setting priorities, assigning responsibilities and developing people.", "Fijar prioridades, asignar responsabilidades y formar personas.")),
        ("box", t("Logistics", "Logística"), t("Supply chain & resource optimization", "Cadena de suministro y optimización de recursos"), t("Knowing what is needed, where and when, before it runs out.", "Saber qué hace falta, dónde y cuándo, antes de que se agote.")),
        ("plan", t("Operational planning", "Planificación operativa"), t("Business operations", "Operaciones de negocio"), t("Turning an objective into a schedule, resources and follow-up.", "Convertir un objetivo en cronograma, recursos y seguimiento.")),
        ("shield", t("Risk management", "Gestión de riesgos"), t("Analytical decision support", "Apoyo analítico a la decisión"), t("Weighing alternatives and saying what the information does not cover.", "Comparar alternativas y decir lo que la información no cubre.")),
        ("people", t("Personnel management", "Gestión de personal"), t("Workforce analytics"), t("Availability, qualifications and workload as data to plan with.", "Disponibilidad, habilitaciones y carga de trabajo como datos para planificar.")),
        ("check", t("Process control", "Control de procesos"), t("Data quality & governance", "Calidad y gobierno de datos"), t("Clear records, traceability and checks before acting on a figure.", "Registros claros, trazabilidad y controles antes de actuar sobre una cifra.")),
    ]
    beyond = '<div class="pairs">' + "".join(
        f'<article>{icon(i)}<h3>{T(a)}<span aria-hidden="true">→</span>{T(b,"em")}</h3>{T(c,"p")}</article>' for i, a, b, c in pairs) + "</div>"

    # ---------- 3. Stack ----------
    site = ("https://github.com/chavobutassi/Portada", t("This portfolio ↗", "Este portfolio ↗"))
    stack = [
        (t("BI & visualization", "BI y visualización"), [("Power BI", ["vaca-muerta"]), ("Chart.js", ["vaca-muerta", "gestion-hidrica"]), ("Plotly", ["argo"])], ["DAX", "Power Query", "Qlik Sense"]),
        (t("Programming & analytics", "Programación y análisis"), [("SQL", ["sosten", "vaca-muerta"]), ("Python", ["vaca-muerta", "permian", "argo"]), ("Pandas", ["vaca-muerta", "greenedge"]), ("NumPy", ["gestion-hidrica", "argo"])], []),
        (t("Databases", "Bases de datos"), [("PostgreSQL", ["sosten"]), ("SQLite", ["greenedge"]), ("Supabase", ["sosten"])], ["MySQL", "Snowflake"]),
        (t("Data engineering", "Ingeniería de datos"), [("ETL", ["vaca-muerta", "permian", "greenedge"]), ("Data Quality", ["vaca-muerta", "permian"]), ("Data Modeling", ["sosten"]), ("APIs", ["permian", "argo"]), ("GitHub Actions", ["vaca-muerta", "permian", "field-ops-readiness"])], []),
        (t("Development & deployment", "Desarrollo y publicación"), [("Git", ["vaca-muerta", "sosten"]), ("GitHub", ["vaca-muerta", "operational-templates"]), ("Netlify", ["sosten"]), ("Render", ["argo"]), ("Vercel", site)], ["Streamlit"]),
    ]
    legend = (f'<div class="legend"><p><i class="dot on"></i>{T(t("Used in published projects: each one links to the evidence.","Usada en proyectos publicados: cada una enlaza a la evidencia."))}</p>'
              f'<p><i class="dot"></i>{T(t("No published evidence in this portfolio yet.","Sin evidencia publicada en este portfolio todavía."))}</p></div>')
    tech = legend + '<div class="stackgrid">'
    for name, used, other in stack:
        rows = ""
        for tool, ev in used:
            if isinstance(ev, tuple):
                ref = f'<a href="{ev[0]}" target="_blank" rel="noopener">{T(ev[1])}</a>'
            else:
                ref = links(ev)
            rows += f'<li><b><i class="dot on"></i>{tool}</b><span>{ref}</span></li>'
        more = ""
        if other:
            more = '<div class="other">' + "".join(f'<span><i class="dot"></i>{x}</span>' for x in other) + "</div>"
        tech += f'<article>{T(name,"h3")}<ul>{rows}</ul>{more}</article>'
    tech += "</div>"

    # ---------- 4. Perfil internacional ----------
    langs = [(t("Spanish", "Español"), t("Native", "Nativo")), (t("English", "Inglés"), t("B2")), (t("Italian", "Italiano"), t("Intermediate", "Intermedio"))]
    inter = ('<div class="intl"><dl>' + "".join(f"<div>{T(a,'dt')}{T(b,'dd')}</div>" for a, b in langs) + "</dl>"
             f'<div class="eu">{icon("globe")}{T(t("Italian citizenship","Ciudadanía italiana"),"b")}{T(t("Authorized to work in the European Union.","Autorizado para trabajar en la Unión Europea."),"p")}</div></div>')

    modules = [
        ("career", t("Career", "Trayectoria"), t("Professional experience", "Experiencia profesional"), line),
        ("operations", t("Beyond Data", "Más allá de los datos"), t("Beyond Data: Operational Experience", "Más allá de los datos: experiencia operativa"), beyond),
        ("stack", t("Tech Stack"), t("Tech Stack", "Stack técnico"), tech),
        ("international", t("International", "Internacional"), t("International Profile", "Perfil internacional"), inter),
    ]
    tabs = "".join(f'<a href="#{k}" data-tab="{k}">{T(n)}</a>' for k, n, *_ in modules)
    body = (f'<div class="wrap"><div class="intro head"><div>{T(t("Experience & Tech Stack","Experiencia y stack técnico"),"h1")}'
            f'{T(t("Operational management and leadership, combined with hands-on data analytics for business intelligence, operations and energy.","Gestión operativa y liderazgo, combinados con análisis de datos aplicado a inteligencia de negocio, operaciones y energía."),"p","lead")}</div>'
            f'<div class="actions"><a class="btn" href="/#contacto">{T(t("Contact","Contacto"))} →</a><a class="btn alt" href="/method">{T(t("Method","Método"))}</a><a class="btn alt" href="/projects">{T(t("Projects","Proyectos"))}</a></div></div>'
            f'<nav class="modnav" aria-label="Experience sections">{tabs}</nav>')
    for i, (k, short, title, inner) in enumerate(modules):
        pager = f'<a href="#{modules[i-1][0]}">← {T(modules[i-1][1])}</a>' if i else ""
        pager += (f'<a class="next" href="#{modules[i+1][0]}">{T(modules[i+1][1])} →</a>' if i + 1 < len(modules)
                  else f'<a class="next" href="/#contacto">{T(t("Contact","Contacto"))} →</a>')
        body += f'<section class="module" id="m-{k}" data-module="{k}" aria-labelledby="h-{k}">{T(title,"h2").replace("<h2", f"<h2 id=\"h-{k}\"",1)}{inner}<div class="modpager">{pager}</div></section>'
    body += '</div><script src="/js/method.js" defer></script><script src="/js/experience.js" defer></script>'
    return page("/experience", t("Experience & Tech Stack · Claudio Butassi", "Experiencia y stack · Claudio Butassi"),
                "Claudio Butassi: Data and BI analyst with operational leadership experience, tech stack with project evidence, and international profile.",
                "/assets/projects/vaca-muerta-og.jpg", body,
                ld='<link rel="stylesheet" href="/css/method.css">\n<link rel="stylesheet" href="/css/experience.css">\n', current="/experience")
