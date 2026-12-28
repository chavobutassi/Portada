"""Genera /projects, las páginas de detalle y el sitemap. Uso: python tools/build_projects.py"""
import html, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from PIL import Image
from projects_data import PROJECTS, CATS, AS_OF, t
from method_page import build as method_page
from experience_page import build as experience_page
from contact_page import build as contact_page, not_found
import json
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

NAV = [("/", t("Home", "Inicio")), ("/projects", t("Projects", "Proyectos")), ("/method", t("Method", "Método")),
       ("/experience", t("Experience", "Experiencia")), ("/experience#stack", t("Stack")), ("/contact", t("Contact", "Contacto"))]

PERSON = {"@type": "Person", "@id": SITE + "/#person", "name": "Claudio Butassi", "url": SITE + "/", "jobTitle": "Data Analyst | Business Intelligence",
          "email": "mailto:claudio.butassi@gmail.com", "nationality": ["Argentina", "Italy"], "knowsLanguage": ["es", "en", "it"],
          "knowsAbout": ["Data Analytics", "Business Intelligence", "Energy Analytics", "Operations Analytics", "SQL", "Python", "Power BI"],
          "sameAs": ["https://www.linkedin.com/in/claudio-butassi", "https://github.com/chavobutassi"]}
WEBSITE = {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Claudio Butassi", "inLanguage": ["es", "en", "it"], "publisher": {"@id": SITE + "/#person"}}

def jsonld(*nodes):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": [PERSON, WEBSITE, *nodes]}, ensure_ascii=False).replace("<", "\\u003c") + "</script>"

def page(path, title, desc, image, body, ld="", current="/projects", robots="", node=None):
    nav = "".join(f'<a href="{u}"{" aria-current=\"page\"" if u==current else ""}>{T(n)}</a>' for u, n in NAV)
    url = SITE + path
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title data-es="{esc(title[1])}">{esc(title[0])}</title>{chr(10)+chr(60)+'meta name="robots" content="'+robots+'">' if robots else ""}
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#12161b">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Claudio Butassi">
<meta property="og:title" content="{esc(title[0])}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{image}">
<meta property="og:image:alt" content="{esc(title[0])}">
<meta property="og:locale" content="en_US">
<meta property="og:locale:alternate" content="es_AR">
<meta property="og:locale:alternate" content="it_IT">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title[0])}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{SITE}{image}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="preload" href="/assets/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/source-serif.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/projects.css">
{ld}{jsonld(node or {"@type": "WebPage", "@id": url, "url": url, "name": title[0], "description": desc, "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + "/#person"}})}
</head>
<body>
<a class="skip" href="#main">{T(t("Skip to content","Saltar al contenido"))}</a>
<header><div class="wrap"><a class="logo" href="/">Claudio Butassi</a><nav aria-label="Main">{nav}</nav><div class="lang" role="group" aria-label="Language"><button type="button" data-lang="es" lang="es" aria-pressed="false">ES</button><button type="button" data-lang="en" lang="en" aria-pressed="false">EN</button><button type="button" data-lang="it" lang="it" aria-pressed="false">IT</button></div></div></header>
<main id="main">
{body}
</main>
<footer>© 2026 Claudio Butassi · Data Analytics</footer>
<script src="/js/analytics.js" defer></script>
<script src="/js/i18n.js" defer></script>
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
<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">{T(t("Home","Inicio"))}</a></li><li><a href="/projects">{T(t("Projects","Proyectos"))}</a></li><li aria-current="page">{T(p['name'])}</li></ol></nav>
<a class="back" href="/projects">← {T(t("Back to Projects","Volver a Proyectos"))}</a>
<div class="hero"><div><p class="meta">{T(CATS[p['cat']],cls='cat')}{T(p['data'][1],cls='data '+p['data'][0])}</p>{T(p['name'],'h1')}{T(p['summary'],'p','lead')}{buttons(p,True)}</div>
<figure>{img(p['slug'], p['name'][0]+' screenshot', lazy=False)}</figure></div>
<div class="case"><nav class="toc" aria-label="Sections">{toc}</nav><div class="doc">{secs}</div></div>
<nav class="pager" aria-label="Projects"><a href="/projects/{prev['slug']}" rel="prev"><small>← {T(t("Previous","Anterior"))}</small>{T(prev['name'])}</a><a href="/projects/{nxt['slug']}" rel="next"><small>{T(t("Next","Siguiente"))} →</small>{T(nxt['name'])}</a></nav>
</div>"""
    return page(f"/projects/{p['slug']}", t(f"{p['name'][0]} · Claudio Butassi", f"{p['name'][1]} · Claudio Butassi"),
                p["summary"][0], f"/assets/projects/{p['slug']}-og.jpg", body,
                node={"@type": "CreativeWork", "@id": SITE + f"/projects/{p['slug']}", "url": SITE + f"/projects/{p['slug']}", "name": p["name"][0], "description": p["summary"][0],
                      "author": {"@id": SITE + "/#person"}, "keywords": ", ".join(p["tech"]), "image": SITE + f"/assets/projects/{p['slug']}-og.jpg"})

def write(rel, text):
    f = ROOT / rel; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(text, encoding="utf-8")

write("contact/index.html", contact_page(T, t, page))
write("404.html", not_found(T, t, page))
write("projects/index.html", index())
write("method/index.html", method_page(T, t, img, page, ext, PROJECTS, ROOT))
write("experience/index.html", experience_page(T, t, page, PROJECTS, ROOT))
for i, p in enumerate(PROJECTS): write(f"projects/{p['slug']}/index.html", detail(i, p))
urls = ["/", "/projects", "/method", "/experience", "/contact"] + [f"/projects/{p['slug']}" for p in PROJECTS]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
print("ok", len(PROJECTS))
