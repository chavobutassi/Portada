"""Contenido y armado de /method. Las muestras de código en tools/snippets son copias textuales de los repositorios."""
import html, re

GH = "https://github.com/chavobutassi/"
KW = {
    "sql": "SELECT|AS|ROUND|SUM|COUNT|COALESCE|OVER|FROM|WHERE|GROUP BY|ORDER BY|WITH|BETWEEN|AND|OR|JOIN|LEFT|ON|CREATE|REPLACE|VIEW|FILTER|LIKE|DISTINCT|LIMIT|DESC|NULLIF|current_date",
    "py": "if|else|elif|for|in|and|or|not|def|return|len|str",
}
TOKEN = {k: re.compile(r"(?P<c>%s[^\n]*)|(?P<s>\"[^\"\n]*\"|'[^'\n]*')|(?P<k>\b(?:%s)\b)|(?P<n>\b\d+(?:\.\d+)?\b)" % ("--" if k == "sql" else "#", v)) for k, v in KW.items()}

def highlight(code, lang):
    out, last = [], 0
    for m in TOKEN[lang].finditer(code):
        out.append(html.escape(code[last:m.start()], quote=False))
        out.append(f'<span class="{m.lastgroup}">{html.escape(m.group(), quote=False)}</span>')
        last = m.end()
    out.append(html.escape(code[last:], quote=False))
    return "".join(out)


def build(T, t, img, page, ext, PROJECTS, ROOT):
    by = {p["slug"]: p for p in PROJECTS}

    def code(file, repo_path, extra=""):
        lang = "sql" if file.endswith(".sql") else "py"
        src = (ROOT / "tools/snippets" / file).read_text(encoding="utf-8")
        link = f'<a href="{GH}{repo_path}" target="_blank" rel="noopener">{repo_path.split("/")[-1]} ↗</a>' if repo_path else ""
        return (f'<div class="viewer"><div class="bar"><span>{lang.upper() if lang=="sql" else "Python"} {link}</span>'
                f'<button type="button" class="copy">{T(t("Copy","Copiar"))}</button></div>'
                f'<pre tabindex="0"><code>{highlight(src, lang)}</code></pre></div>{extra}')

    def table(head, rows):
        return ('<div class="scroll"><table><thead><tr>' + "".join(T(x, "th") for x in head) + "</tr></thead><tbody>"
                + "".join("<tr>" + "".join(T(c, "td") for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")

    def projects(*slugs):
        label = t("Related projects", "Proyectos relacionados")
        links = "".join(f'<a href="/projects/{s}">{T(by[s]["name"])} →</a>' for s in slugs)
        return f'<div class="related">{T(label)}{links}</div>'

    chips = lambda xs: '<ul class="chips">' + "".join(f"<li>{html.escape(x)}</li>" for x in xs) + "</ul>"
    fine = lambda pair: T(pair, "p", "fine")

    # ---------- Diagrama central ----------
    stages = [
        ("source", t("Source", "Fuente"), t("Official publications, public APIs, CSV files and SQL databases. Each project states whether its data is real, estimated or synthetic.", "Publicaciones oficiales, APIs públicas, archivos CSV y bases SQL. Cada proyecto declara si sus datos son reales, estimados o sintéticos."), ["CSV", "EIA API v2", "PostgreSQL"], ["vaca-muerta", "permian", "sosten"]),
        ("extraction", t("Extraction", "Extracción"), t("Scripts download the source files or call the API, with retries when the official source does not respond.", "Los scripts descargan los archivos o consultan la API, con reintentos cuando la fuente oficial no responde."), ["Python", "requests", "EIA API v2"], ["vaca-muerta", "permian"]),
        ("transformation", t("Transformation", "Transformación"), t("Column names are mapped to one canonical set, dates and numbers are typed, text is normalized and duplicates are removed.", "Los nombres de columnas se llevan a un único esquema, se tipan fechas y números, se normaliza el texto y se eliminan duplicados."), ["Python", "pandas"], ["vaca-muerta", "gestion-hidrica"]),
        ("quality", t("Data quality", "Calidad de datos"), t("Business rules count the records that break them, and the report is published next to the data.", "Reglas de negocio cuentan los registros que las incumplen, y el reporte se publica junto a los datos."), ["Python", "Data Quality"], ["vaca-muerta", "permian"]),
        ("database", t("Database", "Base de datos"), t("A relational model with primary and foreign keys, triggers and KPI views keeps the business logic in one place.", "Un modelo relacional con claves primarias y foráneas, triggers y vistas de indicadores concentra la lógica de negocio."), ["PostgreSQL", "Supabase", "SQLite"], ["sosten", "greenedge"]),
        ("analytics", t("Analytics", "Análisis"), t("SQL and Python turn the model into indicators: share by operator, days of supply, fleet availability.", "SQL y Python convierten el modelo en indicadores: participación por operadora, días de autonomía, disponibilidad de flota."), ["SQL", "pandas", "Monte Carlo"], ["sosten", "argo", "vaca-muerta"]),
        ("dashboard", t("Dashboard", "Tablero"), t("Indicators are published as web dashboards and a Power BI report.", "Los indicadores se publican en tableros web y en un reporte de Power BI."), ["Power BI", "Chart.js", "Plotly"], ["vaca-muerta", "gestion-hidrica", "argo"]),
        ("decision", t("Decision", "Decisión"), t("Each view should end in an action. In SOSTÉN’s synthetic scenario: send diesel to frac set 1 first.", "Cada vista tiene que terminar en una acción. En el escenario sintético de SOSTÉN: despachar primero gasoil al Set de fractura 1."), ["SQL", "Alerts"], ["sosten"]),
    ]
    rows = len(stages)
    pipe = f'<div class="pipeline" style="--rows:{rows}">'
    for i, (k, name, text, tech, rel) in enumerate(stages):
        pipe += (f'<button type="button" class="stage" data-stage="{k}" aria-controls="s-{k}" aria-expanded="{"true" if i==0 else "false"}" style="--row:{i+1}"><em>{i+1:02d}</em>{T(name)}</button>'
                 f'<div class="detail{" on" if i==0 else ""}" id="s-{k}">{T(name,"h3")}{T(text,"p")}{chips(tech)}{projects(*rel)}</div>')
    pipe += "</div>"

    # ---------- 1. Adquisición ----------
    srcs = [
        (t("Secretariat of Energy, Argentina", "Secretaría de Energía, Argentina"), t("Official well-level CSV files", "Archivos CSV oficiales por pozo"), t("Real public data", "Datos públicos reales"), "real", ["vaca-muerta"]),
        (t("EIA API, United States", "API de la EIA, Estados Unidos"), t("17 monthly Permian series (STEO)", "17 series mensuales del Permian (STEO)"), t("Public data · estimates and forecasts", "Datos públicos · estimaciones y pronósticos"), "public", ["permian"]),
        (t("Public APIs", "APIs públicas"), t("Open-Meteo, Yahoo Finance / CBOT, BCRA, FAOSTAT, USDA PSD", "Open-Meteo, Yahoo Finance / CBOT, BCRA, FAOSTAT, USDA PSD"), t("Public data + demo scenarios", "Datos públicos + escenarios demo"), "mixed", ["argo"]),
        (t("SQL databases", "Bases de datos SQL"), t("PostgreSQL / Supabase tables and views", "Tablas y vistas en PostgreSQL / Supabase"), t("Synthetic scenario", "Escenario sintético"), "synthetic", ["sosten"]),
        (t("CSV and spreadsheets", "CSV y planillas"), t("Ad exports and five-table field records", "Exports de anuncios y registros de campo en cinco tablas"), t("Synthetic / simulated", "Sintéticos / simulados"), "synthetic", ["greenedge", "field-ops-readiness"]),
    ]
    acq = '<div class="integration"><ul class="sources">'
    for name, what, kind, cls, rel in srcs:
        links = " ".join(f'<a href="/projects/{s}">{T(by[s]["name"])}</a>' for s in rel)
        acq += f'<li>{T(name,"b")}{T(what,"p")}{T(kind,"span","data "+cls)}<p class="used">{links}</p></li>'
    acq += '</ul><div class="arrow" aria-hidden="true">→</div><ol class="layers">'
    for a, b in [(t("Ingestion", "Ingesta"), t("Python scripts and SQL loads", "Scripts de Python y cargas SQL")),
                 (t("Validated layer", "Capa validada"), t("Typed, checked tables (CSV or PostgreSQL)", "Tablas tipadas y controladas (CSV o PostgreSQL)")),
                 (t("Consumption", "Consumo"), t("Dashboards, Power BI, API", "Tableros, Power BI, API"))]:
        acq += f"<li>{T(a,'b')}{T(b)}</li>"
    acq += "</ol></div>" + fine(t("Each project keeps its own pipeline; the diagram shows the pattern they share.", "Cada proyecto tiene su propio pipeline; el diagrama muestra el patrón que comparten."))

    # ---------- 2. ETL y calidad ----------
    figs = [(t("238,469", "238.469"), t("records", "registros")), (t("3,793", "3.793"), t("wells", "pozos")), (t("43"), t("companies", "empresas")), (t("146"), t("fields", "yacimientos"))]
    etl = (f'<div class="dates"><p>{T(t("Last update","Última actualización"))}{T(t("28 Dec 2026, 19:15 UTC","28/12/2026, 19:15 UTC"),"b")}</p>'
           f'<p>{T(t("Historical period covered","Período histórico cubierto"))}{T(t("Jan 2006 – Nov 2026","Ene 2006 – nov 2026"),"b")}</p></div>'
           '<div class="figs">' + "".join(f"<div>{T(v,'b')}{T(l)}</div>" for v, l in figs) + "</div>")
    steps = [
        (t("Extraction of official files", "Extracción de archivos oficiales"), t("Downloads the official CSV resources, with retries.", "Descarga los recursos CSV oficiales, con reintentos.")),
        (t("Cleaning", "Limpieza"), t("Parses the period and converts production columns to numbers.", "Interpreta el período y convierte las columnas de producción a números.")),
        (t("Normalization", "Normalización"), t("One canonical column name per field; trimmed, upper-case text.", "Un nombre de columna por campo; texto sin espacios y en mayúsculas.")),
        (t("Record validation", "Validación de registros"), t("Seven business rules run on the consolidated dataset.", "Siete reglas de negocio sobre el dataset consolidado.")),
        (t("Inconsistency detection", "Detección de inconsistencias"), t("Drops trailing months that the source has only partly loaded.", "Descarta los últimos meses que la fuente cargó solo en parte.")),
        (t("Duplicate control", "Control de duplicados"), t("One row per well and month.", "Una fila por pozo y mes.")),
        (t("Run log", "Registro de ejecuciones"), t("_metadata.json stores run time, period and row counts.", "_metadata.json guarda fecha de corrida, período y filas.")),
        (t("Publication", "Publicación"), t("CSV files committed to the repository and read by the dashboards.", "Los CSV se suben al repositorio y los leen los tableros.")),
    ]
    etl += '<ol class="steps">' + "".join(f"<li>{T(a,'b')}{T(b)}</li>" for a, b in steps) + "</ol>"
    checks = [(t("Negative production", "Producción negativa"), t("high", "alta"), t("0")), (t("Future date", "Fecha futura"), t("high", "alta"), t("0")),
              (t("Invalid date", "Fecha inválida"), t("medium", "media"), t("0")), (t("No operator", "Sin empresa"), t("medium", "media"), t("0")),
              (t("No well ID", "Sin identificador de pozo"), t("high", "alta"), t("0")), (t("Water cut out of range", "Corte de agua fuera de rango"), t("low", "baja"), t("0")),
              (t("Monthly swing above ±50%", "Salto mensual mayor a ±50%"), t("medium", "media"), t("10"))]
    pipeline_py = "vaca-muerta-analytics/blob/main/vaca_muerta_pipeline.py"
    etl += (f'<details><summary>{T(t("Quality report of the 28 Dec run","Reporte de calidad de la corrida del 28/12"))}</summary>'
            + table([t("Check", "Chequeo"), t("Severity", "Severidad"), t("Records flagged", "Registros marcados")], checks) + "</details>"
            + f'<details><summary>{T(t("Code: parsing and normalization","Código: tipado y normalización"))}</summary>{code("normalize.py", pipeline_py)}</details>'
            + f'<details><summary>{T(t("Code: duplicate control","Código: control de duplicados"))}</summary>{code("dedupe.py", pipeline_py)}</details>'
            + f'<details><summary>{T(t("Code: partly loaded months","Código: meses con carga parcial"))}</summary>{code("incomplete.py", pipeline_py)}</details>'
            + f'<figure>{img("vaca-muerta-quality","Vaca Muerta pipeline quality screen",sizes="(max-width:900px) 100vw, 900px")}'
            + T(t("Quality screen of the dashboard, captured on the 3 Dec 2026 run.", "Pantalla de calidad del tablero, capturada en la corrida del 03/12/2026."), "figcaption") + "</figure>"
            + projects("vaca-muerta"))

    # ---------- 3. SQL y modelado ----------
    sosten_sql = "sosten/blob/main/db/02_logica.sql"
    shares = [("YPF", "15.75", "54.1"), ("Vista Energy", "3.99", "13.7"), ("Pluspetrol", "2.18", "7.5"), ("Pan American Energy", "1.77", "6.1"), ("Shell", "1.75", "6.0")]
    share_rows = [(t(n), t(v, v.replace(".", ",")), t(p + "%", p.replace(".", ",") + " %")) for n, v, p in shares]
    red, amb = t("Critical", "Crítico"), t("Low", "Bajo")
    alert_rows = [(t("Frac set 1", "Set de fractura 1"), t("Diesel", "Gasoil"), t("0.9", "0,9"), red),
                  (t("Frac set 1", "Set de fractura 1"), t("Frac sand", "Arena de fractura"), t("1.6", "1,6"), amb),
                  (t("Loma Alta camp", "Campamento Loma Alta"), t("Drinking water", "Agua potable"), t("1.7", "1,7"), amb)]
    queries = [
        ("share", t("Share by operator", "Participación por operadora"), ["SELECT", "GROUP BY", "Window function"], "vm_share.sql", "vaca-muerta-analytics/blob/main/sql/vaca_muerta_consulta.sql",
         t("Sums 2025 oil by operator. SUM(SUM(...)) OVER () is a window over the grouped rows: it gives the total, so each share needs no subquery.", "Suma el petróleo 2025 por operadora. SUM(SUM(...)) OVER () es una ventana sobre las filas agrupadas: da el total y evita una subconsulta para cada participación."),
         table([t("Company", "Empresa"), t("Million m³", "Millones m³"), t("Share", "Participación")], share_rows) + fine(t("Vaca Muerta, real public data. Query run on 28 Dec 2026.", "Vaca Muerta, datos públicos reales. Consulta ejecutada el 28/12/2026."))),
        ("view", t("Daily consumption view", "Vista de consumo diario"), ["SQL view", "GROUP BY", "COALESCE"], "v_consumo_diario.sql", sosten_sql,
         t("A view that collapses field reports into one row per site, input and day. The other indicators build on it.", "Una vista que reduce los partes de campo a una fila por frente, insumo y día. Sobre ella se apoyan los demás indicadores."), ""),
        ("cte", t("Autonomy: CTEs", "Autonomía: CTE"), ["CTE", "WITH", "COUNT DISTINCT"], "v_autonomia_cte.sql", sosten_sql,
         t("Two common table expressions: consumption over the last seven closed days, and the number of days actually operated. Excerpt of the view.", "Dos expresiones de tabla común: consumo de los últimos siete días cerrados y cantidad de días realmente operados. Fragmento de la vista."), ""),
        ("join", t("Autonomy: JOINs", "Autonomía: JOIN"), ["JOIN", "LEFT JOIN"], "v_autonomia_join.sql", sosten_sql,
         t("Inner joins require the site and input to exist; left joins keep a stock line even with no recent consumption or plan. Excerpt of the view.", "Los JOIN exigen que existan el frente y el insumo; los LEFT JOIN conservan la línea de stock aunque no haya consumo reciente ni plan. Fragmento de la vista."), ""),
        ("fleet", t("Fleet availability", "Disponibilidad de flota"), ["SQL view", "JOIN", "FILTER"], "v_flota.sql", sosten_sql,
         t("Counts equipment by state with FILTER and returns the operating percentage by site and type.", "Cuenta equipos por estado con FILTER y devuelve el porcentaje operativo por frente y tipo."), ""),
        ("alerts", t("What runs out first?", "¿Qué se acaba primero?"), ["SELECT", "WHERE", "ORDER BY"], "alerts.sql", "",
         t("Reads the autonomy view and lists what has less than two days of supply.", "Lee la vista de autonomía y lista lo que tiene menos de dos días de cobertura."),
         table([t("Site", "Frente"), t("Input", "Insumo"), t("Days", "Días"), t("Status", "Semáforo")], alert_rows) + fine(t("SOSTÉN, synthetic scenario. Query run on 28 Dec 2026.", "SOSTÉN, escenario sintético. Consulta ejecutada el 28/12/2026."))),
    ]
    sql = '<div class="pills" role="group" aria-label="SQL examples">' + "".join(
        f'<button type="button" data-q="{k}" aria-pressed="{"true" if i==0 else "false"}">{T(n)}</button>' for i, (k, n, *_) in enumerate(queries)) + "</div>"
    for i, (k, name, tags, f, path, why, result) in enumerate(queries):
        sql += f'<div class="query{" on" if i==0 else ""}" data-q="{k}">{T(name,"h3")}{chips(tags)}<div class="two"><div>{code(f, path)}</div><div>{T(why,"p","why")}{result}</div></div></div>'
    svg = (ROOT / "tools/sosten_model.svg").read_text(encoding="utf-8")
    rel = [("frentes", "PK id_frente"), ("insumos", "PK id_insumo"), ("stock", "PK (id_frente, id_insumo) · FK → frentes, insumos"), ("consumos", "PK id_consumo · FK → frentes, insumos"),
           ("rutas", "FK → frentes"), ("flota", "PK id_equipo · FK → frentes, insumos"), ("viajes", "FK → rutas, flota, insumos")]
    sql += (f'{T(t("SOSTÉN’s relational model","El modelo relacional de SOSTÉN"),"h3","sub")}<div class="diagram">{svg}</div><ul class="tables">'
            + "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in rel) + "</ul>"
            + fine(t("7 of 11 tables shown. The database adds 10 KPI views and 5 triggers that enforce the rules.", "Se muestran 7 de las 11 tablas. La base suma 10 vistas de indicadores y 5 triggers que hacen cumplir las reglas."))
            + projects("vaca-muerta", "sosten"))

    # ---------- 4. Análisis y visualización ----------
    tools = [("Power BI", t("Vaca Muerta report built on the published CSV files.", "Reporte de Vaca Muerta sobre los CSV publicados.")),
             ("Chart.js", t("Vaca Muerta and Mine Water Management dashboards.", "Tableros de Vaca Muerta y Gestión Hídrica.")),
             ("Plotly", t("ARGO Dashboard, with Dash.", "ARGO Dashboard, con Dash.")),
             ("DAX", t("Code samples to be added.", "Ejemplos de código pendientes.")),
             ("Power Query", t("Code samples to be added.", "Ejemplos de código pendientes."))]
    ana = '<ul class="tools">' + "".join(f"<li><b>{n}</b>{T(d)}</li>" for n, d in tools) + "</ul>"
    shots = [("vaca-muerta", t("Oil and gas production, new wells and share by operator", "Producción de petróleo y gas, pozos nuevos y participación por operadora"), t("Real public data", "Datos públicos reales")),
             ("permian", t("Production, efficiency and rigs: actuals apart from forecasts", "Producción, eficiencia y equipos: reales separados de pronósticos"), t("Public data · EIA estimates", "Datos públicos · estimaciones EIA")),
             ("sosten", t("Logistics indicators and inventory autonomy", "Indicadores logísticos y autonomía de inventarios"), t("Synthetic scenario", "Escenario sintético")),
             ("gestion-hidrica", t("Water balance and recirculation", "Balance hídrico y recirculación"), t("Synthetic data", "Datos sintéticos")),
             ("argo", t("Operational risk score from weather, market and logistics", "Puntaje de riesgo operacional con clima, mercado y logística"), t("Public APIs + demo scenarios", "APIs públicas + escenarios demo"))]
    ana += '<div class="shots">'
    for slug, what, kind in shots:
        ana += f'<a href="/projects/{slug}">{img(slug, by[slug]["name"][0]+" dashboard", sizes="(max-width:600px) 100vw, 440px")}<span>{T(by[slug]["name"],"b")}{T(what)}{T(kind,"small")}</span></a>'
    ana += "</div>"
    pbi = next(u for u, n in by["vaca-muerta"]["extra"] if "powerbi" in u)
    ana += f'<div class="actions"><a class="btn" href="{pbi}"{ext(pbi)}>{T(t("Open Power BI report","Abrir reporte Power BI"))} ↗</a></div>'

    # ---------- 5. Automatización ----------
    flow = [(t("Schedule", "Programación"), t("Four windows on Monday and Tuesday; later ones skip if data is already fresh", "Cuatro ventanas entre lunes y martes; las siguientes se saltean si ya hay datos nuevos")),
            (t("GitHub Actions", "GitHub Actions"), t("Runs on a self-hosted runner", "Corre en un runner propio")),
            (t("Python pipeline", "Pipeline de Python"), t("Up to 3 attempts", "Hasta 3 intentos")),
            (t("Validation", "Validación"), t("Quality report and cross-source control", "Reporte de calidad y control cruzado de fuentes")),
            (t("CSV files", "Archivos CSV"), t("Committed only if they changed", "Se suben solo si cambiaron")),
            (t("Dashboards", "Tableros"), t("Web dashboard and Power BI", "Tablero web y Power BI"))]
    auto = '<ol class="autoflow">' + "".join(f"<li>{T(a,'b')}{T(b)}</li>" for a, b in flow) + "</ol>"
    auto += (f'<div class="notes"><div>{T(t("When the control fails","Cuando el control falla"),"h3")}{T(t("If the latest month matches none of the available control sources, nothing is published and the previous data stays.","Si el último mes no coincide con ninguna de las fuentes de control disponibles, no se publica nada y quedan los datos anteriores."),"p")}'
             f'{fine(t("For November 2026 no control source was available yet at the 28 Dec run.","Para noviembre de 2026 todavía no había fuente de control disponible en la corrida del 28/12."))}</div>'
             f'<div>{T(t("Staleness watchdog","Vigilancia de antigüedad"),"h3")}{T(t("A separate daily workflow opens an issue if the published data is more than 10 days old.","Un flujo diario independiente abre un aviso si los datos publicados tienen más de 10 días."),"p")}</div></div>'
             f'<p><a href="{GH}vaca-muerta-analytics/blob/main/.github/workflows/update_data.yml" target="_blank" rel="noopener">{T(t("See the workflow","Ver el workflow"))} ↗</a></p>'
             + projects("vaca-muerta", "permian", "field-ops-readiness"))

    modules = [
        ("pipeline", t("Pipeline", "Recorrido"), t("From source to decision", "De la fuente a la decisión"), t("Select a stage.", "Elegí una etapa."), pipe),
        ("acquisition", t("Acquisition", "Adquisición"), t("Data acquisition", "Adquisición de datos"), t("Where the data comes from and how it comes together.", "De dónde vienen los datos y cómo se integran."), acq),
        ("quality", t("ETL & Quality", "ETL y calidad"), t("ETL and data quality", "ETL y calidad de datos"), t("Reference pipeline: Vaca Muerta Analytics.", "Pipeline de referencia: Vaca Muerta Analytics."), etl),
        ("sql", t("SQL & Modeling", "SQL y modelado"), t("SQL and data modeling", "SQL y modelado de datos"), t("Code taken from the project repositories.", "Código tomado de los repositorios de los proyectos."), sql),
        ("analytics", t("Analytics", "Análisis"), t("Analytics and visualization", "Análisis y visualización"), t("From tables to indicators, with real captures of the dashboards.", "De las tablas a los indicadores, con capturas reales de los tableros."), ana),
        ("automation", t("Automation", "Automatización"), t("Automation and deployment", "Automatización y publicación"), t("How Vaca Muerta updates itself.", "Cómo se actualiza Vaca Muerta."), auto),
    ]
    tabs = "".join(f'<a href="#{k}" data-tab="{k}">{T(n)}</a>' for k, n, *_ in modules)
    body = (f'<div class="wrap"><div class="intro head"><div>{T(t("How I Work with Data","Cómo trabajo con datos"),"h1")}'
            f'{T(t("How I turn raw data into information that can be trusted to make decisions.","Cómo transformo datos sin procesar en información confiable para decidir."),"p","lead")}</div>'
            f'<a class="btn alt" href="/projects">← {T(t("Back to Projects","Volver a Proyectos"))}</a></div>'
            f'<nav class="modnav" aria-label="Method modules">{tabs}</nav>')
    for i, (k, short, title, intro, inner) in enumerate(modules):
        pager = ""
        if i: pager += f'<a href="#{modules[i-1][0]}">← {T(modules[i-1][1])}</a>'
        pager += (f'<a class="next" href="#{modules[i+1][0]}">{T(modules[i+1][1])} →</a>' if i + 1 < len(modules)
                  else f'<a class="next" href="/projects">{T(t("Projects","Proyectos"))} →</a>')
        body += f'<section class="module" id="m-{k}" data-module="{k}" aria-labelledby="h-{k}"><h2 id="h-{k}">{T(title)}</h2>{T(intro,"p","lead")}{inner}<div class="modpager">{pager}</div></section>'
    body += '</div><script src="/js/method.js" defer></script>'
    return page("/method", t("How I Work with Data · Claudio Butassi", "Cómo trabajo con datos · Claudio Butassi"),
                "Claudio Butassi’s method as a Data and BI Analyst: acquisition, ETL, data quality, SQL, modeling, analytics and automation.",
                "/assets/projects/vaca-muerta-og.jpg", body, ld='<link rel="stylesheet" href="/css/method.css">\n', current="/method")
