"""Genera /projects, las páginas de detalle y el sitemap. Uso: python tools/build_projects.py"""
import html, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from PIL import Image
from projects_data import PROJECTS, CATS, AS_OF, t
SITE = "https://cjbutassi-datar.vercel.app"
esc = lambda s: html.escape(s, quote=True)

def T(pair, tag="span", cls=""):
    """Texto bilingüe: inglés en el HTML, español en data-es."""
    en, es = pair
    c = f' class="{cls}"' if cls else ""
    a = f' data-es="{esc(es)}"' if es != en else ""
    return f"<{tag}{c}{a}>{esc(en)}</{tag}>"

def ext(url): return ' target="_blank" rel="noopener"' if url.startswith("http") or url.endswith(".pdf") else ""

def img(key, alt, lazy=True, sizes="(max-width:760px) 100vw, 560px"):
    w, h = Image.open(ROOT / f"assets/projects/{key}.webp").size
    l = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return (f'<img src="/assets/projects/{key}.webp" srcset="/assets/projects/{key}-560.webp 560w, /assets/projects/{key}.webp {w}w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{esc(alt)}"{l}>')

NAV = [("/#inicio", t("Home", "Inicio")), ("/projects", t("Projects", "Proyectos")), ("/method", t("Method", "Método")),
       ("/#experiencia", t("Experience", "Experiencia")), ("/#stack", t("Stack")), ("/#contacto", t("Contact", "Contacto"))]

def page(path, title, desc, image, body, ld="", current="/projects"):
    nav = "".join(f'<a href="{u}"{" aria-current=\"page\"" if u==current else ""}>{T(n)}</a>' for u, n in NAV)
    url = SITE + path
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title data-es="{esc(title[1])}">{esc(title[0])}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#12161b">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Claudio Butassi">
<meta property="og:title" content="{esc(title[0])}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Source+Serif+4:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/projects.css">
{ld}</head>
<body>
<a class="skip" href="#main">{T(t("Skip to content","Saltar al contenido"))}</a>
<header><div class="wrap"><a class="logo" href="/#inicio">Claudio Butassi</a><nav aria-label="Main">{nav}</nav><button id="lang" type="button" aria-label="Cambiar idioma / Change language">ES</button></div></header>
<main id="main">
{body}
</main>
<footer>© 2026 Claudio Butassi · Data Analytics</footer>
<script src="/js/projects.js" defer></script>
</body>
</html>
"""

def buttons(p, detail=False):
    name = p["name"][0]
    b = ""
    if detail:
        b += f'<a class="btn" href="{p["live"]}"{ext(p["live"])}>{T(t("Live demo","Ver demo en vivo"))} ↗</a>'
    else:
        b += f'<a class="btn" href="/projects/{p["slug"]}" aria-label="View project: {esc(name)}">{T(t("View Project","Ver proyecto"))} →</a>'
    if p["repo"]:
        b += f'<a class="btn alt" href="{p["repo"]}"{ext(p["repo"])} aria-label="GitHub: {esc(name)}">GitHub ↗</a>'
    return f'<div class="actions">{b}</div>'

def card(p, i):
    chips = "".join(f"<li>{esc(x)}</li>" for x in p["tech"][:4])
    href = f'/projects/{p["slug"]}'
    return f"""<article class="card {p['layout']}" data-cat="{p['cat']}">
<a class="shot" href="{href}" tabindex="-1" aria-hidden="true">{img(p['slug'], p['name'][0]+' screenshot', lazy=i>0)}</a>
<div class="body"><p class="meta">{T(CATS[p['cat']], cls='cat')}{T(p['data'][1], cls='data '+p['data'][0])}</p>
<h2><a href="{href}">{T(p['name'])}</a></h2>
{T(p['summary'],'p','sum')}
<ul class="chips">{chips}</ul>
{buttons(p)}</div>
</article>"""

def basin(name, src, items, url):
    k = "".join(f"<div>{T(v,'b')}{T(l)}</div>" for v, l in items)
    return f'<article><h3>{name} {T(src,"small")}</h3><div class="kpis">{k}</div><a href="{url}" target="_blank" rel="noopener">{T(t("Open dashboard","Abrir el tablero"))} ↗</a></article>'

def index():
    filters = [("all", t("All Projects", "Todos"))] + list(CATS.items())
    fb = "".join(f'<button type="button" data-filter="{k}" aria-pressed="{"true" if k=="all" else "false"}">{T(v)} <em>{len(PROJECTS) if k=="all" else sum(p["cat"]==k for p in PROJECTS)}</em></button>' for k, v in filters)
    cards = [card(p, i) for i, p in enumerate(PROJECTS)]
    vm = basin("Vaca Muerta", t("Secretaría de Energía · Oct 2026", "Secretaría de Energía · oct 2026"),
               [(t("709"), t("thousand bbl/day", "mil bbl/día")), (t("+24.6%", "+24,6%"), t("year on year", "interanual")), (t("504"), t("new wells, 12 months", "pozos nuevos, 12 meses"))],
               "https://chavobutassi.github.io/vaca-muerta-analytics/")
    pm = basin("Permian", t("EIA · Nov 2026, estimate", "EIA · nov 2026, estimado"),
               [(t("6.87", "6,87"), t("million bbl/day", "millones de bbl/día")), (t("+0.9%", "+0,9%"), t("year on year", "interanual")), (t("276"), t("active rigs", "equipos activos"))],
               "https://chavobutassi.github.io/permian-analytics/")
    energy = f"""<section class="basins" id="energy" data-cat="energy" aria-labelledby="basins-title">
<div class="basins-head">{T(t("Two basins, one method","Dos cuencas, un mismo método"),'h2').replace('<h2','<h2 id="basins-title"',1)}
<a href="https://chavobutassi.github.io/permian-analytics/compare.html" target="_blank" rel="noopener">{T(t("See the full comparison","Ver la comparación completa"))} ↗</a></div>
<div class="two">{vm}{pm}</div>{T(t("Recent data is provisional and may be revised.","Los datos recientes son provisorios y pueden revisarse."),'p','fine')}</section>"""
    grid = "\n".join(cards[:3]) + "\n" + "\n".join(cards[3:])
    body = f"""<div class="wrap">
<div class="intro"><div>{T(t("Projects","Proyectos"),'h1')}{T(t("Data analytics case studies in energy, business intelligence and operations, from the business question to the working product.","Casos de estudio de datos en energía, inteligencia de negocio y operaciones, desde la pregunta de negocio hasta el producto funcionando."),'p','lead')}</div></div>
<div class="filters" role="group" aria-label="Project categories">{fb}</div>
<p class="sr" id="count" aria-live="polite"></p>
<div class="grid">
{cards[0]}
{energy}
{"".join(cards[1:])}
</div></div>"""
    return page("/projects", t("Projects · Claudio Butassi · Data Analytics", "Proyectos · Claudio Butassi · Data Analytics"),
                "Case studies in Energy Analytics, Business Intelligence and Operations Analytics by Claudio Butassi.",
                "/assets/projects/vaca-muerta-og.jpg", body)

SECTIONS = [("overview", t("Overview", "Resumen")), ("problem", t("Business Problem", "Problema de negocio")), ("sources", t("Data Sources", "Fuentes de datos")),
            ("architecture", t("Technical Architecture", "Arquitectura técnica")), ("processing", t("Data Processing", "Procesamiento")), ("metrics", t("Key Metrics", "Métricas clave")),
            ("results", t("Results & Insights", "Resultados e insights")), ("stack", t("Technology Stack", "Stack tecnológico")), ("demo", t("Live Demo", "Demo en vivo")), ("repository", t("GitHub Repository", "Repositorio GitHub"))]
PENDING = T(t("To be completed: no verifiable results published for this project yet.", "Pendiente: este proyecto todavía no publica resultados verificables."), "p", "pending")

def detail(i, p):
    prev, nxt = PROJECTS[i-1], PROJECTS[(i+1) % len(PROJECTS)]
    lst = lambda xs: "<ul class='list'>" + "".join(f"<li>{T(x)}</li>" for x in xs) + "</ul>"
    extra = "".join(f'<a class="btn alt" href="{u}"{ext(u)}>{T(n)} ↗</a>' for u, n in p["extra"])
    gallery = "".join(f'<figure>{img(k, n[0])}<figcaption>{T(n)}</figcaption></figure>' for k, n in p.get("gallery", []))
    content = {
        "overview": T(p["overview"], "p"), "problem": T(p["problem"], "p"), "sources": lst(p["sources"]),
        "architecture": "<ol class='flow'>" + "".join(T(x, "li") for x in p["arch"]) + "</ol>",
        "processing": lst(p["processing"]),
        "metrics": ("<div class='metrics'>" + "".join(f"<div>{T(v,'b')}{T(l)}</div>" for v, l in p["metrics"]) + "</div>" + T(AS_OF, "p", "fine")) if p["metrics"] else PENDING,
        "results": (lst(p["insights"]) if p["insights"] else PENDING) + gallery,
        "stack": "<ul class='chips'>" + "".join(f"<li>{esc(x)}</li>" for x in p["tech"]) + "</ul>",
        "demo": f'<div class="actions"><a class="btn" href="{p["live"]}"{ext(p["live"])}>{T(t("Open the live demo","Abrir la demo"))} ↗</a>{extra}</div>',
        "repository": f'<p><a href="{p["repo"]}"{ext(p["repo"])}>{esc(p["repo"].replace("https://",""))}</a></p>' if p["repo"] else PENDING,
    }
    toc = "".join(f'<a href="#{k}">{T(n)}</a>' for k, n in SECTIONS)
    secs = "".join(f'<section id="{k}" aria-labelledby="h-{k}">{T(n,"h2").replace("<h2", f"<h2 id=\"h-{k}\"",1)}{content[k]}</section>' for k, n in SECTIONS)
    body = f"""<div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/#inicio">{T(t("Home","Inicio"))}</a></li><li><a href="/projects">{T(t("Projects","Proyectos"))}</a></li><li aria-current="page">{T(p['name'])}</li></ol></nav>
<a class="back" href="/projects">← {T(t("Back to Projects","Volver a Proyectos"))}</a>
<div class="hero"><div><p class="meta">{T(CATS[p['cat']],cls='cat')}{T(p['data'][1],cls='data '+p['data'][0])}</p>{T(p['name'],'h1')}{T(p['summary'],'p','lead')}{buttons(p,True)}</div>
<figure>{img(p['slug'], p['name'][0]+' screenshot', lazy=False)}</figure></div>
<div class="case"><nav class="toc" aria-label="Sections">{toc}</nav><div class="doc">{secs}</div></div>
<nav class="pager" aria-label="Projects"><a href="/projects/{prev['slug']}" rel="prev"><small>← {T(t("Previous","Anterior"))}</small>{T(prev['name'])}</a><a href="/projects/{nxt['slug']}" rel="next"><small>{T(t("Next","Siguiente"))} →</small>{T(nxt['name'])}</a></nav>
</div>"""
    return page(f"/projects/{p['slug']}", t(f"{p['name'][0]} · Claudio Butassi", f"{p['name'][1]} · Claudio Butassi"),
                p["summary"][0], f"/assets/projects/{p['slug']}-og.jpg", body)

CODE = lambda s: re.sub(r"\b(SELECT|AS|ROUND|SUM|OVER|FROM|WHERE|GROUP BY|ORDER BY|WITH|BETWEEN|AND|LIMIT|current_date)\b", r"<b>\1</b>", html.escape(s, quote=False))
Q1 = """SELECT empresa_grupo AS empresa,
  ROUND(SUM(petroleo_m3) / 1e6, 2) AS mm_m3,
  ROUND(100 * SUM(petroleo_m3)
    / SUM(SUM(petroleo_m3)) OVER (), 1) AS pct
FROM produccion_mensual
WHERE anio = 2025
GROUP BY empresa_grupo
ORDER BY mm_m3 DESC
LIMIT 5;"""
Q2 = """SELECT frente, insumo,
       ROUND(dias_autonomia, 1) AS dias,
       semaforo
  FROM v_autonomia
 WHERE dias_autonomia < 2
 ORDER BY dias_autonomia;"""
Q3 = """WITH ventana AS (
  SELECT id_frente, id_insumo,
         SUM(cantidad) AS total_7d
    FROM v_consumo_diario
   WHERE fecha BETWEEN current_date - 7
                   AND current_date - 1
   GROUP BY id_frente, id_insumo
)"""
STEPS = [("volume", t("Volume and control", "Volumen y control")), ("sql", t("SQL on real data", "SQL sobre datos reales")),
         ("alerts", t("Alerts with SQL", "Alertas con SQL")), ("model", t("Data model", "Modelo de datos")), ("integration", t("Integration", "Integración"))]

def table(head, rows):
    h = "".join(T(x, "th") for x in head)
    r = "".join("<tr>" + "".join(T(c, "td") for c in row) + "</tr>" for row in rows)
    return f'<div class="scroll"><table><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table></div>'

def step(i, title, inner, slug):
    k, name = STEPS[i]
    case = t("See the case study", "Ver el caso de estudio")
    return (f'<section class="panel" id="{k}" aria-labelledby="h-{k}"><p class="num">{i+1} · {T(name)}</p>'
            f'{T(title, "h2").replace("<h2", f"<h2 id=\"h-{k}\"", 1)}{inner}<p class="more"><a href="/projects/{slug}">{T(case)} →</a></p></section>')

def method():
    figs = [(t("238,469", "238.469"), t("records", "registros")), (t("3,793", "3.793"), t("wells", "pozos")), (t("43"), t("companies", "empresas")),
            (t("146"), t("fields", "yacimientos")), (t("2006–2026"), t("period", "período"))]
    checks = [(t("Negative production", "Producción negativa"), t("high", "alta"), t("0")),
              (t("Future date", "Fecha futura"), t("high", "alta"), t("0")),
              (t("Invalid date", "Fecha inválida"), t("medium", "media"), t("0")),
              (t("No operator", "Sin empresa"), t("medium", "media"), t("0")),
              (t("No well ID", "Sin identificador de pozo"), t("high", "alta"), t("0")),
              (t("Water cut out of range", "Corte de agua fuera de rango"), t("low", "baja"), t("0")),
              (t("Monthly swing above ±50%", "Salto mensual mayor a ±50%"), t("medium", "media"), t("10"))]
    s1 = ('<div class="figs">' + "".join(f"<div>{T(v,'b')}{T(l)}</div>" for v, l in figs) + "</div>"
          + table([t("Quality check", "Chequeo de calidad"), t("Severity", "Severidad"), t("Records flagged", "Registros marcados")], checks)
          + T(t("Run of 12/28/2026, data through November 2026.", "Corrida del 28/12/2026, datos hasta noviembre de 2026."), "p", "fine")
          + f'<figure>{img("vaca-muerta-quality", "Vaca Muerta pipeline quality screen", sizes="(max-width:900px) 100vw, 860px")}'
          + T(t("Quality screen of the dashboard, captured on the 12/03/2026 run.", "Pantalla de calidad del tablero, capturada en la corrida del 03/12/2026."), "figcaption") + "</figure>")
    shares = [("YPF", "15.75", "54.1"), ("Vista Energy", "3.99", "13.7"), ("Pluspetrol", "2.18", "7.5"), ("Pan American Energy", "1.77", "6.1"), ("Shell", "1.75", "6.0")]
    rows = [(t(n), t(v, v.replace(".", ",")), t(p + "%", p.replace(".", ",") + " %")) for n, v, p in shares]
    s2 = (f'<div class="two"><pre tabindex="0"><code>{CODE(Q1)}</code></pre><div>'
          + table([t("Company", "Empresa"), t("Million m³", "Millones m³"), t("Share", "Participación")], rows)
          + T(t("PostgreSQL query on the monthly table published by the pipeline (3,521 rows).", "Consulta en PostgreSQL sobre la tabla mensual que publica el pipeline (3.521 filas)."), "p", "fine")
          + T(t("Reading: YPF accounts for more than half of the year’s oil.", "Lectura: YPF explica más de la mitad del petróleo del año."), "p", "take") + "</div></div>")
    red, amb = t("Critical", "Crítico"), t("Low", "Bajo")
    alerts = table([t("Site", "Frente"), t("Input", "Insumo"), t("Days", "Días"), t("Status", "Semáforo")],
        [(t("Frac set 1", "Set de fractura 1"), t("Diesel", "Gasoil"), t("0.9", "0,9"), red),
         (t("Frac set 1", "Set de fractura 1"), t("Frac sand", "Arena de fractura"), t("1.6", "1,6"), amb),
         (t("Loma Alta camp", "Campamento Loma Alta"), t("Drinking water", "Agua potable"), t("1.7", "1,7"), amb)])
    s3 = (f'<div class="two"><div><pre tabindex="0"><code>{CODE(Q2)}</code></pre><details><summary>'
          + T(t("See how consumption is calculated (view excerpt)", "Ver cómo se calcula el consumo (fragmento de la vista)"))
          + f'</summary><pre tabindex="0"><code>{CODE(Q3)}</code></pre></details></div><div>{alerts}'
          + T(t("Result of running the query on SOSTÉN’s fictional scenario.", "Resultado de ejecutar la consulta sobre el escenario ficticio de SOSTÉN."), "p", "fine")
          + T(t("Decision it supports: prioritize the diesel dispatch to frac set 1.", "Decisión que habilita: priorizar el despacho de gasoil al Set de fractura 1."), "p", "take") + "</div></div>")
    rel = [("frentes", "PK id_frente"), ("insumos", "PK id_insumo"), ("stock", "FK → frentes, insumos"), ("consumos", "FK → frentes, insumos"),
           ("rutas", "FK → frentes (origen, destino)"), ("flota", "FK → frentes, insumos"), ("viajes", "FK → rutas, flota, insumos")]
    s4 = ('<div class="diagram">' + (ROOT / "tools/sosten_model.svg").read_text(encoding="utf-8") + "</div>"
          + '<ul class="tables">' + "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in rel) + "</ul>"
          + T(t("7 of 11 tables shown. The database adds 10 KPI views and 5 triggers that enforce the rules.", "Se muestran 7 de las 11 tablas. La base suma 10 vistas de indicadores y 5 triggers que hacen cumplir las reglas."), "p", "fine"))
    flow = [(t("Official source", "Fuente oficial"), t("Argentina’s Secretariat of Energy", "Secretaría de Energía")),
            (t("ETL & validation", "ETL y validación"), t("Python with quality rules", "Python con reglas de calidad")),
            (t("Automation", "Automatización"), t("GitHub Actions, every Monday", "GitHub Actions, cada lunes")),
            (t("Published data", "Datos publicados"), t("CSV files", "Archivos CSV")), (t("Dashboards", "Tableros"), t("Web and Power BI", "Web y Power BI"))]
    pbi = next(u for u, n in PROJECTS[0]["extra"] if "powerbi" in u)
    s5 = ('<ol class="flow">' + "".join(f"<li>{T(a,'b')}{T(b)}</li>" for a, b in flow) + "</ol>"
          + f'<div class="actions"><a class="btn" href="{pbi}"{ext(pbi)}>{T(t("Open Power BI report","Abrir reporte Power BI"))} ↗</a></div>')
    body = "".join([
        step(0, t("How the Vaca Muerta data comes in", "Cómo entran los datos de Vaca Muerta"), s1, "vaca-muerta"),
        step(1, t("Who produced Vaca Muerta’s oil in 2025?", "¿Quién produjo el petróleo de Vaca Muerta en 2025?"), s2, "vaca-muerta"),
        step(2, t("What runs out of stock in under 2 days?", "¿Qué se queda sin stock en menos de 2 días?"), s3, "sosten"),
        step(3, t("SOSTÉN’s relational model", "El modelo relacional de SOSTÉN"), s4, "sosten"),
        step(4, t("From public data to dashboard (Vaca Muerta)", "Del dato público al tablero (Vaca Muerta)"), s5, "vaca-muerta")])
    toc = "".join(f'<a href="#{k}">{i+1} · {T(n)}</a>' for i, (k, n) in enumerate(STEPS))
    body = f"""<div class="wrap">
<div class="intro">{T(t("How I work with data","Cómo trabajo con datos"),'h1')}{T(t("A real query, model and data flow from my projects.","Una consulta, un modelo y un recorrido reales de mis proyectos."),'p','lead')}</div>
<div class="case method"><nav class="toc" aria-label="Sections">{toc}</nav><div class="doc">{body}</div></div></div>"""
    return page("/method", t("Method · Claudio Butassi · Data Analytics", "Método · Claudio Butassi · Data Analytics"),
                "How Claudio Butassi works with data: quality control, SQL, data model and integration, shown with real examples from his projects.",
                "/assets/projects/vaca-muerta-og.jpg", body, current="/method")

def write(rel, text):
    f = ROOT / rel; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(text, encoding="utf-8")

write("projects/index.html", index())
write("method/index.html", method())
for i, p in enumerate(PROJECTS): write(f"projects/{p['slug']}/index.html", detail(i, p))
urls = ["/", "/method", "/projects"] + [f"/projects/{p['slug']}" for p in PROJECTS]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
print("ok", len(PROJECTS))
