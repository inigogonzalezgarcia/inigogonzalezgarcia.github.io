"""Build every page (index, journey, blog, about, store, resources, links, legal) and assets/data.js from src/. Run: python3 src/build.py"""
import unicodedata
import json, html, math, pathlib, re

ROOT = pathlib.Path(__file__).parent
SITE_ROOT = ROOT.parent
SITE = SITE_ROOT
CONF = json.loads((ROOT / "config.json").read_text())

def bi(es, en):
    return f'<span class="es">{es}</span><span class="en">{en}</span>'

# ---------------------------------------------------------------- stages
STAGES = [
    dict(n="01", key="s1", company=("Consultora tecnológica", "Technology consultancy"), years="2015 — 2016",
         where="Madrid", sector=("Consultoría", "Consulting"),
         role=("IT Support Engineer", "IT Support Engineer"),
         p=("Mi primera etapa: soporte a empresas y comercios de clientes, administración de sistemas Windows y redes LAN. También TPV, PMS hotelero e IPTV para clientes de hostelería, y algo de diseño web y desarrollo a medida.",
            "My first stage: support for client businesses and shops, Windows administration and LAN networking. Also POS, hotel PMS and IPTV for hospitality clients, plus some web design and custom development."),
         p2=("Aquí aprendí lo básico que no se olvida: documentar, escalar a tiempo y no dejar a un usuario sin respuesta.",
             "This is where I learned the basics you never forget: document, escalate in time and never leave a user without an answer."),
         chips=["Windows", "LAN / WiFi", "SQL Server", "Office 365", "POS · ICG · HIOPOS", "CashDro"]),
    dict(n="02", key="s2", company=("Grupo de lujo internacional", "International luxury group"), years="2016 — 2018",
         where="París · Madrid · Lisboa", where_en="Paris · Madrid · Lisbon",
         sector=("Lujo · retail", "Luxury retail"),
         role=("IT Support / Systems Engineer", "IT Support / Systems Engineer"),
         p=("Soporte IT para oficinas y tiendas de marcas del grupo en España y Portugal, con base en Madrid y trabajo en las oficinas de París y Lisboa. Altas de usuarios (red, correo, AS400), licencias de Office 365 con el service desk central de París, Mac y Adobe, impresoras de tienda y una app Android de notas de gastos.",
            "IT support for offices and stores of group brands in Spain and Portugal, based in Madrid with work at the Paris and Lisbon offices. User provisioning (network, email, AS400), Office 365 licensing with the central service desk in Paris, Mac and Adobe, store printers and an Android expenses app."),
         p2=("Aquí empecé con Microsoft Graph, Azure AD Connect, Veeam y SharePoint, y a trabajar con procesos ITIL.",
             "This is where I started with Microsoft Graph, Azure AD Connect, Veeam and SharePoint, and with ITIL processes."),
         chips=["Active Directory", "Office 365", "Azure AD Connect", "Microsoft Graph", "Veeam", "SharePoint", "Cisco AnyConnect", "Poly"]),
    dict(n="03", key="s3", company=("Multinacional de software sanitario", "Healthcare software multinational"), years="2018 — 2019",
         where="Kansas City · Madrid · Bruselas · Gante", where_en="Kansas City · Madrid · Brussels · Ghent",
         sector=("Salud", "Healthcare"),
         role=("IT Systems Engineer", "IT Systems Engineer"),
         p=("Servidores Windows y Red Hat para historia clínica electrónica en proyectos de EMEA y Norteamérica: performance tuning, actualizaciones de hardware y sistema operativo, despliegue de monitorización con respuesta a alarmas y entornos de prueba.",
            "Windows and Red Hat servers for electronic health records on EMEA and North America projects: performance tuning, hardware and OS upgrades, monitoring rollout with alarm response, and test environments."),
         p2=("Entornos regulados donde una caída afecta a un hospital. Ahí entendí de verdad qué significa disponibilidad.",
             "Regulated environments where an outage hits a hospital. That is where I really understood what availability means."),
         chips=["Windows Server", "Red Hat", "Citrix", "EHR", "PHP", "Monitoring"]),
    dict(n="04", key="s4", company=("Grupo industrial alimentario", "Food manufacturing group"), years="2019 — 2021",
         where="Madrid · Milán · Estambul", where_en="Madrid · Milan · Istanbul",
         sector=("Industria", "Manufacturing"),
         role=("IT Manager", "IT Manager"),
         p=("Responsable de IT con un equipo repartido entre Madrid, Milán y Estambul. Reportaba al COO y al CTO y gestionaba el presupuesto de IT de Madrid y Milán. Infraestructura, proveedores y proyectos en tres países.",
            "Head of IT with a team spread across Madrid, Milan and Istanbul. I reported to the COO and CTO and managed the IT budget for Madrid and Milan. Infrastructure, vendors and projects in three countries."),
         p2=("Mi primera vez decidiendo en qué se gasta y por qué, no solo cómo se arregla.",
             "My first time deciding what to spend on and why, not just how to fix things."),
         chips=["VMware", "Citrix", "Veeam", "SQL", "VPN · LAN/WAN/WiFi", "JAMF Pro", "SAP support", "IT budget"]),
    dict(n="05", key="s5", company=("Servicios financieros", "Financial services"), years=("2021 — hoy", "2021 — now"), live=True,
         where="Madrid · Londres · París · Ámsterdam · Copenhague · Fráncfort · Bergen · Ginebra · Dubái · Nueva York · Singapur · Tokio · Manila", where_en="Madrid · London · Paris · Amsterdam · Copenhagen · Frankfurt · Bergen · Geneva · Dubai · New York · Singapore · Tokyo · Manila",
         sector=("Finanzas", "Finance"),
         role=("IT Site Leader, Senior Engineer · Infra & EUC", "IT Site Leader, Senior Engineer · Infra & EUC"),
         p=("Llevo la sede de Madrid: operaciones IT para trading floor y usuarios corporativos en un entorno regulado. Intune, Autopilot, Defender y Entra ID con Conditional Access; SCCM con OSD y empaquetado; redes Cisco, salas de comunicaciones y racks; pruebas de DR/BCP y proveedores. Lideré la migración a Windows 11 de las oficinas de Madrid.",
            "I run the Madrid site: IT operations for trading floor and corporate users in a regulated environment. Intune, Autopilot, Defender and Entra ID with Conditional Access; SCCM with OSD and packaging; Cisco networks, comms rooms and racks; DR/BCP testing and vendors. I led the Windows 11 migration of the Madrid offices."),
         p2=("También construí mi propia consola de operaciones IT para automatizar el día a día, y desde 2023 formo a los becarios de IT y llevo el onboarding de nuevos empleados.",
             "I also built my own IT operations console to automate day-to-day work, and since 2023 I have trained IT interns and run new-joiner onboarding."),
         chips=["Intune", "Autopilot", "Entra ID", "SCCM / OSD", "BitLocker", "Cisco", "Teams Rooms", "PowerShell", "SolarWinds", "Grafana"]),
]

def stage_html(s):
    yrs = bi(*s["years"]) if isinstance(s["years"], tuple) else s["years"]
    where = bi(s["where"], s.get("where_en", s["where"]))
    live = f'<span class="live label"><span class="dot"></span>{bi("En curso", "Current")}</span>' if s.get("live") else ""
    img = CONF["stage_photos"].get(s["key"])
    visual_img = (f'<img src="{img["src"]}" alt="{html.escape(img.get("alt",""))}" loading="lazy" width="600" height="450">'
                  f'<span class="photo-place label">{bi(html.escape(img["place_es"]), html.escape(img["place_en"]))}</span>') if img else ""
    chips = "".join(f"<li>{html.escape(c)}</li>" for c in s["chips"])
    return f'''      <article class="stage reveal" id="etapa-{s["key"]}">
        <div class="stage-visual{' photo' if img else ''}">
          {visual_img}
          <div class="years"><span>{yrs}</span><span class="tag">{bi(*s["sector"])}</span></div>
          {'' if img else f'<div class="stage-n" aria-hidden="true">{s["n"]}</div>'}
          {'' if img else f'<div class="years"><span>{where}</span></div>'}
        </div>
        <div class="stage-body">
          <p class="label">{bi("Etapa", "Stage")} {s["n"]} · {yrs}{live}</p>
          <h3>{bi(*s["company"])}</h3>
          <p class="role">{bi(*s["role"])}</p>
          <p>{bi(*s["p"])}</p>
          <p class="muted">{bi(*s["p2"])}</p>
          <ul class="chips">{chips}</ul>
          <a class="arrow-link" href="about.html?f={s["key"]}#mapa">{bi("Ver en el mapa", "See on the map")} →</a>
        </div>
      </article>'''


# ---------------------------------------------------------------- map
M = json.loads((ROOT / "map.json").read_text())
# countries per stage: WORKED = where I worked (dark), PRESENCE = where the company had clients or offices (light).
# Stage 3 presence: Cerner subsidiaries in its 2019 10-K (Exhibit 21) plus its Middle East clients (Saudi Arabia, Qatar).
WORKED = {
    "s1": {"ESP"},
    "s2": {"FRA", "ESP", "PRT"},
    "s3": {"USA", "ESP", "BEL"},
    "s4": {"ITA", "ESP", "TUR"},
    "s5": {"GBR", "ESP", "FRA", "NLD", "DNK", "DEU", "NOR", "CHE", "ARE", "USA", "SGP", "JPN", "PHL"},
}
PRESENCE = {
    "s3": {"AUS", "AUT", "BEL", "BRA", "CAN", "CHL", "EGY", "FIN", "FRA", "DEU", "IND", "IRL", "MYS", "MEX", "NLD",
           "NOR", "PRT", "ROU", "ESP", "SWE", "ARE", "GBR", "USA", "SAU", "QAT"},
}
def _stages(iso, table):
    return " ".join(k for k in sorted(table) if iso in table[k])
CITIES = json.loads((ROOT / "cities.json").read_text())
def rel(d):
    """Absolute M/L path -> relative path in tenths of a pixel (about half the size)."""
    out = []
    for ring in d.split("Z"):
        if not ring:
            continue
        pts = [tuple(round(float(v) * 10) for v in p.split(",")) for p in ring[1:].split("L")]
        x0, y0 = pts[0]
        s, px, py = [], x0, y0
        for x, y in pts[1:]:
            dx, dy = x - px, y - py
            if dx or dy:
                s.append(f"{dx/10:g}{'' if dy < 0 else ','}{dy/10:g}")
            px, py = x, y
        if s:
            out.append(f"M{x0/10:g},{y0/10:g}l" + " ".join(s) + "z")
    return "".join(out)


def _land(iso, d):
    w, pr = _stages(iso, WORKED), _stages(iso, PRESENCE)
    cls = "land" + (" hit" if w else " pres" if pr else "")
    attrs = (f' data-w="{w}"' if w else "") + (f' data-p="{pr}"' if pr else "")
    return f'<path class="{cls}"{attrs} d="{rel(d)}"/>'
paths = "".join(_land(iso, d) for iso, d in M["paths"])
mx, my = M["cities"]["madrid"]
routes, pins = [], []
for c in CITIES:
    x, y = M["cities"][c["id"]]
    if c["id"] != "madrid":
        # gentle arc from Madrid
        dx, dy = x - mx, y - my
        dist = math.hypot(dx, dy)
        cx, cy = (mx + x) / 2 - dy * 0.18, (my + y) / 2 - abs(dx) * 0.18 - dist * 0.05
        routes.append(f'<path class="route{" team" if c["kind"]=="team" else ""}" data-s="{" ".join(c["stages"])}" d="M{mx:.1f},{my:.1f}Q{cx:.1f},{cy:.1f} {x:.1f},{y:.1f}"/>')
    lx = 6 if c.get("label", "r") == "r" else -6
    anchor = "start" if lx > 0 else "end"
    ly = c.get("ly", 3)
    hq = f' data-hq="{" ".join(c["hq"])}"' if c.get("hq") else ""
    major = " major" if c["id"] in ("madrid", "kansas", "istanbul") else ""
    pins.append(f'<g class="pin {c["kind"]}{major}" data-id="{c["id"]}" data-s="{" ".join(c["stages"])}"{hq} data-x="{x:.1f}" data-y="{y:.1f}" transform="translate({x:.1f} {y:.1f})" tabindex="0" role="button" aria-label="[es]{html.escape(c["name_es"])}[en]{html.escape(c["name_en"])}"><circle class="halo" r="7"/><circle class="core" r="3"/><text class="es" x="{lx}" y="{ly}" text-anchor="{anchor}">{html.escape(c["name_es"])}</text><text class="en" x="{lx}" y="{ly}" text-anchor="{anchor}">{html.escape(c["name_en"])}</text></g>')
MAP = f'''      <svg id="map" viewBox="0 0 1000 487" role="img" aria-label="[es]Mapa[en]Map">
        <g id="mapLayer">{paths}<g id="routes">{"".join(routes)}</g><g id="pins">{"".join(pins)}</g></g>
      </svg>'''


# ---------------------------------------------------------------- pages
import sys
sys.path.insert(0, str(ROOT))
from pages import PERSON, PERSON_ID, PERSON_REF, WEBSITE, SITE_URL, crumbs, layout, Page, localize, lpath, lurl, pick, desc_cut, bilingual_static, LANGS, page_hero, card, blog_filters, blog_img, md, minutes, fdate, soon, bi as bi2, MAIL, LINKEDIN, GITHUB, LINKTREE, SEC_HEAD
from pages import SHOW_SIDE_PROJECTS, LINKS_EMSS
_LAB_ROW = (f'''      <div class="spec-row"><dt class="label">{bi("Laboratorio", "Lab")}</dt><dd><a href="https://fx-trading-lab.pages.dev/" target="_blank" rel="noopener noreferrer">Lab de Inversión ↗</a>{bi(": laboratorio educativo para comprobar una idea de inversión con datos reales; lecciones gratis y simulador guiado.", ": educational lab to check an investment idea with real data; free lessons and a guided simulator.")}</dd></div>
''' if SHOW_SIDE_PROJECTS else "")
from posts import POSTS, CATS
import make_og
OG = make_og.build(SITE, POSTS, CATS, only_missing=True)  # social preview cards, one per post (CI makes the real ones)
from guides import LEVELS as _LOG
OG_G = make_og.build_guides(SITE, _LOG, only_missing=True)  # one card per guide level and sector

SEC = {p.stem: p.read_text() for p in (ROOT / "sections").glob("*.html")}
FORM = f'https://formspree.io/f/{CONF["formspree_id"]}' if CONF.get("formspree_id") else f"mailto:{MAIL}"
TS = CONF.get("turnstile_sitekey", "")
CAPTCHA = (f'<div class="cf-turnstile" data-sitekey="{TS}" data-theme="light" data-size="flexible" data-language="auto" '
           f'data-callback="tsOk" data-expired-callback="tsExpired" data-error-callback="tsExpired"></div>') if TS else ""
CAPTCHA_JS = '<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>' if TS else ""
STAGES_HTML = "\n".join(stage_html(s) for s in STAGES)
POSTS_SORTED = sorted(POSTS, key=lambda p: (p["date"], p["n"]), reverse=True)
N_TOOLS = sum(1 for q in POSTS if str(q["n"]).isdigit())   # numbered projects, one public repo each
DESC = "Iñigo González García, IT Site Leader in Madrid: 11+ years in IT operations, Modern Workplace and infrastructure in finance, healthcare, industry and retail."
DESC_ES = "Iñigo González García, IT Site Leader en Madrid: más de 11 años en operaciones IT, Modern Workplace e infraestructura en finanzas, sanidad, industria y retail."

import re as _re
_BLANK = _re.compile(r'<a\b[^>]*\btarget="_blank"[^>]*>')

def safe_rel(s):
    """Every link that opens a new tab gets rel="noopener noreferrer" (other rel values such as "me" are kept)."""
    def fix(m):
        t = m.group(0)
        r = _re.search(r'\brel="([^"]*)"', t)
        vals = r.group(1).split() if r else []
        for v in ("noopener", "noreferrer"):
            if v not in vals: vals.append(v)
        rel = f'rel="{" ".join(vals)}"'
        return t.replace(r.group(0), rel) if r else t.replace("<a ", f"<a {rel} ", 1)
    return _BLANK.sub(fix, s)

def _put(path, s):
    assert not re.search(r"\{\{[A-Z_]+\}\}", s), path  # unreplaced template placeholder; guide content may contain {{ }} legitimately
    s = safe_rel(s)
    f = SITE / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(s)
    return len(s)

def write(path, s):
    """A bilingual Page becomes two files: English at `path` and Spanish at es/`path` (one language per URL, see pages.py).
    Returns the size of the English file; the Spanish one is recorded in `sizes` here."""
    if isinstance(s, Page):
        es = lpath(path, "es")
        sizes[es] = _put(es, localize(s.render("es"), "es"))
        return _put(path, localize(s.render("en"), "en"))
    return _put(path, s)

sizes = {}
HOME = ("Inicio", "Home")

from guides import GUIDES
import tech, checklists
CHECK_DATE = "2026-12-24"  # move it when src/checklists.py changes
guide_paths = "\n".join(f'      <div class="guide-level reveal open"><p class="label kicker">{bi(f"{len(t[9])} guías", f"{len(t[9])} guides")}</p><h3>{bi(html.escape(t[1]), html.escape(t[2]))}</h3>'
                        f'<p class="muted small">{bi(html.escape(t[7]), html.escape(t[8]))}</p><a class="btn" href="guias/{t[0]}.html">{bi("Ver la ruta", "See the route")} →</a></div>' for t in tech.PATHS)
guide_checks = "".join(f'<li><a href="guias/{k[0]}.html">{bi(html.escape(k[1]), html.escape(k[2]))}</a></li>' for k in checklists.CHECKLISTS)
guide_tech = "".join(f'<li><a href="guias/{t[0]}.html">{bi(html.escape(t[1]), html.escape(t[2]))}</a></li>' for t in tech.TECH)
guide_checks_home = "".join(f'<li><a href="guias/{k[0]}.html">{bi("Checklist: " + html.escape(k[1]), "Checklist: " + html.escape(k[2]))}</a></li>' for k in checklists.CHECKLISTS)

# home
latest = "\n".join(card(p, CATS, "") for p in POSTS_SORTED[:3])
home_body = "\n\n".join(x for x in [
    re.sub(r'(<span class="hero-count">)\d+(</span>)', lambda m: m.group(1) + str(sum(1 for q in POSTS if str(q["n"]).isdigit())) + m.group(2), SEC["hero"]), SEC["welcome"],
    f'''<section class="section u-paper2" id="historias">
  <div class="wrap">
    <div class="numbers-head reveal">
      <div>
        <p class="label kicker">Blog</p>
        <h2 class="h2">{bi("Últimas<br>historias.", "Latest<br>stories.")}</h2>
      </div>
      <a class="arrow-link" href="blog/">{bi("Todas las historias", "All stories")} →</a>
    </div>
    <div class="cards">
{latest}
    </div>
  </div>
</section>''',
    f'''<section class="section" id="guias">
  <div class="wrap">
    <div class="numbers-head reveal">
      <div>
        <p class="label kicker">{bi("Guías IT", "IT guides")}</p>
        <h2 class="h2">{bi("Encuentra<br>tu guía.", "Find<br>your guide.")}</h2>
      </div>
      <a class="arrow-link" href="guias.html">{bi(f"Las {len(GUIDES)} guías", f"All {len(GUIDES)} guides")} →</a>
    </div>
    <div class="guide-levels three">
{guide_paths}
    </div>
    <div class="t-index start-links"><h3>{bi("Por tecnología", "By technology")}</h3><ul class="c-nav">{guide_tech}</ul>
    <h3 class="u-mt22">{bi("Para tener a mano", "Keep at hand")}</h3><ul class="c-nav"><li><a href="error-codes.html">{bi("Códigos de error y eventos", "Error codes and event IDs")}</a></li>{guide_checks_home}</ul></div>
  </div>
</section>''',
    f'''<section class="section news-band">
  <div class="wrap welcome reveal">
    <div>
      <p class="label kicker">Tech Career Lab · newsletter</p>
      <h2 class="h2 sm">{bi("33 ideas gratis.", "33 free ideas.")}</h2>
    </div>
    <div>
      <p class="lede">{bi("33 ideas para que te encuentren si trabajas en IT y, después, una idea práctica cada dos semanas en tu email. Sin spam y te das de baja cuando quieras.", "33 ideas to get found if you work in IT, then one practical idea in your inbox every two weeks. No spam, unsubscribe any time.")}</p>
      <a class="btn" href="recursos.html">{bi("Quiero las 33 ideas", "Send me the 33 ideas")} →</a>
    </div>
  </div>
</section>''',
    f'''<section class="section dark">
  <div class="wrap welcome reveal">
    <div>
      <p class="label kicker">SysAdmin Desks · {bi("práctica gratis", "free practice")}</p>
      <h2 class="h2 sm">{bi("Practica con<br>tickets simulados.", "Practise with<br>simulated tickets.")}</h2>
    </div>
    <div>
      <p class="lede">{bi("Una consola de soporte simulada: cuentas bloqueadas en Active Directory, DNS, impresoras, Exchange Online, Intune y BitLocker. Cada ticket tiene su SLA, su veredicto y un enlace a la guía que lo explica. Gratis, con tu propia cuenta. Es práctica, no experiencia laboral: el sitio para entrenar antes de tu primer turno.", "A simulated support console: locked accounts in Active Directory, DNS, printers, Exchange Online, Intune and BitLocker. Every ticket has its SLA, a verdict and a link to the guide that explains it. Free, with your own account. It is practice, not work experience: the place to train before your first shift.")}</p>
      <a class="btn" href="https://sysadmindesksbyigg.pages.dev/" target="_blank" rel="noopener noreferrer">{bi("Abrir SysAdmin Desks", "Open SysAdmin Desks")} ↗</a>
      <p class="u-mt22"><a class="arrow-link" href="https://sysadmindesksbyigg.pages.dev/about" target="_blank" rel="noopener noreferrer">{bi("Qué es y qué no es", "What it is and what it isn't")} ↗</a></p>
    </div>
  </div>
</section>''',
    f'''<section class="section">
  <div class="wrap welcome reveal">
    <div>
      <p class="label kicker">Lab de Inversión · {bi("laboratorio educativo", "educational lab")}</p>
      <h2 class="h2 sm">{bi("Aprende a comprobar<br>una idea de inversión.", "Learn to check<br>an investment idea.")}</h2>
    </div>
    <div>
      <p class="lede">{bi("Un laboratorio para decidir con datos: backtests sobre ocho años reales de EUR/USD (2019–2026) con el protocolo completo de investigación (Monte Carlo, benchmark aleatorio, sensibilidad y walk-forward), cada operación explicada en su gráfico, lecciones gratis y un simulador guiado de nueve niveles. También: comparar brókers, seguir las OPV y un curso de fondos indexados; próximo módulo, la fiscalidad del inversor. Material educativo.", "A lab to decide with data: backtests over eight real years of EUR/USD (2019–2026) with the full research protocol (Monte Carlo, random benchmark, sensitivity and walk-forward), every trade explained on its chart, free lessons and a nine-level guided simulator. Also: comparing brokers, following IPOs and an index fund course; next module, investor taxes. Educational material.")}</p>
      <a class="btn" href="https://fx-trading-lab.pages.dev/" target="_blank" rel="noopener noreferrer">{bi("Abrir Lab de Inversión", "Open Lab de Inversión")} ↗</a>
      <p class="u-mt22">{bi('<a class="arrow-link" href="https://fx-trading-lab.pages.dev/lessons" target="_blank" rel="noopener noreferrer">Cómo leer un backtest, paso a paso (lecciones gratis) ↗</a>', '<a class="arrow-link" href="https://fx-trading-lab.pages.dev/en/lessons" target="_blank" rel="noopener noreferrer">How to read a backtest, step by step (free lessons) ↗</a>')}</p>
      <p class="u-mt22"><a class="arrow-link" href="https://fx-trading-lab.pages.dev/method" target="_blank" rel="noopener noreferrer">{bi("Método y aviso", "Method and notice")} ↗</a></p>
    </div>
  </div>
</section>''',
    f'''<section class="section">
  <div class="wrap welcome reveal">
    <div>
      <p class="label kicker">EMSS · {bi("estudio de sesiones", "session studio")}</p>
      <h2 class="h2 sm">{bi("Tu set de música electrónica,<br>mezclado solo.", "Your electronic music set,<br>mixed for you.")}</h2>
    </div>
    <div>
      <p class="lede">{bi("Elige unos temas de màkina, hardcore, hardstyle, hard techno o techno y EMSS completa el set, lo ordena por tempo y tonalidad y elige cada transición según el estilo.", "Pick a few makina, hardcore, hardstyle, hard techno or techno tracks and EMSS completes the set, orders it by tempo and key and picks each transition to suit the style.")}</p>
      <a class="btn" href="https://emss-studio.pages.dev/" target="_blank" rel="noopener noreferrer">{bi("Abrir EMSS", "Open EMSS")} ↗</a>
      <p class="u-mt22">{bi("Por estilo:", "By style:")} <a class="arrow-link" href="https://emss-studio.pages.dev/makina" target="_blank" rel="noopener noreferrer">{bi("Màkina", "Makina")}</a> · <a class="arrow-link" href="https://emss-studio.pages.dev/hardcore" target="_blank" rel="noopener noreferrer">Hardcore</a> · <a class="arrow-link" href="https://emss-studio.pages.dev/hardstyle" target="_blank" rel="noopener noreferrer">Hardstyle</a> · <a class="arrow-link" href="https://emss-studio.pages.dev/hard-techno" target="_blank" rel="noopener noreferrer">Hard techno</a> · <a class="arrow-link" href="https://emss-studio.pages.dev/techno" target="_blank" rel="noopener noreferrer">Techno</a></p>
    </div>
  </div>
</section>''',
    f'''<section class="section">
  <div class="wrap welcome reveal">
    <div>
      <p class="label kicker">IGG-ICS · IT · Tech Career, Lab &amp; Strategy</p>
      <h2 class="h2 sm">{bi("Estrategia profesional IT.", "IT career strategy.")}</h2>
    </div>
    <div>
      <p class="lede">{bi("Servicios para perfiles IT: genera oportunidades con visibilidad, posicionamiento y networking, y no solo enviando currículums.", "Services for IT professionals: create opportunities through visibility, positioning and networking, not just by sending CVs.")}</p>
      <a class="arrow-link" href="store.html">{bi("Ver los servicios", "See the services")} →</a>
    </div>
  </div>
</section>''',
    f'''<section class="section dark cta-band">
  <div class="wrap welcome reveal">
    <div>
      <p class="label kicker">{bi("Contacto", "Contact")}</p>
      <h2 class="h2 sm">{bi("Hablemos.", "Let's talk.")}</h2>
    </div>
    <div>
      <p class="lede">{bi("Proyectos, ideas o una de mis herramientas adaptada a tu entorno.", "Projects, ideas, or one of my tools adapted to your environment.")}</p>
      <a class="btn" href="about.html#contacto">{bi("Escríbeme", "Get in touch")} →</a>
    </div>
  </div>
</section>'''] if SHOW_SIDE_PROJECTS or not ("fx-trading-lab.pages.dev" in x or "emss-studio.pages.dev" in x))
sizes["index.html"] = write("index.html", layout(R="", path="", active="", home=True, gsap=("SplitText",),
    title_en="Iñigo González García · IT Site Leader in Madrid", title_es="Iñigo González García · IT Site Leader en Madrid",
    desc=DESC, desc_es=DESC_ES, body=home_body, ld=[PERSON, WEBSITE]))

# journey
JP = CONF.get("journey_photo")
def credit(ph):
    return (f'<li>{bi(html.escape(ph["place_es"]), html.escape(ph["place_en"]))}: <a href="{ph["source"]}" target="_blank" rel="noopener">'
            f'{html.escape(ph["author"])}</a>, <a href="{ph["license_url"]}" target="_blank" rel="noopener">{ph["license"]}</a></li>')
CREDITS = "".join(credit(p) for p in ([JP] if JP else []) + [CONF["stage_photos"][k] for k in sorted(CONF["stage_photos"])])
# toolkit on the journey page: each tool links to its guide, and "blog" to the repo story when there is one
TOOLKIT = [
    (("Endpoint", "Endpoint"), [("Intune", "intune", "02-intune-compliance-report"), ("Autopilot", None, None), ("Defender for Endpoint", None, None),
        ("MECM / SCCM", "mecm-sccm", "18-mecm-intune-comanagement-tracker"), ("BitLocker", "bitlocker", None), ("Jamf Pro", "jamf-pro", "21-apple-fleet-audit")]),
    (("Identidad", "Identity"), [("Entra ID", None, "03-entra-id-hygiene-audit"), ("Conditional Access", "conditional-access", "62-conditional-access-policy-review"), ("PIM", "m365-pim", "69-pim-role-activation-review"),
        ("SSO / SAML", "entra-sso", "20-entra-sso-app-audit"), ("Certificates / PKI", "ndes-pki", "71-certificate-expiry-tracker"), ("Active Directory", "active-directory", "19-ad-infra-health-check"),
        ("Azure AD Connect", "azure-ad-connect", None), ("Exchange Online", "outlook", "74-exchange-online-mail-flow-review")]),
    (("Infraestructura", "Infrastructure"), [("Cisco", "cisco", None), ("VMware vSphere", "vsphere", None), ("Citrix", "citrix-vdi", "73-citrix-vdi-session-health"),
        ("Veeam", "veeam", "32-backup-restore-test-tracker"), ("SQL Server", "databases", "70-sql-server-maintenance-review"), ("Windows Server", "windows-server", None), ("Red Hat", "rhel", "64-linux-ad-integration-health"), ("AWS + Azure", None, "01-finops-cloud-cost-dashboard")]),
    (("Colaboración", "Collaboration"), [("Microsoft 365", "m365", "27-m365-tenant-governance-review"), ("Copilot", None, None), ("SharePoint", "sharepoint", None),
        ("Teams Rooms (Crestron, Logitech)", "teams-rooms", "17-teams-rooms-fleet-health")]),
    (("Monitorización", "Monitoring"), [("SolarWinds", "solarwinds", None), ("Grafana", "grafana", None), ("Elasticsearch · Logstash · Kibana", "elk", None), ("Device42", None, None)]),
    (("Automatización", "Automation"), [("PowerShell", "powershell", "05-it-ops-console"), ("Python", None, ""), ("Microsoft Graph", "graph", None), ("Git", "git", None)]),
    (("Gestión", "Delivery"), [("ServiceNow", None, "04-itsm-kpi-dashboard"), ("Jira", "jira", "30-jira-confluence-admin-kit"), ("Confluence", "confluence", "30-jira-confluence-admin-kit"),
        ("Power BI", None, None), ("DR/BCP", "dr-bcp", "32-backup-restore-test-tracker"), (("proveedores", "vendors"), None, "23-it-vendor-contract-tracker"), ("CAB", "itsm", "40-change-calendar-risk-review")]),
]
def _toolkit_dl():
    from guides import GUIDES as _GS
    first = {}
    for q in _GS: first.setdefault(q["topic"], q["slug"])
    repos = {q["repo"] for q in POSTS}
    def item(name, topic, repo):
        label = bi(*name) if isinstance(name, tuple) else html.escape(name)
        g = f"guias/{first[topic]}.html" if topic else None
        b = ("blog/" if repo == "" else f"blog/{repo}.html") if repo is not None else None
        assert (not topic or topic in first) and (not repo or repo in repos), (name, topic, repo)
        if g:
            out = f'<a class="tk" href="{g}">{label}</a>'
            if b: out += f'<a class="tk-blog" href="{b}" aria-label="Blog: {html.escape(name if isinstance(name, str) else name[1])}">blog</a>'
            return out
        if b: return f'<a class="tk" href="{b}">{label}</a>'
        return label
    rows = "\n".join(f'      <div class="spec-row"><dt class="label">{bi(*cat)}</dt><dd>{" · ".join(item(*t) for t in tools)}</dd></div>' for cat, tools in TOOLKIT)
    return '    <dl class="spec reveal">\n' + rows + "\n    </dl>"
_tk = SEC["toolkit"]
_i = _tk.index('    <dl class="spec reveal">'); _j = _tk.index("    </dl>", _i) + len("    </dl>")
TOOLKIT_HTML = _tk[:_i] + _toolkit_dl() + _tk[_j:]
TOOLKIT_HTML = TOOLKIT_HTML.replace('Lo que estoy aprendiendo fuera del trabajo está en los proyectos.</span>',
    'Lo que estoy aprendiendo fuera del trabajo está en los proyectos. Cada herramienta enlaza con su guía, y «blog» con el artículo del repo.</span>').replace(
    "What I'm learning outside work is in the projects.</span>", "What I'm learning outside work is in the projects. Each tool links to its guide, and \u201cblog\u201d to the repo story.</span>")
journey_body = page_hero(bi("El viaje · 2015 — 2026", "The journey · 2015 — 2026"),
    bi("Once años.<br>Cinco etapas.", "Eleven years.<br>Five stages."),
    bi("De una consultora tecnológica a la sede de Madrid de una firma de servicios financieros, con la misma idea: que la tecnología funcione y no se note.",
       "From a technology consultancy to the Madrid site of a financial services firm, with the same idea throughout: technology that works and that people don't have to think about.")) \
    + "\n\n" + SEC["numbers"].replace(' u-pt0"', '"').replace('data-count="42">42<', f'data-count="{N_TOOLS}">{N_TOOLS}<') + "\n\n" + SEC["stages"].replace("{{STAGES}}", STAGES_HTML) + "\n\n" + TOOLKIT_HTML \
    + f'''

<section class="credits">
  <div class="wrap">
    <p class="label muted">{bi("Fotografías", "Photo credits")}</p>
    <ul>{CREDITS}</ul>
    <p class="muted">{bi("Imágenes de Wikimedia Commons, recortadas y comprimidas para la web.", "Images from Wikimedia Commons, cropped and compressed for the web.")}</p>
  </div>
</section>'''
if JP:
    journey_body = journey_body.replace('<section class="page-hero">', '<section class="page-hero has-bg bg-journey">', 1)
sizes["journey.html"] = write("journey.html", layout(R="", path="journey.html", active="journey", gsap=("ScrollTrigger",),
    title_en="Journey · Iñigo González", title_es="Viaje · Iñigo González",
    desc="Eleven years in IT operations in five stages: consulting, luxury retail, healthcare software, manufacturing and financial services.",
    desc_es="Once años en operaciones IT en cinco etapas: consultoría, retail de lujo, software sanitario, industria y servicios financieros.", body=journey_body,
    ld=lambda l: [crumbs((HOME, ""), (("Viaje", "Journey"), "journey.html"), lang=l)]))

# blog index
cards = "\n".join(card(p, CATS, "../") for p in POSTS_SORTED)
blog_body = page_hero("Blog · " + bi("Labs y herramientas", "Labs & tools"),
    bi("Cómo lo<br>construí.", "How I<br>built it."),
    bi("Una historia por cada proyecto de GitHub: el problema, lo que hice, lo que aprendí y los siguientes pasos. Todo con datos ficticios.",
       "One story per GitHub project: the problem, what I built, what I learned and the next steps. All with synthetic data.")) + f'''

<section class="section">
  <div class="wrap">
    <h2 class="sr-only">{bi("Todas las historias", "All stories")}</h2>
    {blog_filters(POSTS_SORTED)}
    <div class="cards">
{cards}
    </div>
    <p class="note reveal">{bi("Los laboratorios 06–16 llevan a la nube y a las flotas de GPU lo que hago en operaciones IT: validar hardware, monitorizar y gestionar releases y capacidad. Todos se reproducen en un portátil con datos simulados, y cada artículo termina con los siguientes pasos para llevarlo a un entorno real.", "Labs 06–16 take what I do in IT operations (hardware validation, monitoring, release and capacity management) to the cloud and to GPU fleets. Each one runs on a laptop with simulated data, and every story ends with the next steps to take it to a real environment.")}</p>
  </div>
</section>'''
sizes["blog/index.html"] = write("blog/index.html", layout(R="../", path="blog/", active="blog",
    title_en="Blog · IT Ops tools & labs · Iñigo González García", title_es="Blog · Herramientas y labs de IT Ops · Iñigo González García",
    desc="How I built my IT Ops tools and labs: Jamf, Entra ID, MECM + Intune, Active Directory and Teams Rooms, plus cloud, SRE and GPU labs, each with its GitHub repo.",
    desc_es="Cómo construí mis herramientas y labs de IT Ops: Jamf, Entra ID, MECM + Intune, Active Directory y Teams Rooms, y labs de cloud, SRE y GPU, cada uno en GitHub.", body=blog_body,
    ld=lambda l: [{"@type": "Blog", "@id": lurl("blog/", l) + "#blog", "url": lurl("blog/", l), "name": pick(l, "Labs y herramientas · Iñigo González", "Labs & tools · Iñigo González"),
         "inLanguage": l, "author": PERSON_REF,
         "blogPost": [{"@type": "BlogPosting", "headline": pick(l, q["title_es"], q["title_en"]), "url": lurl(f'blog/{q["repo"]}.html', l), "datePublished": q["date"]} for q in POSTS_SORTED]},
        crumbs((HOME, ""), ("Blog", "blog/"), lang=l)]))

# posts
from urllib.parse import quote as _q

def share_html(p):
    """Share links for a post: plain URLs to each network (no third-party scripts, nothing loads until clicked),
    copy-link, and the device share sheet where the browser offers one (app.js shows that button)."""
    def row(l, title, copy, copied, more):
        url = lurl(f'blog/{p["repo"]}.html', l)  # each language shares its own URL
        U = _q(url, safe="")
        T = _q(title + " · Iñigo González", safe="")
        aria = {"es": "Compartir en", "en": "Share on"}[l]
        links = [("LinkedIn", f"https://www.linkedin.com/sharing/share-offsite/?url={U}"),
                 ("X", f"https://x.com/intent/post?url={U}&amp;text={T}"),
                 ("WhatsApp", f"https://wa.me/?text={T}%20{U}"),
                 ("Email", f"mailto:?subject={T}&amp;body={U}")]
        ext = ' target="_blank" rel="noopener"'
        a = "".join(f'<a class="share-btn" href="{h}"{"" if n == "Email" else ext} aria-label="{aria} {n}">{n}</a>' for n, h in links)
        return (f'<div class="share-row {l}" lang="{l}">{a}'
                f'<button class="share-btn" type="button" data-copy="{url}" data-copied="{copied}">{copy}</button>'
                f'<button class="share-btn" type="button" data-share="{url}" data-title="{html.escape(title)}" hidden>{more}</button></div>')
    return ('<div class="share">\n'
            f'        <p class="label muted">{bi("Compartir", "Share")}</p>\n'
            f'        {row("es", p["title_es"], "Copiar enlace", "Enlace copiado", "Más…")}\n'
            f'        {row("en", p["title_en"], "Copy link", "Link copied", "More…")}\n'
            '        <p class="share-msg small muted" role="status" aria-live="polite"></p>\n'
            '      </div>')


# ---------- "Related": each guide topic points to the posts (repos) that use it, and each post back to its guides
RELATED = {
    "impresoras": ["55-printer-fleet-health"],
    "defender-asr": ["51-windows-server-baseline-drift", "52-endpoint-security-coverage"], "intune-epm": ["81-privileged-account-vault-review", "52-endpoint-security-coverage"],
    "active-directory": ["19-ad-infra-health-check", "sysadmindesksbyigg", "48-new-starter-day-one-readiness"], "android": ["02-intune-compliance-report", "48-new-starter-day-one-readiness"], "bitlocker": ["67-bitlocker-recovery-key-audit", "02-intune-compliance-report", "52-endpoint-security-coverage"],
    "ios": ["21-apple-fleet-audit"], "jira": ["30-jira-confluence-admin-kit", "72-service-desk-backlog-ageing", "04-itsm-kpi-dashboard", "40-change-calendar-risk-review", "46-problem-management-review", "49-it-project-portfolio-health"], "m365": ["27-m365-tenant-governance-review", "44-m365-copilot-readiness", "48-new-starter-day-one-readiness", "50-saas-licence-spend-review"],
    "teams": ["22-dex-experience-score"], "outlook": ["74-exchange-online-mail-flow-review", "27-m365-tenant-governance-review", "sysadmindesksbyigg"],
    "windows": ["22-dex-experience-score", "18-mecm-intune-comanagement-tracker", "sysadmindesksbyigg", "41-windows-update-ring-tracker", "80-windows-11-migration-waves"],
    "azure-ad-connect": ["03-entra-id-hygiene-audit", "19-ad-infra-health-check"], "confluence": ["82-runbook-freshness-review", "30-jira-confluence-admin-kit", "46-problem-management-review", "49-it-project-portfolio-health"],
    "git": ["16-gitops-gpu-fleet"], "jamf-pro": ["21-apple-fleet-audit", "38-it-asset-lifecycle-planner", "48-new-starter-day-one-readiness"], "mecm-sccm": ["68-intune-app-deployment-health", "18-mecm-intune-comanagement-tracker", "29-tenant-separation-cutover-planner", "41-windows-update-ring-tracker", "80-windows-11-migration-waves"],
    "teams-rooms": ["17-teams-rooms-fleet-health", "33-executive-meeting-readiness"], "powershell": ["05-it-ops-console"],
    "sharepoint": ["27-m365-tenant-governance-review", "44-m365-copilot-readiness"], "veeam": ["32-backup-restore-test-tracker"], "windows-server": ["19-ad-infra-health-check", "53-dns-dhcp-ipam-review"],
    "docker": ["10-gpu-fleet-observability", "14-slurm-gpu-ops"], "elk": ["08-edge-health-slo-monitor"],
    "conditional-access": ["62-conditional-access-policy-review", "69-pim-role-activation-review", "27-m365-tenant-governance-review", "03-entra-id-hygiene-audit", "44-m365-copilot-readiness"], "entra-sso": ["20-entra-sso-app-audit", "71-certificate-expiry-tracker", "50-saas-licence-spend-review"], "ndes-pki": ["71-certificate-expiry-tracker"],
    "grafana": ["66-grafana-alert-hygiene", "10-gpu-fleet-observability", "36-major-incident-command-kit"], "hyper-v": ["35-private-cloud-capacity-review"],
    "intune": ["02-intune-compliance-report", "68-intune-app-deployment-health", "67-bitlocker-recovery-key-audit", "18-mecm-intune-comanagement-tracker", "29-tenant-separation-cutover-planner", "41-windows-update-ring-tracker", "47-multi-site-it-scorecard", "48-new-starter-day-one-readiness", "52-endpoint-security-coverage", "80-windows-11-migration-waves"],
    "graph": ["74-exchange-online-mail-flow-review", "17-teams-rooms-fleet-health", "20-entra-sso-app-audit", "44-m365-copilot-readiness", "62-conditional-access-policy-review"], "databases": ["70-sql-server-maintenance-review", "32-backup-restore-test-tracker", "65-application-operations-review"],
    "solarwinds": ["36-major-incident-command-kit", "66-grafana-alert-hygiene"], "vsphere": ["35-private-cloud-capacity-review"],
    "avd-w365": ["73-citrix-vdi-session-health", "43-azure-cost-rightsizing"],
    "aws": ["07-aws-private-connectivity", "01-finops-cloud-cost-dashboard"], "azure-monitor": ["63-sentinel-detection-coverage", "76-siem-log-source-health", "36-major-incident-command-kit", "43-azure-cost-rightsizing"],
    "sentinel": ["76-siem-log-source-health", "63-sentinel-detection-coverage", "52-endpoint-security-coverage"],
    "linux-ad": ["64-linux-ad-integration-health", "19-ad-infra-health-check"], "landscape": ["64-linux-ad-integration-health"],
    "rhel": ["64-linux-ad-integration-health"], "ubuntu": ["64-linux-ad-integration-health"],
    "dr-bcp": ["58-business-impact-analysis", "32-backup-restore-test-tracker", "49-it-project-portfolio-health"], "cisco": ["26-ot-segmentation-lab", "45-network-config-compliance"], "fortigate": ["79-firewall-rule-review", "26-ot-segmentation-lab", "45-network-config-compliance"],
    "compliance": ["25-security-controls-evidence", "51-windows-server-baseline-drift"], "kubernetes": ["06-kubernetes-ingress-lab", "15-multi-tenant-gpu-scheduling", "09-gpu-node-remediation"],
    "m365-pim": ["69-pim-role-activation-review", "27-m365-tenant-governance-review"], "purview": ["25-security-controls-evidence", "44-m365-copilot-readiness"], "tenant-migration": ["29-tenant-separation-cutover-planner", "49-it-project-portfolio-health"],
    "nutanix": ["35-private-cloud-capacity-review"], "qualys": ["25-security-controls-evidence", "39-vulnerability-remediation-sla"], "openshift": ["35-private-cloud-capacity-review"],
    "terraform": ["07-aws-private-connectivity"],
    "cashdro": ["34-venue-service-readiness"], "hotel-preopening": ["24-hospitality-it-preopening"], "icg-hiopos": ["34-venue-service-readiness"],
    "iptv-hotel": ["34-venue-service-readiness"], "pms-hotel": ["34-venue-service-readiness", "24-hospitality-it-preopening"],
    "alta-usuario": ["03-entra-id-hygiene-audit", "42-retail-store-it-health", "48-new-starter-day-one-readiness"], "backup-cinta": ["32-backup-restore-test-tracker"], "o365-licencias": ["27-m365-tenant-governance-review", "50-saas-licence-spend-review"],
    "poly-salas": ["33-executive-meeting-readiness", "17-teams-rooms-fleet-health"],
    "monitorizacion-alarmas": ["66-grafana-alert-hygiene", "65-application-operations-review", "36-major-incident-command-kit", "08-edge-health-slo-monitor", "46-problem-management-review"],
    "mdm-moviles": ["02-intune-compliance-report", "21-apple-fleet-audit"], "presupuesto-it": ["23-it-vendor-contract-tracker", "84-it-showback-chargeback", "01-finops-cloud-cost-dashboard", "43-azure-cost-rightsizing", "47-multi-site-it-scorecard", "49-it-project-portfolio-health", "50-saas-licence-spend-review", "54-it-business-case-builder", "59-market-data-entitlement-review"],
    "sqlserver-backup": ["32-backup-restore-test-tracker"], "veeam-restauraciones": ["32-backup-restore-test-tracker"],
    "vmware-mantenimiento": ["35-private-cloud-capacity-review", "40-change-calendar-risk-review"], "ca-sede": ["62-conditional-access-policy-review", "27-m365-tenant-governance-review", "03-entra-id-hygiene-audit"],
    "dr-prueba": ["58-business-impact-analysis", "32-backup-restore-test-tracker", "40-change-calendar-risk-review", "47-multi-site-it-scorecard"], "teams-rooms-crestron": ["17-teams-rooms-fleet-health", "33-executive-meeting-readiness"],
    "cyberark": ["81-privileged-account-vault-review", "69-pim-role-activation-review", "37-iam-access-review"],
    "pim-jit": ["69-pim-role-activation-review", "27-m365-tenant-governance-review", "81-privileged-account-vault-review"], "device42": ["78-comms-room-ups-health", "38-it-asset-lifecycle-planner", "45-network-config-compliance", "47-multi-site-it-scorecard", "56-cmdb-data-quality-review"], "winserver-parches": ["39-vulnerability-remediation-sla", "40-change-calendar-risk-review", "51-windows-server-baseline-drift", "61-change-freeze-oncall-planner"], "tanium": ["25-security-controls-evidence", "39-vulnerability-remediation-sla"], "python-it": ["05-it-ops-console", "50-saas-licence-spend-review"], "intune-anillos": ["18-mecm-intune-comanagement-tracker", "02-intune-compliance-report", "39-vulnerability-remediation-sla", "41-windows-update-ring-tracker"], "azure-costes": ["43-azure-cost-rightsizing", "84-it-showback-chargeback", "01-finops-cloud-cost-dashboard", "50-saas-licence-spend-review"], "copilot-m365": ["27-m365-tenant-governance-review", "44-m365-copilot-readiness", "57-ai-use-case-register"], "corner-preapertura": ["24-hospitality-it-preopening", "42-retail-store-it-health"], "linea-voz": ["36-major-incident-command-kit", "60-fix-session-health"], "oficina-crece": ["38-it-asset-lifecycle-planner", "04-itsm-kpi-dashboard", "47-multi-site-it-scorecard"], "ad-delegacion": ["19-ad-infra-health-check", "37-iam-access-review", "64-linux-ad-integration-health"], "powershell-altas": ["37-iam-access-review", "03-entra-id-hygiene-audit", "48-new-starter-day-one-readiness", "59-market-data-entitlement-review"], "gpo-seguridad": ["25-security-controls-evidence", "51-windows-server-baseline-drift"], "dns-dhcp": ["53-dns-dhcp-ipam-review", "19-ad-infra-health-check"], "business-case": ["54-it-business-case-builder", "84-it-showback-chargeback", "23-it-vendor-contract-tracker", "01-finops-cloud-cost-dashboard", "43-azure-cost-rightsizing", "49-it-project-portfolio-health", "50-saas-licence-spend-review"], "idrac-ilo": ["35-private-cloud-capacity-review", "78-comms-room-ups-health"], "cmdb": ["56-cmdb-data-quality-review", "38-it-asset-lifecycle-planner", "04-itsm-kpi-dashboard", "45-network-config-compliance", "46-problem-management-review"], "gpo": ["19-ad-infra-health-check", "51-windows-server-baseline-drift"], "keycloak": ["20-entra-sso-app-audit"], "it-ot": ["26-ot-segmentation-lab", "79-firewall-rule-review"], "consejo": ["33-executive-meeting-readiness"], "mantenimiento-clinico": ["40-change-calendar-risk-review", "61-change-freeze-oncall-planner"], "wifi-huespedes": ["34-venue-service-readiness", "53-dns-dhcp-ipam-review"], "zos": ["40-change-calendar-risk-review"], "mysql-mariadb": ["32-backup-restore-test-tracker"], "postgresql": ["32-backup-restore-test-tracker"], "zabbix": ["34-venue-service-readiness", "08-edge-health-slo-monitor", "66-grafana-alert-hygiene"], "ai-act": ["57-ai-use-case-register", "25-security-controls-evidence", "44-m365-copilot-readiness"], "sai-sala": ["78-comms-room-ups-health", "36-major-incident-command-kit"], "zabbix-local": ["34-venue-service-readiness"], "mikrotik-tplink": ["34-venue-service-readiness", "24-hospitality-it-preopening"], "nginx-apache": ["08-edge-health-slo-monitor"], "wordpress-docker": ["32-backup-restore-test-tracker"], "rabbitmq-clinica": ["36-major-incident-command-kit"], "glpi": ["04-itsm-kpi-dashboard", "38-it-asset-lifecycle-planner", "46-problem-management-review", "56-cmdb-data-quality-review"], "proveedores-conectividad": ["83-wan-connectivity-provider-review", "23-it-vendor-contract-tracker", "28-euc-provider-service-review", "47-multi-site-it-scorecard"],
    "windows11-migracion": ["80-windows-11-migration-waves", "18-mecm-intune-comanagement-tracker", "29-tenant-separation-cutover-planner", "41-windows-update-ring-tracker", "47-multi-site-it-scorecard"],
    "entornos-prueba": ["77-release-readiness-review", "40-change-calendar-risk-review", "61-change-freeze-oncall-planner", "46-problem-management-review", "49-it-project-portfolio-health", "65-application-operations-review"],
    "router-4g": ["42-retail-store-it-health"],
    "cisco-wap": ["45-network-config-compliance", "34-venue-service-readiness"], "cacti": ["08-edge-health-slo-monitor"], "pfsense": ["79-firewall-rule-review", "45-network-config-compliance", "26-ot-segmentation-lab"], "opnsense": ["79-firewall-rule-review", "26-ot-segmentation-lab", "39-vulnerability-remediation-sla"], "nagios": ["08-edge-health-slo-monitor", "36-major-incident-command-kit"], "squid": ["25-security-controls-evidence"], "freeradius": ["37-iam-access-review", "45-network-config-compliance"], "asterisk": ["36-major-incident-command-kit"], "splunk": ["76-siem-log-source-health", "63-sentinel-detection-coverage", "25-security-controls-evidence", "39-vulnerability-remediation-sla"], "cripto": ["25-security-controls-evidence"],
    "cisco-sede": ["45-network-config-compliance", "83-wan-connectivity-provider-review", "60-fix-session-health"], "cisco-basico": ["45-network-config-compliance"], "switch-hp": ["45-network-config-compliance"],
    "impresoras-tienda": ["42-retail-store-it-health", "55-printer-fleet-health"],
    "anyconnect-retail": ["42-retail-store-it-health", "46-problem-management-review"],
    "as400": ["42-retail-store-it-health"],
    "lan-wan-wifi": ["83-wan-connectivity-provider-review", "42-retail-store-it-health"],
    "itsm": ["72-service-desk-backlog-ageing", "36-major-incident-command-kit", "40-change-calendar-risk-review", "77-release-readiness-review", "46-problem-management-review", "04-itsm-kpi-dashboard", "61-change-freeze-oncall-planner", "82-runbook-freshness-review"],
    "datos-mercado": ["75-market-data-feed-health", "59-market-data-entitlement-review", "60-fix-session-health"],
    "citrix-vdi": ["73-citrix-vdi-session-health", "22-dex-experience-score", "35-private-cloud-capacity-review"],
    "citrix-apps": ["73-citrix-vdi-session-health"],
}
from guides import GUIDES as _GR, TOPICS as _TR, LEVELS as _LR
_POST_BY_REPO = {q["repo"]: q for q in POSTS}
_TOPIC_R = {t[1]: t for t in _TR}
assert all(t in _TOPIC_R for t in RELATED), [t for t in RELATED if t not in _TOPIC_R]
assert all(r in _POST_BY_REPO for rs in RELATED.values() for r in rs), [r for rs in RELATED.values() for r in rs if r not in _POST_BY_REPO]
_TORDER = [t[1] for t in _TR]
GUIDES_FOR_POST = {}
for _g in sorted(_GR, key=lambda q: (_TORDER.index(q["topic"]), q["slug"])):
    for _r in RELATED.get(_g["topic"], []):
        GUIDES_FOR_POST.setdefault(_r, []).append(_g)
# guides shown first in a post's related block (search intent matches the post)
GUIDE_PIN = {"19-ad-infra-health-check": [q for q in _GR if q["slug"] == "active-directory-comprobar-la-salud-dcdiag-repadmin-dns-sysvol-y-un-dc-que-no-replica"],
             "78-comms-room-ups-health": [q for x in ("sai-apc-tarjeta-de-red-avisos-autotest-baterias-apagado-con-powerchute-y-un-corte-sin-aviso",
                                                      "zabbix-fuera-de-banda-y-energia-idrac-ilo-sai-apc-vmware-proxy-de-sede-y-un-proxy-que-deja-de-enviar-datos")
                                          for q in _GR if q["slug"] == x],
             "79-firewall-rule-review": [q for x in ("fortigate-revision-de-reglas-contador-de-usos-reglas-sin-uso-any-any-reglas-tapadas-dueno-y-caducidad",
                                                     "fortigate-politicas-con-minimo-privilegio-vpn-con-entra-id-tuneles-entre-sedes-y-un-usuario-que-no-llega")
                                         for q in _GR if q["slug"] == x],
             "80-windows-11-migration-waves": [q for x in ("windows-11-migrar-los-equipos-de-una-sede-con-sala-de-trading",
                                                           "windows-11-actualizaciones-que-fallan-o-se-deshacen-historial-registros-dism-sfc-y-reinicio-de-componentes")
                                               for q in _GR if q["slug"] == x],
             "81-privileged-account-vault-review": [q for x in ("cyberark-safes-rotacion-automatica-sesiones-grabadas-y-una-cuenta-que-el-cpm-no-cambia",
                                                                "intune-epm-quitar-administrador-local-y-elevar-solo-lo-necesario")
                                                    for q in _GR if q["slug"] == x],
             "82-runbook-freshness-review": [q for x in ("confluence-espacio-de-it-y-runbooks-que-se-usan",
                                                         "incidencia-grave-major-incident-declarar-roles-puente-comunicaciones-cronologia-y-revision-posterior")
                                             for q in _GR if q["slug"] == x],
             "83-wan-connectivity-provider-review": [q for x in ("proveedores-de-conectividad-inventario-de-circuitos-averias-y-sla",
                                                                 "lan-wan-y-wifi-conectar-plantas-y-sedes-de-varios-paises")
                                                     for q in _GR if q["slug"] == x],
             "84-it-showback-chargeback": [q for x in ("azure-cost-management-ambitos-presupuestos-etiquetas-reservas-focus-y-la-factura-que-se-dispara",
                                                       "presupuesto-de-it-preparar-y-seguir-el-presupuesto-anual-en-una-empresa-multisede")
                                           for q in _GR if q["slug"] == x]}
def related_html(items):
    """items: (href, kicker_es, kicker_en, title_es, title_en)"""
    if not items: return ""
    links = "".join(f'<a class="related-link" href="{h}"><span class="label muted">{bi(ke, ken)}</span>'
                    f'<span class="related-t">{bi(html.escape(te), html.escape(ten))}</span></a>' for h, ke, ken, te, ten in items)
    return (f'\n  <div class="wrap related">\n    <h2 class="label kicker related-h">{bi("Relacionado", "Related")}</h2>\n'
            f'    <div class="related-grid">{links}</div>\n  </div>')
# guides shown in a guide's "Related" block after its posts (other guides on the same job, by slug)
GUIDE_RELATED = {
    "keycloak-sso-realm-clientes-oidc-y-saml-active-directory-por-ldap-mfa-e-invalid-redirect-uri": [
        "entra-sso-saml-dar-de-alta-una-aplicacion-y-login-que-falla",
        "nginx-y-apache-proxy-inverso-tls-cabeceras-timeouts-y-un-502-bad-gateway"],
}
_GUIDE_BY_SLUG = {q["slug"]: q for q in _GR}
assert all(k in _GUIDE_BY_SLUG and all(x in _GUIDE_BY_SLUG for x in v) for k, v in GUIDE_RELATED.items()), "GUIDE_RELATED: unknown guide slug"
def related_for_guide(topic, slug=None):
    items = [(f'../blog/{r}.html', f'Blog · {_POST_BY_REPO[r].get("label", _POST_BY_REPO[r]["n"])}', f'Blog · {_POST_BY_REPO[r].get("label", _POST_BY_REPO[r]["n"])}',
              _POST_BY_REPO[r]["title_es"], _POST_BY_REPO[r]["title_en"]) for r in RELATED.get(topic, [])]
    items += [(f'{x}.html', "Guía", "Guide", _GUIDE_BY_SLUG[x]["title_es"], _GUIDE_BY_SLUG[x]["title_en"]) for x in GUIDE_RELATED.get(slug, [])]
    return related_html(items)
# posts that link to each other in "Related" (shown before the guides)
POST_RELATED = {
    "57-ai-use-case-register": ["44-m365-copilot-readiness", "25-security-controls-evidence", "54-it-business-case-builder"],
    "56-cmdb-data-quality-review": ["38-it-asset-lifecycle-planner", "46-problem-management-review", "04-itsm-kpi-dashboard"],
    "55-printer-fleet-health": ["42-retail-store-it-health", "38-it-asset-lifecycle-planner", "47-multi-site-it-scorecard"],
    "54-it-business-case-builder": ["49-it-project-portfolio-health", "50-saas-licence-spend-review", "23-it-vendor-contract-tracker"],
    "53-dns-dhcp-ipam-review": ["19-ad-infra-health-check", "45-network-config-compliance"],
    "63-sentinel-detection-coverage": ["52-endpoint-security-coverage", "36-major-incident-command-kit", "25-security-controls-evidence", "76-siem-log-source-health"],
    "76-siem-log-source-health": ["63-sentinel-detection-coverage", "25-security-controls-evidence", "36-major-incident-command-kit"],
    "52-endpoint-security-coverage": ["02-intune-compliance-report", "51-windows-server-baseline-drift", "63-sentinel-detection-coverage", "67-bitlocker-recovery-key-audit"],
    "51-windows-server-baseline-drift": ["19-ad-infra-health-check", "39-vulnerability-remediation-sla", "53-dns-dhcp-ipam-review"],
    "50-saas-licence-spend-review": ["43-azure-cost-rightsizing", "84-it-showback-chargeback", "23-it-vendor-contract-tracker", "54-it-business-case-builder"],
    "49-it-project-portfolio-health": ["40-change-calendar-risk-review", "46-problem-management-review", "54-it-business-case-builder"],
    "48-new-starter-day-one-readiness": ["37-iam-access-review", "03-entra-id-hygiene-audit"],
    "47-multi-site-it-scorecard": ["04-itsm-kpi-dashboard", "28-euc-provider-service-review", "55-printer-fleet-health", "83-wan-connectivity-provider-review"],
    "68-intune-app-deployment-health": ["18-mecm-intune-comanagement-tracker", "41-windows-update-ring-tracker", "02-intune-compliance-report"],
    "67-bitlocker-recovery-key-audit": ["02-intune-compliance-report", "52-endpoint-security-coverage", "41-windows-update-ring-tracker"],
    "66-grafana-alert-hygiene": ["36-major-incident-command-kit", "08-edge-health-slo-monitor", "65-application-operations-review"],
    "65-application-operations-review": ["46-problem-management-review", "23-it-vendor-contract-tracker", "36-major-incident-command-kit", "82-runbook-freshness-review"],
    "46-problem-management-review": ["36-major-incident-command-kit", "40-change-calendar-risk-review", "49-it-project-portfolio-health", "56-cmdb-data-quality-review", "65-application-operations-review"],
    "45-network-config-compliance": ["38-it-asset-lifecycle-planner", "26-ot-segmentation-lab", "53-dns-dhcp-ipam-review", "79-firewall-rule-review", "83-wan-connectivity-provider-review"],
    "44-m365-copilot-readiness": ["27-m365-tenant-governance-review", "25-security-controls-evidence", "57-ai-use-case-register"],
    "02-intune-compliance-report": ["18-mecm-intune-comanagement-tracker", "41-windows-update-ring-tracker", "52-endpoint-security-coverage", "67-bitlocker-recovery-key-audit"],
    "62-conditional-access-policy-review": ["27-m365-tenant-governance-review", "03-entra-id-hygiene-audit", "37-iam-access-review", "69-pim-role-activation-review"],
    "69-pim-role-activation-review": ["62-conditional-access-policy-review", "37-iam-access-review", "27-m365-tenant-governance-review", "81-privileged-account-vault-review"],
    "03-entra-id-hygiene-audit": ["62-conditional-access-policy-review", "37-iam-access-review", "20-entra-sso-app-audit"],
    "04-itsm-kpi-dashboard": ["47-multi-site-it-scorecard", "28-euc-provider-service-review", "56-cmdb-data-quality-review", "72-service-desk-backlog-ageing"],
    "72-service-desk-backlog-ageing": ["04-itsm-kpi-dashboard", "28-euc-provider-service-review", "46-problem-management-review"],
    "05-it-ops-console": ["38-it-asset-lifecycle-planner", "19-ad-infra-health-check"],
    "06-kubernetes-ingress-lab": ["07-aws-private-connectivity", "08-edge-health-slo-monitor"],
    "07-aws-private-connectivity": ["06-kubernetes-ingress-lab", "01-finops-cloud-cost-dashboard"],
    "08-edge-health-slo-monitor": ["36-major-incident-command-kit", "10-gpu-fleet-observability", "66-grafana-alert-hygiene"],
    "09-gpu-node-remediation": ["10-gpu-fleet-observability", "11-gpu-fleet-lifecycle"],
    "10-gpu-fleet-observability": ["09-gpu-node-remediation", "08-edge-health-slo-monitor"],
    "11-gpu-fleet-lifecycle": ["16-gitops-gpu-fleet", "13-cluster-acceptance-burnin"],
    "12-gpu-goodput-mtbi": ["14-slurm-gpu-ops", "15-multi-tenant-gpu-scheduling"],
    "13-cluster-acceptance-burnin": ["11-gpu-fleet-lifecycle", "09-gpu-node-remediation"],
    "14-slurm-gpu-ops": ["12-gpu-goodput-mtbi", "15-multi-tenant-gpu-scheduling"],
    "15-multi-tenant-gpu-scheduling": ["14-slurm-gpu-ops", "16-gitops-gpu-fleet"],
    "16-gitops-gpu-fleet": ["11-gpu-fleet-lifecycle", "15-multi-tenant-gpu-scheduling"],
    "17-teams-rooms-fleet-health": ["33-executive-meeting-readiness", "22-dex-experience-score"],
    "18-mecm-intune-comanagement-tracker": ["41-windows-update-ring-tracker", "29-tenant-separation-cutover-planner", "68-intune-app-deployment-health", "80-windows-11-migration-waves"],
    "20-entra-sso-app-audit": ["37-iam-access-review", "27-m365-tenant-governance-review", "71-certificate-expiry-tracker"],
    "71-certificate-expiry-tracker": ["20-entra-sso-app-audit", "62-conditional-access-policy-review", "03-entra-id-hygiene-audit"],
    "21-apple-fleet-audit": ["02-intune-compliance-report", "38-it-asset-lifecycle-planner", "52-endpoint-security-coverage"],
    "23-it-vendor-contract-tracker": ["28-euc-provider-service-review", "43-azure-cost-rightsizing", "50-saas-licence-spend-review", "54-it-business-case-builder", "65-application-operations-review", "83-wan-connectivity-provider-review"],
    "24-hospitality-it-preopening": ["34-venue-service-readiness", "42-retail-store-it-health"],
    "25-security-controls-evidence": ["39-vulnerability-remediation-sla", "37-iam-access-review", "57-ai-use-case-register"],
    "26-ot-segmentation-lab": ["25-security-controls-evidence", "39-vulnerability-remediation-sla", "79-firewall-rule-review"],
    "79-firewall-rule-review": ["45-network-config-compliance", "26-ot-segmentation-lab", "76-siem-log-source-health"],
    "80-windows-11-migration-waves": ["41-windows-update-ring-tracker", "18-mecm-intune-comanagement-tracker", "67-bitlocker-recovery-key-audit", "38-it-asset-lifecycle-planner"],
    "81-privileged-account-vault-review": ["69-pim-role-activation-review", "37-iam-access-review", "62-conditional-access-policy-review"],
    "84-it-showback-chargeback": ["43-azure-cost-rightsizing", "50-saas-licence-spend-review", "01-finops-cloud-cost-dashboard"],
    "83-wan-connectivity-provider-review": ["23-it-vendor-contract-tracker", "47-multi-site-it-scorecard", "45-network-config-compliance"],
    "82-runbook-freshness-review": ["30-jira-confluence-admin-kit", "36-major-incident-command-kit", "65-application-operations-review"],
    "27-m365-tenant-governance-review": ["62-conditional-access-policy-review", "44-m365-copilot-readiness", "20-entra-sso-app-audit", "74-exchange-online-mail-flow-review"],
    "74-exchange-online-mail-flow-review": ["27-m365-tenant-governance-review", "37-iam-access-review", "62-conditional-access-policy-review"],
    "28-euc-provider-service-review": ["04-itsm-kpi-dashboard", "23-it-vendor-contract-tracker"],
    "29-tenant-separation-cutover-planner": ["27-m365-tenant-governance-review", "18-mecm-intune-comanagement-tracker"],
    "30-jira-confluence-admin-kit": ["82-runbook-freshness-review", "23-it-vendor-contract-tracker", "27-m365-tenant-governance-review"],
    "31-dealer-systems-health": ["42-retail-store-it-health", "28-euc-provider-service-review"],
    "60-fix-session-health": ["59-market-data-entitlement-review", "75-market-data-feed-health", "36-major-incident-command-kit", "45-network-config-compliance"],
    "59-market-data-entitlement-review": ["60-fix-session-health", "75-market-data-feed-health", "50-saas-licence-spend-review", "37-iam-access-review"],
    "75-market-data-feed-health": ["59-market-data-entitlement-review", "60-fix-session-health", "66-grafana-alert-hygiene"],
    "58-business-impact-analysis": ["32-backup-restore-test-tracker", "36-major-incident-command-kit", "35-private-cloud-capacity-review", "78-comms-room-ups-health"],
    "78-comms-room-ups-health": ["38-it-asset-lifecycle-planner", "47-multi-site-it-scorecard", "58-business-impact-analysis"],
    "32-backup-restore-test-tracker": ["35-private-cloud-capacity-review", "36-major-incident-command-kit", "58-business-impact-analysis", "70-sql-server-maintenance-review"],
    "70-sql-server-maintenance-review": ["32-backup-restore-test-tracker", "65-application-operations-review", "35-private-cloud-capacity-review"],
    "33-executive-meeting-readiness": ["17-teams-rooms-fleet-health", "21-apple-fleet-audit"],
    "34-venue-service-readiness": ["24-hospitality-it-preopening", "42-retail-store-it-health", "53-dns-dhcp-ipam-review"],
    "35-private-cloud-capacity-review": ["32-backup-restore-test-tracker", "43-azure-cost-rightsizing"],
    "36-major-incident-command-kit": ["46-problem-management-review", "40-change-calendar-risk-review", "60-fix-session-health", "63-sentinel-detection-coverage", "66-grafana-alert-hygiene", "82-runbook-freshness-review"],
    "64-linux-ad-integration-health": ["19-ad-infra-health-check", "37-iam-access-review", "53-dns-dhcp-ipam-review"],
    "37-iam-access-review": ["48-new-starter-day-one-readiness", "03-entra-id-hygiene-audit", "59-market-data-entitlement-review", "64-linux-ad-integration-health", "81-privileged-account-vault-review"],
    "38-it-asset-lifecycle-planner": ["45-network-config-compliance", "21-apple-fleet-audit", "55-printer-fleet-health", "56-cmdb-data-quality-review", "78-comms-room-ups-health"],
    "sysadmindesksbyigg": ["19-ad-infra-health-check", "02-intune-compliance-report"],
    "01-finops-cloud-cost-dashboard": ["43-azure-cost-rightsizing", "84-it-showback-chargeback", "35-private-cloud-capacity-review"],
    "43-azure-cost-rightsizing": ["01-finops-cloud-cost-dashboard", "84-it-showback-chargeback", "23-it-vendor-contract-tracker", "50-saas-licence-spend-review"],
    "19-ad-infra-health-check": ["20-entra-sso-app-audit", "03-entra-id-hygiene-audit", "51-windows-server-baseline-drift", "53-dns-dhcp-ipam-review", "64-linux-ad-integration-health"],
    "41-windows-update-ring-tracker": ["18-mecm-intune-comanagement-tracker", "02-intune-compliance-report", "80-windows-11-migration-waves"],
    "42-retail-store-it-health": ["31-dealer-systems-health", "34-venue-service-readiness", "55-printer-fleet-health"],
    "61-change-freeze-oncall-planner": ["40-change-calendar-risk-review", "36-major-incident-command-kit", "58-business-impact-analysis", "77-release-readiness-review"],
    "77-release-readiness-review": ["40-change-calendar-risk-review", "61-change-freeze-oncall-planner", "65-application-operations-review"],
    "40-change-calendar-risk-review": ["61-change-freeze-oncall-planner", "36-major-incident-command-kit", "04-itsm-kpi-dashboard", "49-it-project-portfolio-health", "77-release-readiness-review"],
    "39-vulnerability-remediation-sla": ["25-security-controls-evidence", "37-iam-access-review", "51-windows-server-baseline-drift"],
    "22-dex-experience-score": ["21-apple-fleet-audit", "28-euc-provider-service-review", "73-citrix-vdi-session-health"],
    "73-citrix-vdi-session-health": ["22-dex-experience-score", "35-private-cloud-capacity-review", "41-windows-update-ring-tracker"],
}
def related_for_post(repo):
    out = []
    for r in POST_RELATED.get(repo, []):
        q = _POST_BY_REPO[r]
        out.append((f'{r}.html', f'Blog · {q["n"]}', f'Blog · {q["n"]}', q["title_es"], q["title_en"]))
    for g in (GUIDE_PIN.get(repo, []) + [x for x in GUIDES_FOR_POST.get(repo, []) if x not in GUIDE_PIN.get(repo, [])])[:4]:
        L = _LR[_TOPIC_R[g["topic"]][0]]
        out.append((f'../guias/{g["slug"]}.html', f'Guía · {L["n_es"]}', f'Guide · {L["n_en"]}', g["title_es"], g["title_en"]))
    return related_html(out)

SIM_EN_TICKETS = [
    ("vpn-anyconnect", "Cisco AnyConnect «Certificate Validation Failure»"),
    ("ad-lockout", "the account that locks every morning (event 4740)"),
    ("print-queue", "a stuck print queue"),
    ("android-work-profile", "the Android work profile with no work apps"),
    ("citrix-session", "a Citrix app stuck on «Starting...»"),
    ("as400-user-disabled", "an AS400 (IBM i) disabled profile"),
    ("sap-printer-sap", "SAP not printing"),
    ("zabbix-agent-unreachable", "an unreachable Zabbix agent"),
    ("ps-ad-weekly-report", "a PowerShell AD report with no inactive accounts"),
    ("ps-inventory-csv", "gaps in a PowerShell inventory CSV"),
    ("esxi-not-responding", "an ESXi host «not responding» in vCenter"),
    ("aruba-voice-vlan", "IP phones not getting the voice VLAN on HPE Aruba"),
    ("vmware-host-maint", "a vSphere host stuck entering maintenance mode"),
]
# the tickets that have their own English page in SysAdmin Desks (/en/tickets/<id>); the rest are bilingual at /tickets/<id>#en
SIM_EN = {s for s, _ in SIM_EN_TICKETS}

def sim_en_links(u, lang):
    links = " · ".join(f'<a href="{u}en/tickets/{s}">{t}</a>' for s, t in SIM_EN_TICKETS)
    lead = "En inglés, tickets reales para practicar gratis:" if lang == "es" else "In English: practise real tickets for free —"
    return f'\n<p lang="en"><strong>{lead}</strong> {links}.</p>' if lang == "en" else f'\n<p><strong>{lead}</strong> <span lang="en">{links}</span>.</p>'

def sim_more(p, lang):
    if not p.get("app"): return ""
    return _sim_more(p, lang) + sim_en_links(p["app"], lang)

def _sim_more(p, lang):
    u = p["app"]
    if lang == "es":
        return (f'\n<p>Más sobre el simulador: <a href="{u}about">qué es SysAdmin Desks</a>, <a href="{u}help">cómo se resuelve un ticket paso a paso</a>, '
                f'<a href="{u}faq">preguntas frecuentes</a> y <a href="{u}tickets/">los 193 tickets para practicar</a>, entre ellos <a href="{u}tickets/active-directory">los tickets de Active Directory</a>.</p>')
    return (f'\n<p>More about the simulator: <a href="{u}about#en">what SysAdmin Desks is</a>, <a href="{u}help#en">how a ticket is solved step by step</a>, '
            f'<a href="{u}faq#en">frequently asked questions</a> and <a href="{u}tickets/#en">the 193 tickets to practise</a>, including <a href="{u}tickets/active-directory#en">the Active Directory tickets</a>.</p>')

def aside_cta(p):
    if p.get("app"):
        return f"""<p class="label muted">{bi("Pruébalo", "Try it")}</p>
      <p class="repo-name">SysAdmin Desks</p>
      <a class="btn" href="{p['app']}" target="_blank" rel="noopener noreferrer">{bi("Ir a SysAdmin Desks", "Go to SysAdmin Desks")} ↗</a>
      <p class="muted small">{bi("Gratis, en español e inglés. Empresa y personas ficticias.", "Free, in English and Spanish. Fictional company and people.")}</p>"""
    return f"""<p class="label muted">{bi("El repositorio", "The repository")}</p>
      <p class="repo-name">{p["repo"]}</p>
      <a class="btn" href="{GITHUB}/{p["repo"]}" target="_blank" rel="noopener">{bi("Ver en GitHub", "View on GitHub")} ↗</a>
      <p class="muted small">{bi("Datos ficticios. Nada de código, datos ni sistemas de ninguna empresa.", "Synthetic data. No employer code, data or systems.")}</p>"""

def next_links(p):
    """From a post to the pages by technology that list its tool, its checklist, the paths by role and the error codes."""
    ts = [t for t in tech.TECH if p["n"] in t[10].split()][:2]
    rows = [(f"../guias/{k[0]}.html", f"Checklist: {k[1]}", f"Checklist: {k[2]}") for k in checklists.CHECKLISTS if k[12] == p["n"]]
    rows += [(f"../guias/{t[0]}.html", f"Guías de {t[1]}", f"{t[2]} guides") for t in ts]
    if not ts: rows.append(("../guias.html#por-tecnologia", "Guías por tecnología", "Guides by technology"))
    rows += [("../guias.html#empieza-aqui", "Rutas para empezar en IT", "Routes to start in IT"), ("../error-codes.html", "Códigos de error y eventos", "Error codes and event IDs")]
    return (f'<p class="label muted">{bi("Sigue por aquí", "Where to go next")}</p>'
            f'<ul class="next-links">{"".join(f"<li><a href={chr(34)}{u}{chr(34)}>{bi(html.escape(a), html.escape(b))}</a></li>" for u, a, b in rows)}</ul>')

def post_figure(p):
    """The report the repo generates from its demo data, at the top of the story."""
    img = blog_img(p["n"])
    if not img: return ""
    return (f'<figure class="post-fig"><a href="{GITHUB}/{p["repo"]}" target="_blank" rel="noopener">'
            f'<img src="../{img[0]}" alt="[es]Informe de {html.escape(p['repo'])} con los datos ficticios de la demo[en]Report of {html.escape(p['repo'])} from the fictional demo data" width="{img[1]}" height="{img[2]}" decoding="async"></a>'
            f'<figcaption class="small muted">{bi("Informe que genera el repo con los datos ficticios de la demo.", "Report the repo builds from the fictional demo data.")}</figcaption></figure>')

import extras
from pages import GISCUS, COMMENTS_ON
# Posts and guides whose title and text stay as they are (decided 2-dic-2026), and the guide being measured until 28-dic-2026
KEEP_POSTS = {"19", "22", "44", "14", "32", "10"}
KEEP_GUIDES = {"active-directory-directiva-de-contrasenas-pso-bloqueos-y-la-cuenta-que-se-bloquea-cada-manana"}

def post_h1(p):
    """The headline of a post, with what people search for (its search title) on a line above it, inside the same <h1>."""
    if p["n"] in KEEP_POSTS or p.get("app"):
        return bi(html.escape(p["title_es"]), html.escape(p["title_en"]))
    return bi(f'<span class="h1-kw">{html.escape(extras.short_title(p, "es"))}</span> {html.escape(p["title_es"])}',
              f'<span class="h1-kw">{html.escape(extras.short_title(p, "en"))}</span> {html.escape(p["title_en"])}')

def author_box(R="../", guide=False):
    """Who signs the page, under every post and guide. No job title and no employer names."""
    how = f'<a href="{R}guias.html#como-se-hacen">{bi("Cómo se hacen las guías", "How the guides are made")}</a>' if guide else ""
    return (f'<section class="author-box" aria-label="Iñigo González"><span class="author-mark" aria-hidden="true">IG</span><div>'
            f'<p class="label kicker">{bi("Autor", "Author")}</p>'
            f'<p class="author-n"><a href="{R}about.html" rel="author">Iñigo González</a></p>'
            f'<p class="author-t">{bi("En operaciones IT desde 2015: consultoría, retail de lujo, sanidad, industria y servicios financieros. Publico guías paso a paso y herramientas de código abierto.", "In IT operations since 2015: consulting, luxury retail, healthcare, manufacturing and financial services. I publish step-by-step guides and open-source tools.")}</p>'
            f'<p class="author-l"><a href="{R}journey.html">{bi("Mi trayectoria", "My background")}</a>{how}'
            f'<a href="{GITHUB}" target="_blank" rel="me noopener">GitHub ↗</a><a href="{LINKEDIN}" target="_blank" rel="me noopener">LinkedIn ↗</a></p></div></section>')

VERSION_RE = re.compile(r"Windows Server 20\d\d(?: R2)?|Windows 11,? (?:version )?2\dH\d|Ubuntu(?: Server)? \d\d\.04|RHEL \d+|ESXi \d|vSphere \d"
                        r"|Zabbix \d\.\d|PowerShell 7(?:\.\d)?|SQL Server 20\d\d|FortiOS \d\.\d|iOS \d\d|macOS \d\d|PostgreSQL \d\d|MySQL \d\.\d"
                        r"|GLPI \d\d|Keycloak \d\d|Nagios Core \d|Python 3\.\d+|Grafana \d\d")
def guide_facts(q):
    """Dates of the guide and the product versions its own text names. It says "named", not "tested": nothing here is a claim of testing."""
    seen = list(dict.fromkeys(re.sub(r",? version ", " ", v).replace("Ubuntu Server", "Ubuntu") for v in VERSION_RE.findall(q["en"])))
    rows = [(("Publicada", "Published"), fdate(q["date"]))]
    if q.get("updated") and q["updated"] != q["date"]: rows.append((("Revisada", "Revised"), fdate(q["updated"])))
    if seen: rows.append((("Versiones que cita", "Versions it names"), html.escape(", ".join(seen))))
    return '<dl class="g-facts">' + "".join(f"<div><dt>{bi(*k)}</dt><dd>{v}</dd></div>" for k, v in rows) + "</dl>"

import sources
def guide_sources(slug):
    """The rows of src/sources.py for a guide, or none."""
    return next((v for k, v in sources.SOURCES.items() if slug.startswith(k)), [])

def sources_html(slug, l):
    """Links to the maker's documentation, after the text of the guide."""
    rows = "".join(f'<li><a href="{html.escape(u, quote=True)}" target="_blank" rel="noopener">{html.escape(pick(l, es, en))}</a> <span class="muted">· {site}</span></li>' for site, u, es, en in guide_sources(slug))
    if not rows: return ""
    return (f'<h2 id="{pick(l, "documentacion-oficial", "official-documentation")}">{pick(l, "Documentación oficial", "Official documentation")}</h2>'
            f'<p>{pick(l, "Páginas del fabricante para ampliar o contrastar esta guía. Algunas están solo en inglés.", "The vendor\'s own pages, to go further or to check this guide against.")}</p><ul>{rows}</ul>\n')

def comments_html(term, R="../"):
    """The comments box of a post or guide; empty until giscus is configured in src/config.json."""
    if not COMMENTS_ON: return ""
    a = html.escape
    return (f'<div class="comments" id="comments" data-repo="{a(GISCUS["repo"])}" data-repo-id="{a(GISCUS["repo_id"])}" '
            f'data-category="{a(GISCUS["category"])}" data-category-id="{a(GISCUS["category_id"])}" data-term="{a(term)}">'
            f'<p class="label kicker">{bi("Comentarios", "Comments")}</p>'
            f'<p class="small muted">{bi("Los comentarios funcionan con GitHub Discussions (giscus). Solo se cargan si pulsas el botón, y para escribir hace falta una cuenta de GitHub.", "Comments run on GitHub Discussions (giscus). They load only when you press the button, and writing one needs a GitHub account.")}</p>'
            f'<button class="btn" type="button" data-load-comments>{bi("Cargar los comentarios", "Load comments")}</button></div>'
            f'<script src="{R}assets/comments.js" defer></script>')

order = sorted(POSTS, key=lambda p: p["n"])
# previous / next follow the numbered project stories only; the SysAdmin Desks page (it has "app") sits outside the sequence
nav_order = [q for q in order if not q.get("app")]
for p in order:
    c = CATS[p["cat"]]
    i = nav_order.index(p) if p in nav_order else None
    prev = nav_order[i - 1] if i is not None and i > 0 else None
    nxt = nav_order[i + 1] if i is not None and i + 1 < len(nav_order) else None
    def nav_link(q, label_es, label_en, cls):
        if not q: return "<span></span>"
        return f'<a class="post-nav-link {cls}" href="{q["repo"]}.html"><span class="label muted">{bi(label_es, label_en)}</span><span>{bi(html.escape(q["title_es"]), html.escape(q["title_en"]))}</span></a>'
    meta = f'{bi(*c)} · {fdate(p["date"])} · {bi(str(minutes(p["es"])) + " min", str(minutes(p["en"])) + " min read")}'
    body = page_hero(f'<a href="./">Blog</a> · {p.get("label", p["n"])}', post_h1(p),
                     bi(html.escape(p["dek_es"]), html.escape(p["dek_en"])), f'<p class="label post-meta">{meta}</p>').replace('class="page-hero"', 'class="page-hero post-hero"', 1) + f'''

<section class="section post">
  <div class="wrap post-grid">
    <article class="prose">
      {post_figure(p)}
      <div class="es" lang="es">
{md(p["es"])}{sim_more(p, "es")}
<p>¿Quieres llevarlo a tu entorno o adaptarlo a tu caso? <a href="../about.html#contacto">Escríbeme</a> y lo vemos.</p>
      </div>
      <div class="en" lang="en">
{md(p["en"])}{sim_more(p, "en")}
<p>Want to bring it to your environment or adapt it to your case? <a href="../about.html#contacto">Get in touch</a> and we can look at it together.</p>
      </div>
      <div class="news-box">
        <p class="label kicker">Tech Career Lab · newsletter</p>
        <p class="news-box-t">{bi("¿Te ha servido? Cada dos semanas envío una idea práctica para perfiles IT: LinkedIn, proyectos, networking y procesos de selección.", "Found this useful? Every two weeks I send one practical idea for IT professionals: LinkedIn, projects, networking and hiring processes.")}</p>
        <a class="btn" href="../recursos.html">{bi("Apúntate y llévate las 33 ideas", "Sign up and get the 33 ideas")} →</a>
      </div>
      {author_box()}
      {comments_html("blog/" + p["repo"])}
    </article>
    <aside class="post-aside">
      {aside_cta(p)}
      {next_links(p)}
      {share_html(p)}
    </aside>
  </div>
  {related_for_post(p["repo"])}
  <div class="wrap post-nav">
    {nav_link(prev, "Anterior", "Previous", "prev")}
    {nav_link(nxt, "Siguiente", "Next", "next")}
  </div>
</section>'''
    sizes[f"blog/{p['repo']}.html"] = write(f"blog/{p['repo']}.html", layout(R="../", path=f"blog/{p['repo']}.html", active="blog",
        title_en=p.get("seo_title_en") or f'{p["title_en"]} · Iñigo González',
        title_es=p.get("seo_title_es") or f'{p["title_es"]} · Iñigo González',
        desc=p.get("seo_desc") or p["dek_en"], desc_es=p.get("seo_desc_es") or desc_cut(p["dek_es"]), body=body, og_type="article", og_image=OG[p["repo"]],
        ld=lambda l, p=p, c=c: [{"@type": "BlogPosting", "headline": pick(l, p["title_es"], p["title_en"]), "alternativeHeadline": pick(l, p["title_en"], p["title_es"]),
             "description": pick(l, p["dek_es"], p["dek_en"]),
             "datePublished": p["date"], "dateModified": p.get("updated") or p["date"], "inLanguage": l, "image": SITE_URL + OG[p["repo"]],
             "url": lurl(f'blog/{p["repo"]}.html', l), "mainEntityOfPage": lurl(f'blog/{p["repo"]}.html', l),
             "author": PERSON_REF, "publisher": PERSON_REF, "isPartOf": {"@id": lurl("blog/", l) + "#blog"},
             "articleSection": pick(l, c[0], c[1])},
            crumbs((HOME, ""), ("Blog", "blog/"), ((p["title_es"], p["title_en"]), f'blog/{p["repo"]}.html'), lang=l)]))

# about
from guides import GUIDES as _GALL
FEATURED = ["22-dex-experience-score", "19-ad-infra-health-check", "20-entra-sso-app-audit", "39-vulnerability-remediation-sla"]
_LAST = max(p["date"] for p in POSTS)
_NOW_ES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"][int(_LAST[5:7]) - 1] + " " + _LAST[:4]
_NOW_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"][int(_LAST[5:7]) - 1] + " " + _LAST[:4]

def _featured():
    """The four latest projects, so the list never goes stale."""
    latest = [p for p in POSTS_SORTED if str(p["n"]).isdigit()][:4]
    return " · ".join(f'<a href="blog/{p["repo"]}.html">{bi(html.escape(p["title_es"]), html.escape(p["title_en"]))}</a>' for p in latest)
now = f'''<section class="section">
  <div class="wrap now-grid">
    <div class="reveal">
      <p class="label kicker">{bi(f"Ahora · {_NOW_ES}", f"Now · {_NOW_EN}")}</p>
      <h2 class="h2 sm">{bi("En qué estoy.", "What I'm up to.")}</h2>
    </div>
    <dl class="spec reveal">
      <div class="spec-row"><dt class="label">{bi("Trabajo", "Work")}</dt><dd>{bi("Operaciones IT, Modern Workplace e infraestructura en Madrid, en inglés cada día con equipos de varios países.", "IT operations, Modern Workplace and infrastructure in Madrid, in English every day with teams in several countries.")}</dd></div>
      <div class="spec-row"><dt class="label">{bi("Simulador", "Simulator")}</dt><dd><a href="https://sysadmindesksbyigg.pages.dev/" target="_blank" rel="noopener noreferrer">SysAdmin Desks ↗</a>{bi(": práctica gratuita de soporte IT con tickets, SLA y nota de trabajo.", ": free IT support practice with tickets, SLA and work notes.")}</dd></div>
{_LAB_ROW}      <div class="spec-row"><dt class="label">{bi("Proyectos", "Projects")}</dt><dd><a href="blog/">{bi(f"{N_TOOLS} proyectos en GitHub", f"{N_TOOLS} projects on GitHub")}</a>{bi(", cada uno con su artículo.", ", each with its own story.")}</dd></div>
      <div class="spec-row"><dt class="label">{bi("Destacados", "Featured")}</dt><dd>{_featured()}</dd></div>
      <div class="spec-row"><dt class="label">{bi("Guías", "Guides")}</dt><dd><a href="guias.html">{bi(f"{len(_GALL)} guías paso a paso", f"{len(_GALL)} step-by-step guides")}</a>{bi(", por nivel y por sector.", ", by level and by sector.")}</dd></div>
      <div class="spec-row"><dt class="label">Newsletter</dt><dd><a href="recursos.html">Tech Career Lab</a>{bi(": una idea práctica cada dos semanas.", ": one practical idea every two weeks.")}</dd></div>
    </dl>
  </div>
</section>'''
about_body = SEC["about"].replace('class="section dark" id="sobre-mi"', 'class="section dark about-top" id="sobre-mi"') \
    .replace('<h2 class="h2 sm">Iñigo González.</h2>', '<h1 class="h2 sm">Iñigo González García<br>' + bi("IT Site Leader en Madrid", "IT Site Leader in Madrid") + '</h1>') \
    + "\n\n" + now + "\n\n" + SEC["map"].replace("{{MAP}}", MAP) + "\n\n" + SEC["contact"].replace("{{FORM_ACTION}}", FORM).replace("{{CAPTCHA}}", CAPTCHA).replace("{{CAPTCHA_JS}}", CAPTCHA_JS)
sizes["about.html"] = write("about.html", layout(R="", path="about.html", active="about",
    title_en="About · Iñigo González García, IT Site Leader in Madrid", title_es="Sobre mí · Iñigo González García, IT Site Leader en Madrid",
    desc="Iñigo González García, IT Site Leader in Madrid: 11+ years in IT operations, Modern Workplace and infrastructure. Background, current work and contact.",
    desc_es="Iñigo González García, IT Site Leader en Madrid: más de 11 años en operaciones IT, Modern Workplace e infraestructura. Trayectoria, trabajo actual y contacto.", body=about_body,
    ld=lambda l: [{"@type": "ProfilePage", "url": lurl("about.html", l), "inLanguage": l, "mainEntity": PERSON}, crumbs((HOME, ""), (("Sobre mí", "About"), "about.html"), lang=l)]))

# store (IGG-ICS · IT · Tech Career, Lab & Strategy): service catalogue, no prices or checkout yet
BOOK = CONF.get("booking_url", "")  # Calendly: only sent by email for follow-up sessions, not shown on the site
RESERVA = "about.html?reserva=1#reservar"
book_btn = f'<a class="btn" href="{RESERVA}">{bi("Reserva la sesión inicial", "Book the initial session")} →</a>'
book_link = lambda es, en: f'<a class="arrow-link" href="about.html#contacto">{bi(es, en)} →</a>'
session_link = lambda es, en: f'<a class="arrow-link" href="{RESERVA}">{bi(es, en)} →</a>'

PROBLEMS = [
    ("Tu CV no pasa el primer filtro", "Your CV doesn't get past the first filter",
     "Los ATS y los reclutadores deciden en segundos. Si tu CV no explica tu stack y tus resultados, ni llega a un técnico.",
     "ATS software and recruiters decide in seconds. If your CV doesn't explain your stack and your results, it never reaches an engineer."),
    ("Tu LinkedIn no te trae oportunidades", "LinkedIn isn't bringing you opportunities",
     "Un perfil genérico no aparece en las búsquedas de los reclutadores tech, y nadie te escribe.",
     "A generic profile doesn't show up in tech recruiters' searches, so nobody gets in touch."),
    ("Envías candidaturas y no pasa nada", "You apply and nothing happens",
     "Sin una estrategia, sin networking y sin el mercado oculto, todo depende de las ofertas publicadas y de la suerte.",
     "Without a strategy, networking or the hidden job market, everything depends on advertised roles and luck."),
]
problem_cards = "\n".join(
    f'      <div class="etm-item reveal"><p class="label muted">{i:02d}</p><h3>{bi(es, en)}</h3><p>{bi(des, den)}</p></div>'
    for i, (es, en, des, den) in enumerate(PROBLEMS, 1))

SERVICES = [
    {"id": "revision", "tag": ("Para empezar", "To get started"),
     "name": ("Revisión exprés · CV + LinkedIn IT", "Express review · CV + LinkedIn for IT"),
     "fmt": ("Por escrito, sin llamada · entrega en 5 días laborables", "Written, no call · delivered in 5 working days"),
     "items": [("Revisión de tu CV pensando en los filtros ATS y en reclutadores de IT", "A review of your CV with ATS filters and IT recruiters in mind"),
               ("Revisión de tu perfil de LinkedIn: titular, extracto, experiencia y aptitudes", "A review of your LinkedIn profile: headline, about, experience and skills"),
               ("Informe con los cambios ordenados por prioridad", "A report with the changes in order of priority"),
               ("Una ronda de dudas por email", "One round of questions by email")],
     "for": ("Si tienes poco tiempo y quieres un CV y un perfil que funcionen ya.", "If you're short on time and want a CV and a profile that work now.")},
    {"id": "diagnostico", "tag": ("El más pedido", "Most popular"),
     "name": ("Diagnóstico 360º IT", "IT 360º diagnosis"),
     "fmt": ("Videollamada de 60 min · resumen por escrito en 48 h", "60-min video call · written summary within 48 h"),
     "items": [("Análisis de tu perfil, tu CV, tu LinkedIn y tu objetivo", "A look at your profile, CV, LinkedIn and goal"),
               ("Hacia dónde ir: operaciones, cloud, ciberseguridad, gestión…", "Where to go next: operations, cloud, security, management…"),
               ("Qué pide hoy el mercado para ese paso", "What the market asks for that step today"),
               ("Plan de acción de 30 días por escrito", "A written 30-day action plan")],
     "for": ("Si no tienes claro el siguiente paso o llevas tiempo sin respuestas.", "If your next step isn't clear or you've had no replies for a while.")},
    {"id": "plan", "tag": ("Más completo", "Most complete"),
     "name": ("Plan Acción IT · 4 semanas", "IT Action Plan · 4 weeks"),
     "fmt": ("4 videollamadas de 45 min · dudas por email", "4 × 45-min video calls · questions by email"),
     "items": [("El Diagnóstico 360º IT", "The IT 360º diagnosis"),
               ("La Revisión exprés de CV + LinkedIn completa", "The full CV + LinkedIn express review"),
               ("Estrategia de búsqueda, networking y mercado oculto", "Job search strategy, networking and the hidden job market"),
               ("Preparación de entrevistas con una simulación, en español o en inglés", "Interview preparation with a mock interview, in Spanish or English")],
     "for": ("Si buscas activamente y quieres hacerlo con método y acompañamiento.", "If you're actively looking and want a method and someone alongside you.")},
]
def svc_card(s):
    lis = "".join(f"<li>{bi(es, en)}</li>" for es, en in s["items"])
    return f'''      <article class="svc reveal" id="{s["id"]}">
        <p class="label svc-tag">{bi(*s["tag"])}</p>
        <h3>{bi(*s["name"])}</h3>
        <p class="label muted svc-fmt">{bi(*s["fmt"])}</p>
        <ul>{lis}</ul>
        <p class="svc-for">{bi(*s["for"])}</p>
        <div class="svc-foot">
          <span class="label svc-price">{bi("Precio: a consultar", "Price: on request")}</span>
          {book_link("Pregunta por este servicio", "Ask about this service")}
        </div>
      </article>'''
svc_cards = "\n".join(svc_card(s) for s in SERVICES)

ETM_AREAS = [
    ("Estrategia profesional", "Career strategy",
     "Dónde estás y hacia dónde ir (operaciones, cloud, ciberseguridad, gestión…) y qué pasos tienen sentido con el mercado actual y la IA.",
     "Where you are and where to go next (operations, cloud, security, management…) and which steps make sense in today's market and with AI."),
    ("LinkedIn y visibilidad", "LinkedIn and visibility",
     "Un perfil que explica tu stack y tus resultados, y contenido técnico que hace que te encuentren.",
     "A profile that explains your stack and your results, and technical content that gets you found."),
    ("Marca personal", "Personal brand",
     "Demostrar con proyectos y no solo con el CV: GitHub, portfolio y aprender en público.",
     "Show it with projects, not just a CV: GitHub, a portfolio and learning in public."),
    ("Networking y mercado oculto", "Networking and the hidden job market",
     "Cómo llegar a hiring managers, reclutadores tech y equipos antes de que la oferta se publique.",
     "How to reach hiring managers, tech recruiters and teams before the role is advertised."),
    ("CV, entrevistas y procesos", "CV, interviews and hiring processes",
     "Un CV que pasa los ATS y convence a un técnico, y entrevistas técnicas y de comportamiento, en español e inglés.",
     "A CV that gets through the ATS and convinces an engineer, plus technical and behavioural interviews, in Spanish and English."),
    ("Posicionamiento a largo plazo", "Long-term positioning",
     "Un plan para seguir creciendo en tu especialidad y generar oportunidades, también en remoto o en otros países.",
     "A plan to keep growing in your field and creating opportunities, including remote roles and other countries."),
]
etm_cards = "\n".join(
    f'      <div class="etm-item reveal"><p class="label muted">{i:02d}</p><h3>{bi(es, en)}</h3><p>{bi(des, den)}</p></div>'
    for i, (es, en, des, den) in enumerate(ETM_AREAS, 1))

STEPS = [
    ("Empieza gratis", "Start for free", "Apúntate a la newsletter y llévate las <a href='recursos.html'>33 ideas</a> para que te encuentren si trabajas en IT.", "Join the newsletter and get the <a href='recursos.html'>33 ideas</a> to get found if you work in IT."),
    ("Reserva la sesión inicial", "Book the initial session", "En el <a href='about.html?reserva=1#reservar'>formulario de contacto</a> marcas la sesión inicial (30 min) y eliges una hora de lunes a viernes, de 10:30 a 18:00 (hora de Madrid).", "In the <a href='about.html?reserva=1#reservar'>contact form</a>, tick the initial session (30 min) and pick a time, Monday to Friday, 10:30 to 18:00 (Madrid time)."),
    ("Pago y confirmación", "Payment and confirmation", "Te envío por email el precio y el enlace de pago. Al recibir el pago te confirmo la cita y te mando el enlace de la videollamada.", "I email you the price and the payment link. Once payment arrives, I confirm the appointment and send you the video call link."),
    ("Sesión y siguientes pasos", "Session and next steps", "30 minutos sobre tu situación y tu objetivo, con siguientes pasos concretos. Si quieres seguir, te paso el enlace para reservar más sesiones.", "30 minutes on where you are and your goal, with concrete next steps. If you want to continue, I'll send you the link to book more sessions."),
]
steps_html = "\n".join(
    f'      <div class="spec-row"><dt class="label">{i:02d} · {bi(es, en)}</dt><dd>{bi(des, den)}</dd></div>'
    for i, (es, en, des, den) in enumerate(STEPS, 1))

FAQ = [
    ("¿Cuánto cuesta la sesión inicial?", "How much is the initial session?",
     "Cuando la reservas, te escribo por email con el precio, impuestos incluidos, antes de que pagues nada. No tienes que contratar nada después.",
     "When you book, I email you the price, taxes included, before you pay anything. You don't have to buy anything afterwards."),
    ("¿Cómo se paga?", "How do I pay?",
     "Por adelantado, con un enlace de pago seguro que te envío por email cuando reservas. Puedes pagar con tarjeta. Yo no veo los datos de tu tarjeta.",
     "In advance, through a secure payment link I email you when you book. You can pay by card. I never see your card details."),
    ("¿Y el resto de servicios?", "What about the other services?",
     "Los abriré más adelante. Si te interesa alguno, lo hablamos en la sesión inicial.",
     "They will open later. If one interests you, we can talk about it in the initial session."),
    ("¿Para quién es?", "Who is it for?",
     "Para perfiles IT: soporte, sistemas, operaciones, workplace, infraestructura, cloud, ciberseguridad o gestión de equipos y servicios, desde junior hasta senior.",
     "For IT professionals: support, systems, operations, workplace, infrastructure, cloud, security or team and service management, from junior to senior."),
    ("¿Es online? ¿En qué idioma?", "Is it online? In which language?",
     "Todo es online, por videollamada o por escrito, en español o en inglés.",
     "Everything is online, by video call or in writing, in Spanish or English."),
    ("¿Me garantizas un trabajo?", "Can you guarantee me a job?",
     "No. Nadie puede garantizarlo. Trabajamos todo lo que depende de ti para que lleguen más y mejores oportunidades.",
     "No. Nobody can. We work on everything that depends on you, so that more and better opportunities come your way."),
    ("¿Qué pasa con mi CV y lo que te cuente?", "What happens to my CV and what I tell you?",
     "Es confidencial y solo lo uso para prestarte el servicio. Más detalles en la política de privacidad.",
     "It's confidential and I only use it to provide the service. More details in the privacy policy."),
]
faq_html = "\n".join(
    f'      <details class="faq-item"><summary>{bi(q_es, q_en)}</summary><p>{bi(a_es, a_en)}</p></details>'
    for q_es, q_en, a_es, a_en in FAQ)

store_body = page_hero(bi("Servicios", "Services") + " · IGG-ICS · IT · Tech Career, Lab &amp; Strategy",
    bi("Tu carrera en IT,<br>con estrategia.", "Your IT career,<br>with a strategy."),
    bi("Servicios de estrategia profesional para perfiles IT y tecnológicos: te ayudo a generar oportunidades con visibilidad, posicionamiento y networking, y no solo enviando currículums.",
       "Career strategy services for IT and tech professionals: I help you create opportunities through visibility, positioning and networking, not just by sending CVs."),
    f'''<div class="hero-ctas u-mt34">
      <a class="btn" href="#servicios">{bi("Ver servicios", "See services")} ↓</a>
      {session_link("Sesión inicial · 30 min", "Initial session · 30 min")}
    </div>''') + f'''

<section class="section">
  <div class="wrap">
    <div class="numbers-head reveal">
      <div>
        <p class="label kicker">{bi("¿Te suena?", "Sound familiar?")}</p>
        <h2 class="h2 sm">{bi("Lo que frena a muchos perfiles IT.", "What holds many IT professionals back.")}</h2>
      </div>
    </div>
    <div class="etm-grid">
{problem_cards}
    </div>
  </div>
</section>

<section class="section u-paper2" id="servicios">
  <div class="wrap">
    <div class="numbers-head reveal">
      <div>
        <p class="label kicker">{bi("Servicios", "Services")}</p>
        <h2 class="h2 sm">{bi("Elige por dónde empezar.", "Choose where to start.")}</h2>
      </div>
    </div>
    <p class="notice reveal">{bi("Estos servicios se contratarán más adelante. Para empezar, <a href='recursos.html'>llévate las 33 ideas gratis</a> o <a href='about.html?reserva=1#reservar'>reserva la sesión inicial</a> (30 min).",
                                 "These services will open for booking later. To start, <a href='recursos.html'>get the 33 ideas for free</a> or <a href='about.html?reserva=1#reservar'>book the initial session</a> (30 min).")}</p>
    <div class="svc-grid">
{svc_cards}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="numbers-head reveal">
      <div>
        <p class="label kicker">{bi("Qué trabajamos", "What we work on")}</p>
        <h2 class="h2 sm">{bi("Más que buscar empleo.", "More than a job search.")}</h2>
      </div>
    </div>
    <div class="etm-grid">
{etm_cards}
    </div>
  </div>
</section>

<section class="section u-paper2">
  <div class="wrap now-grid">
    <div class="reveal">
      <p class="label kicker">{bi("Cómo funciona", "How it works")}</p>
      <h2 class="h2 sm">{bi("Paso a paso.", "Step by step.")}</h2>
    </div>
    <dl class="spec etm-spec reveal">
{steps_html}
    </dl>
  </div>
</section>

<section class="section">
  <div class="wrap welcome reveal">
    <div>
      <p class="label kicker">{bi("Próximamente", "Coming soon")}</p>
      <h2 class="h2 sm">{bi("Taller en grupo.", "Group workshop.")}</h2>
    </div>
    <div>
      <p class="lede">{bi("Un taller corto y práctico para perfiles IT, en directo y en grupo reducido. Si te apuntas a la newsletter <em>Tech Career Lab</em>, serás de los primeros en saber la fecha.",
                          "A short, hands-on workshop for IT professionals, live and in a small group. Join the <em>Tech Career Lab</em> newsletter and you'll be among the first to hear the date.")}</p>
      <a class="arrow-link" href="recursos.html">{bi("Apúntate y te aviso", "Sign up and I'll let you know")} →</a>
    </div>
  </div>
</section>

<section class="section u-paper2">
  <div class="wrap now-grid">
    <div class="reveal">
      <p class="label kicker">FAQ</p>
      <h2 class="h2 sm">{bi("Preguntas frecuentes.", "Questions.")}</h2>
    </div>
    <div class="faq reveal">
{faq_html}
    </div>
  </div>
</section>

<section class="section dark cta-band">
  <div class="wrap welcome reveal">
    <div>
      <p class="label kicker">IGG-ICS</p>
      <h2 class="h2 sm">{bi("¿Hablamos?", "Shall we talk?")}</h2>
    </div>
    <div>
      <p class="lede">{bi("Más que buscar empleo, trabajamos en construir carreras profesionales en IT con estrategia.", "More than looking for a job, we build IT careers with a strategy.")}</p>
      {book_btn}
      <p class="muted small u-mt22">{bi("Ningún servicio puede garantizar una oferta de trabajo. Lo que sí trabajamos es todo lo que depende de ti para que lleguen más y mejores oportunidades. Consulta las <a href='condiciones.html'>condiciones</a>.", "No service can guarantee a job offer. What we do work on is everything that depends on you, so that more and better opportunities come your way. See the <a href='condiciones.html'>terms</a>.")}</p>
    </div>
  </div>
</section>'''
sizes["store.html"] = write("store.html", layout(R="", path="store.html", active="store",
    title_en="Services · IGG-ICS IT career services · Iñigo González", title_es="Servicios IGG-ICS para perfiles IT · Iñigo González",
    desc="IGG-ICS career services for IT professionals: CV and LinkedIn review, IT 360º diagnosis and a 4-week action plan. Online, in Spanish or English.",
    desc_es="Servicios IGG-ICS para perfiles IT: revisión de CV y LinkedIn, Diagnóstico 360º IT y un plan de acción de 4 semanas. Online, en español o en inglés.", body=store_body,
    ld=lambda l: [crumbs((HOME, ""), (("Servicios", "Services"), "store.html"), lang=l)]))

# old advisory URL: keep it working (newsletters link to it) and send visitors to the store
sizes["asesoria.html"] = write("asesoria.html", '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<!--SEC-->
<title>IGG-ICS · Servicios · Iñigo González</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="https://inigogonzalezgarcia.github.io/store.html">
<meta http-equiv="refresh" content="0; url=store.html">
<script src="assets/redirect.js"></script>
</head>
<body>
<p><a href="store.html">IGG-ICS → Servicios</a></p>
</body>
</html>
'''.replace("<!--SEC-->", SEC_HEAD))

# resources: lead magnet "33 ideas" + newsletter signup (Formspree for now; full text goes by email, not on the site)
RES_BLOCKS = [
    ("Tu perfil de LinkedIn", "Your LinkedIn profile", 7),
    ("Contenido y visibilidad", "Content and visibility", 5),
    ("Demuéstralo con proyectos", "Show it with projects", 6),
    ("Networking y mercado oculto", "Networking and the hidden job market", 5),
    ("CV, entrevistas y procesos", "CV, interviews and hiring processes", 6),
    ("A largo plazo", "The long game", 4),
]
res_cards = "\n".join(
    f'      <div class="etm-item reveal"><p class="label muted">{n} {bi("ideas", "ideas")}</p><h3>{bi(es, en)}</h3></div>'
    for es, en, n in RES_BLOCKS)
NEWS_ACTION = CONF.get("brevo_form") or FORM
news_form = f'''<form class="reveal" id="newsForm" action="{NEWS_ACTION}" method="POST" novalidate data-kind="news" data-provider="{'brevo' if CONF.get('brevo_form') else 'formspree'}">
      <div class="field"><label class="label" for="n-name">{bi("Nombre", "Name")}</label><input id="n-name" name="NOMBRE" autocomplete="given-name" required></div>
      <div class="field"><label class="label" for="n-email">Email</label><input id="n-email" name="EMAIL" type="email" autocomplete="email" required></div>
      <label class="check"><input type="checkbox" id="n-consent" required> <span>{bi("Quiero recibir las 33 ideas y la newsletter <em>Tech Career Lab</em> (cada dos semanas) con consejos para perfiles IT. Puedo darme de baja cuando quiera.", "I want to receive the 33 ideas and the <em>Tech Career Lab</em> newsletter (every two weeks) with tips for IT professionals. I can unsubscribe at any time.")}</span></label>
      <input class="hp" type="text" name="email_address_check" value="" tabindex="-1" autocomplete="off" aria-hidden="true">
      {CAPTCHA}
      <div><button class="btn" type="submit">{bi("Quiero mis 33 ideas", "Send me the 33 ideas")} ↗</button></div>
      <p class="form-status" id="newsStatus" role="status"></p>
      <p class="privacy">{bi("Te enviaré un email para confirmar tu suscripción (doble confirmación). La newsletter se gestiona con Brevo y solo uso tus datos para enviarte las ideas y la newsletter. Más información en la <a href='privacidad.html'>política de privacidad</a>.", "I'll email you to confirm your subscription (double opt-in). The newsletter runs on Brevo and I only use your details to send you the ideas and the newsletter. More in the <a href='privacidad.html'>privacy policy</a>.")}</p>
    </form>'''
# links from the resources page to the work it talks about (projects, practice, guides)
res_related = related_html([
    ("blog/", "Blog", "Blog", f"{N_TOOLS} proyectos en GitHub, cada uno con su artículo", f"{N_TOOLS} projects on GitHub, each with its story"),
    ("blog/sysadmindesksbyigg.html", "Blog · SD", "Blog · SD", "SysAdmin Desks: practica tickets de soporte IT gratis", "SysAdmin Desks: practise IT support tickets for free"),
    ("guias.html", "Guías", "Guides", "Guías IT paso a paso, de primera línea a infraestructura", "Step-by-step IT guides, from first line to infrastructure"),
    ("guias/git-scripts-del-equipo-bajo-control-de-versiones.html", "Guía", "Guide", "Git: poner los scripts del equipo bajo control de versiones", "Git: putting the team's scripts under version control"),
])
resources_body = page_hero(bi("Recursos gratuitos · Tech Career Lab", "Free resources · Tech Career Lab"),
    bi("33 ideas para que te encuentren<br>si trabajas en IT.", "33 ideas to get found<br>if you work in IT."),
    bi("Si buscas trabajo en IT o quieres empezar a construir tu marca profesional, estas 33 ideas te ayudan a ganar visibilidad, demostrar lo que sabes hacer y que más empresas te tengan en su radar.",
       "If you are looking for an IT job or want to start building your professional brand, these 33 ideas help you get seen, show what you can do and get on more companies' radar.")) + f'''

<section class="section">
  <div class="wrap contact">
    <div class="reveal">
      <p class="label kicker">{bi("Te las envío por email", "Delivered by email")}</p>
      <h2 class="h2 sm">{bi("Recíbelas gratis.", "Get them free.")}</h2>
      <p class="lede muted">{bi("Déjame tu nombre y tu email y te mando las 33 ideas, con enlaces a ejemplos reales en esta web. Después recibirás la newsletter <em>Tech Career Lab</em>: LinkedIn, proyectos, networking y procesos de selección para perfiles IT.",
                                "Leave your name and email and I'll send you the 33 ideas, with links to real examples on this site. After that you'll get the <em>Tech Career Lab</em> newsletter: LinkedIn, projects, networking and hiring processes for IT professionals.")}</p>
    </div>
    {news_form}
  </div>
</section>

<section class="section u-paper2">
  <div class="wrap">
    <p class="label kicker">{bi("Qué incluye", "What's inside")}</p>
    <div class="etm-grid">
{res_cards}
    </div>
  </div>
</section>
{res_related}

<section class="section dark cta-band">
  <div class="wrap welcome reveal">
    <div>
      <p class="label kicker">IGG-ICS</p>
      <h2 class="h2 sm">{bi("¿Quieres ir más rápido?", "Want to move faster?")}</h2>
    </div>
    <div>
      <p class="lede">{bi("Si prefieres trabajarlo conmigo, paso a paso y con un plan a tu medida, échale un vistazo a los servicios.", "If you'd rather work on it with me, step by step and with a plan built for you, take a look at the services.")}</p>
      <a class="btn" href="store.html">{bi("Ver los servicios", "See the services")} →</a>
    </div>
  </div>
</section>
{CAPTCHA_JS}'''
sizes["recursos.html"] = write("recursos.html", layout(R="", path="recursos.html", active="resources", og_image="assets/og/recursos.png",
    title_en="33 ideas to get found on LinkedIn in IT · Iñigo González", title_es="33 ideas para que te encuentren en LinkedIn · Iñigo González",
    desc="Free guide: 33 ideas for IT professionals to get found on LinkedIn, show their work on GitHub, network and get hired. Plus the Tech Career Lab newsletter.",
    desc_es="Guía gratuita: 33 ideas para que te encuentren en LinkedIn si trabajas en IT, enseñar tu trabajo en GitHub y hacer networking. Y la newsletter Tech Career Lab.", body=resources_body,
    ld=lambda l: [crumbs((HOME, ""), (("Recursos", "Resources"), "recursos.html"), lang=l)]))

# links: grouped, each with one line saying what is behind it; counts come from the content itself
from guides import GUIDES as _GL, LEVELS as _LVL
_nsec = sum(1 for k in _LVL if k.startswith("sector-")); _nlvl = sum(1 for k in _LVL if k.startswith("nivel-"))
LINK_GROUPS = [
    (bi("Aprende y practica", "Learn and practise"), [
        ("https://sysadmindesksbyigg.pages.dev/", "SysAdmin Desks", bi("Simulador gratuito de soporte IT: tickets, SLA y nota de trabajo.", "Free IT support simulator: tickets, SLA and work notes."), "ext"),
        *([("https://fx-trading-lab.pages.dev/", "Lab de Inversión", bi("Laboratorio educativo: aprende a comprobar una idea de inversión con ocho años de datos reales.", "Educational lab: learn to check an investment idea with eight years of real data."), "ext")] if SHOW_SIDE_PROJECTS else []),
        *([("https://emss-studio.pages.dev/", "EMSS", bi("Estudio de sesiones: sube tu música y EMSS completa y mezcla tu set de màkina, hardcore, hardstyle, hard techno o techno.", "Session studio: upload your music and EMSS completes and mixes your makina, hardcore, hardstyle, hard techno or techno set."), "ext")] if SHOW_SIDE_PROJECTS or LINKS_EMSS else []),
        ("guias.html", bi("Guías IT", "IT guides"), bi(f"{len(_GL)} guías paso a paso: {_nlvl} niveles y {_nsec} sectores.", f"{len(_GL)} step-by-step guides: {_nlvl} levels and {_nsec} sectors."), ""),
        ("blog/", "Blog", bi(f"{N_TOOLS} proyectos en GitHub, cada uno con su artículo.", f"{N_TOOLS} projects on GitHub, each with its story."), ""),
    ]),
    (bi("Gratis para tu carrera", "Free for your career"), [
        ("recursos.html", bi("33 ideas para que te encuentren en IT", "33 ideas to get found in IT"), bi("LinkedIn, proyectos, networking y procesos de selección.", "LinkedIn, projects, networking and hiring processes."), ""),
        ("recursos.html", "Tech Career Lab", bi("La newsletter: una idea práctica cada dos semanas.", "The newsletter: one practical idea every two weeks."), ""),
    ]),
    (bi("Trabaja conmigo", "Work with me"), [
        ("store.html", bi("Servicios · IGG-ICS", "Services · IGG-ICS"), bi("Asesoría para perfiles IT, con un plan a tu medida.", "Coaching for IT professionals, with a plan built for you."), ""),
        ("about.html", bi("Sobre mí", "About me"), bi("Quién soy y en qué estoy ahora.", "Who I am and what I'm working on now."), ""),
        ("journey.html", bi("El viaje", "The journey"), bi("Once años en cinco etapas, y con qué trabajo.", "Eleven years in five stages, and what I work with."), ""),
    ]),
    (bi("Contacto y redes", "Contact and profiles"), [
        ("about.html#contacto", bi("Formulario de contacto", "Contact form"), bi("Escríbeme directamente desde la web.", "Write to me directly from the site."), ""),
        (LINKEDIN, "LinkedIn", bi("Publicaciones y experiencia.", "Posts and experience."), "me"),
        (GITHUB, "GitHub", bi("El código de los proyectos.", "The code behind the projects."), "me"),
    ]),
]
def _link(h, t, d, x):
    tgt = (' target="_blank" rel="me noopener noreferrer"' if x == "me" else ' target="_blank" rel="noopener noreferrer"') if x else ""
    return (f'      <a class="link-btn reveal" href="{h}"{tgt}><span class="link-txt"><span class="link-t">{t}</span>'
            f'<span class="link-d">{d}</span></span><span aria-hidden="true">{"↗" if x else "→"}</span></a>')
links_html = "\n".join(f'    <div class="links-group">\n      <p class="label kicker">{g}</p>\n' + "\n".join(_link(*l) for l in items) + "\n    </div>"
                       for g, items in LINK_GROUPS)
links_body = page_hero("Links", bi("Todo, en un sitio.", "Everything, in one place."), bi("Practica, aprende, o escríbeme: elige por dónde empezar.", "Practise, learn or get in touch: pick where to start.")) + f'''

<section class="section links-section">
  <div class="wrap links-list">
{links_html}
  </div>
</section>'''
sizes["links.html"] = write("links.html", layout(R="", path="links.html", active="links",
    title_en="Links · Iñigo González", title_es="Links · Iñigo González",
    desc="Everything in one place: SysAdmin Desks, IT guides, blog, free resources, services, LinkedIn, GitHub and contact for Iñigo González.",
    desc_es="Todo en un sitio: SysAdmin Desks, guías IT, blog, recursos gratuitos, servicios, LinkedIn, GitHub y contacto de Iñigo González.", body=links_body,
    ld=lambda l: [crumbs((HOME, ""), ("Links", "links.html"), lang=l)]))

# guides
GUIDE_LINKS = [
    ("error-codes.html", "Consulta rápida", "Quick lookup", "Códigos de error y eventos", "Error codes and event IDs",
     "Pega un código como 0x80070643 o un evento como el 4740: qué significa, por dónde empezar y la guía que lo resuelve.",
     "Paste a code such as 0x80070643 or an event such as 4740: what it means, where to start and the guide that solves it."),
    ("https://sysadmindesksbyigg.pages.dev/", "Práctica", "Practice", "SysAdmin Desks", "SysAdmin Desks",
     "Practica 193 tickets de soporte en una consola simulada: de Active Directory y Microsoft 365 a VPN, Veeam, Citrix, Linux, SQL Server, redes Cisco y FortiGate y RMA. Cada puesto enlaza con su guía. Gratis, con tu propia cuenta.",
     "Practise 193 support tickets in a simulated console: from Active Directory and Microsoft 365 to VPN, Veeam, Citrix, Linux, SQL Server, Cisco and FortiGate networking and RMA. Each desk links to its guide. Free, with your own account."),
    ("recursos.html", "Gratis", "Free", "33 ideas + newsletter", "33 ideas + newsletter",
     "Apúntate a <em>Tech Career Lab</em> y recibe las 33 ideas para que te encuentren si trabajas en IT. Te aviso cuando salgan las primeras guías.",
     "Join <em>Tech Career Lab</em> and get the 33 ideas to get found if you work in IT. I'll let you know when the first guides are out."),
    ("about.html?reserva=1#reservar", "30 min", "30 min", "Sesión inicial", "Initial session",
     "¿Tienes una duda concreta sobre tu carrera en IT? Reserva una videollamada de 30 minutos y sales con siguientes pasos claros.",
     "Got a specific question about your IT career? Book a 30-minute video call and leave with clear next steps."),
    ("blog/", "Blog", "Blog", "Labs y herramientas", "Labs & tools",
     "Mientras tanto, en el blog cuento cómo construí cada herramienta: Intune, Jamf Pro, Active Directory, Entra ID, MECM y más.",
     "In the meantime, the blog explains how I built each tool: Intune, Jamf Pro, Active Directory, Entra ID, MECM and more."),
    ("https://github.com/inigogonzalezgarcia", "GitHub", "GitHub", "El código de los proyectos", "The project code",
     "Scripts y herramientas con datos ficticios que puedes probar y adaptar a tu entorno.",
     "Scripts and tools with fictional data that you can try and adapt to your environment."),
]
# Guides index: topics grouped by level, from basic to advanced (only tools used at work). Alphabetical inside each level.
GUIDE_LEVELS = [
    ("Nivel 1", "Level 1", "Primeros pasos", "First steps",
     "Lo que necesitas para empezar en soporte: el puesto, el usuario y sus herramientas.",
     "What you need to start in support: the device, the user and their tools.",
     [("Active Directory: usuarios y grupos", "Active Directory: users and groups"), ("Android", "Android"),
      ("BitLocker", "BitLocker"), ("Cisco AnyConnect (VPN)", "Cisco AnyConnect (VPN)"),
      ("Impresoras y periféricos", "Printers and peripherals"), ("iPhone y iPad", "iPhone and iPad"),
      ("Jira Service Management: tickets", "Jira Service Management: tickets"), ("Microsoft 365 y licencias", "Microsoft 365 and licences"),
      ("Microsoft Teams", "Microsoft Teams"), ("Outlook y Exchange Online", "Outlook and Exchange Online"),
      ("Windows 10 y 11", "Windows 10 and 11")]),
    ("Nivel 2", "Level 2", "Base sólida", "Solid foundations",
     "Servidores, despliegue de aplicaciones y los primeros scripts.",
     "Servers, app deployment and your first scripts.",
     [("Azure AD Connect", "Azure AD Connect"), ("Bash", "Bash"), ("Citrix VDI", "Citrix VDI"), ("Confluence", "Confluence"),
      ("Git", "Git"), ("Jamf Pro", "Jamf Pro"), ("MECM / SCCM: aplicaciones y parches", "MECM / SCCM: apps and patches"),
      ("Microsoft Teams Rooms", "Microsoft Teams Rooms"), ("PDQ y MDT", "PDQ and MDT"), ("PowerShell", "PowerShell"),
      ("Red Hat Enterprise Linux", "Red Hat Enterprise Linux"), ("SharePoint", "SharePoint"), ("Ubuntu", "Ubuntu"),
      ("Veeam Backup", "Veeam Backup"), ("VMware Horizon", "VMware Horizon"), ("Windows Server", "Windows Server")]),
    ("Nivel 3", "Level 3", "Avanzado", "Advanced",
     "Gestión moderna del puesto, identidad, virtualización y automatización.",
     "Modern device management, identity, virtualisation and automation.",
     [("Ansible", "Ansible"), ("Docker", "Docker"), ("Elasticsearch, Logstash y Kibana", "Elasticsearch, Logstash and Kibana"),
      ("Entra ID: Conditional Access", "Entra ID: Conditional Access"), ("Entra ID: SSO, SAML y App Registrations", "Entra ID: SSO, SAML and App Registrations"),
      ("Grafana", "Grafana"), ("Hyper-V", "Hyper-V"), ("Intune: Windows, macOS, iOS y Android", "Intune: Windows, macOS, iOS and Android"),
      ("Intune EPM", "Intune EPM"), ("Jenkins (CI/CD)", "Jenkins (CI/CD)"), ("Linux integrado con Active Directory", "Linux joined to Active Directory"),
      ("Microsoft Graph", "Microsoft Graph"), ("NDES y Cloud PKI", "NDES and Cloud PKI"), ("PostgreSQL, MySQL y SQL Server", "PostgreSQL, MySQL and SQL Server"),
      ("SolarWinds", "SolarWinds"), ("Ubuntu Landscape", "Ubuntu Landscape"), ("VMware vSphere y vCenter", "VMware vSphere and vCenter")]),
    ("Nivel 4", "Level 4", "Experto", "Expert",
     "Infraestructura híbrida, redes, seguridad y continuidad de negocio.",
     "Hybrid infrastructure, networking, security and business continuity.",
     [("Amazon AWS", "Amazon AWS"), ("Azure Virtual Desktop y Windows 365", "Azure Virtual Desktop and Windows 365"),
      ("Azure Monitor y Log Analytics", "Azure Monitor and Log Analytics"), ("Backup y recuperación ante desastres (DR/BCP)", "Backup and disaster recovery (DR/BCP)"),
      ("Cisco: switches y routers", "Cisco switches and routers"), ("CyberArk", "CyberArk"), ("Fortinet FortiGate", "Fortinet FortiGate"),
      ("ISO 27001, NIS2 y RGPD en IT", "ISO 27001, NIS2 and GDPR in IT"), ("Kubernetes", "Kubernetes"),
      ("Microsoft 365: Global Admin y PIM", "Microsoft 365: Global Admin and PIM"), ("Microsoft Purview", "Microsoft Purview"),
      ("Microsoft Sentinel", "Microsoft Sentinel"), ("Migraciones de tenant Microsoft 365", "Microsoft 365 tenant migrations"),
      ("Nutanix", "Nutanix"), ("Qualys", "Qualys"), ("Red Hat OpenShift", "Red Hat OpenShift"), ("Terraform", "Terraform")]),
]
# Guides from experience: five sectors I have worked in (no company names), titles in "Topic - task" form. Alphabetical inside each list.
GUIDE_SECTORS = [
    ("Sector 1", "Sector 1", "Hostelería y punto de venta", "Hospitality and point of sale",
     "TPV, sistemas de hotel y la puesta en marcha de un establecimiento.",
     "POS, hotel systems and getting a new venue up and running.",
     [("CashDro - Integración con el TPV", "CashDro - Integration with the POS"),
      ("Hotel en pre-apertura - Checklist de IT hasta el día de apertura", "Hotel pre-opening - IT checklist up to opening day"),
      ("ICG y HIOPOS - Puesta en marcha de un TPV", "ICG and HIOPOS - Setting up a POS"),
      ("IPTV en hotel - Diagnóstico de canales y equipos de habitación", "Hotel IPTV - Troubleshooting channels and room devices"),
      ("PMS hotelero - Soporte e interfaces con el TPV", "Hotel PMS - Support and POS interfaces")]),
    ("Sector 2", "Sector 2", "Retail y oficinas corporativas", "Retail and corporate offices",
     "El día a día de IT en oficinas y tiendas: usuarios, licencias, impresión y copias.",
     "Everyday IT in offices and stores: users, licences, printing and backups.",
     [("Alta de usuario - Red, correo y aplicaciones de negocio", "New starter - Network, email and business apps"),
      ("AS400 - Alta y gestión de usuarios", "AS400 - Creating and managing users"),
      ("Backup en cinta - Rotación y comprobación de copias", "Tape backup - Rotation and backup checks"),
      ("Cisco AnyConnect - Resolver problemas de conexión VPN", "Cisco AnyConnect - Fixing VPN connection issues"),
      ("Impresoras de tienda - Instalación y mantenimiento", "Store printers - Installation and maintenance"),
      ("Office 365 - Asignación de licencias con el service desk", "Office 365 - Assigning licences with the service desk"),
      ("Poly - Salas de videoconferencia", "Poly - Video conference rooms")]),
    ("Sector 3", "Sector 3", "Sanidad y plataformas críticas", "Healthcare and critical platforms",
     "Servidores que no pueden parar: rendimiento, actualizaciones y monitorización.",
     "Servers that can't stop: performance, upgrades and monitoring.",
     [("Citrix VDI - Publicar y dar soporte a aplicaciones", "Citrix VDI - Publishing and supporting apps"),
      ("Entornos de prueba - Preparar un entorno para validar cambios", "Test environments - Preparing an environment to validate changes"),
      ("Monitorización - Desplegar alarmas y responder a ellas", "Monitoring - Deploying alarms and responding to them"),
      ("Oracle - Actualizar hardware y SO de servidores de base de datos", "Oracle - Upgrading hardware and OS on database servers"),
      ("Red Hat - Ajuste de rendimiento de un servidor", "Red Hat - Server performance tuning"),
      ("Windows Server - Actualizaciones planificadas sin cortar el servicio", "Windows Server - Planned updates without service downtime")]),
    ("Sector 4", "Sector 4", "Industria multinacional", "Multinational manufacturing",
     "Sedes en varios países, redes entre plantas, ERP y presupuesto de IT.",
     "Sites in several countries, networks between plants, ERP and IT budget.",
     [("LAN, WAN y WiFi - Conectar sedes de varios países", "LAN, WAN and WiFi - Connecting sites in several countries"),
      ("MDM - Gestión de móviles corporativos", "MDM - Managing corporate mobiles"),
      ("Presupuesto de IT - Preparar y seguir el presupuesto anual", "IT budget - Preparing and tracking the annual budget"),
      ("SAP - Soporte a usuarios desde IT", "SAP - User support from IT"),
      ("SQL Server - Copias de seguridad y restauración", "SQL Server - Backup and restore"),
      ("Veeam - Planificar y probar restauraciones", "Veeam - Planning and testing restores"),
      ("VMware - Mantenimiento de hosts y máquinas virtuales", "VMware - Maintaining hosts and virtual machines")]),
    ("Sector 5", "Sector 5", "Servicios financieros y trading", "Financial services and trading",
     "Una sede con sala de trading que no puede parar: red, acceso, salas y continuidad.",
     "A site with a trading floor that can't stop: network, access, rooms and continuity.",
     [("Cisco - Switches, routers y salas de comunicaciones de una sede", "Cisco - Switches, routers and comms rooms on a site"),
      ("Conditional Access - Políticas para una sede", "Conditional Access - Policies for a site"),
      ("DR/BCP - Preparar y supervisar una prueba de recuperación", "DR/BCP - Preparing and overseeing a recovery test"),
      ("Microsoft Teams Rooms - Salas sobre Crestron", "Microsoft Teams Rooms - Rooms on Crestron"),
      ("PIM - Acceso Just-In-Time para administradores", "PIM - Just-In-Time access for admins"),
      ("Proveedores de conectividad - Gestión de circuitos y averías", "Connectivity providers - Managing circuits and faults"),
      ("Windows 11 - Migrar los equipos de una sede", "Windows 11 - Migrating a site's devices")]),
]
def guide_level(n_es, n_en, t_es, t_en, d_es, d_en, topics, href=None, soon=True):
    from guides import TOPICS as _T
    key = {t[2]: (t[0], t[1]) for t in _T}
    def item(es, en):
        if href and es in key: return f'<li><a href="{href}#{key[es][1]}">{bi(es, en)}</a></li>'
        if href: return f'<li>{bi(es, en)} <span class="muted small">{bi("· pronto", "· soon")}</span></li>'
        return f"<li>{bi(es, en)}</li>"
    items = "".join(item(es, en) for es, en in sorted(topics, key=lambda t: t[0].lower()))
    open_ = (f'<a class="btn" href="{href}">{bi("Ver las guías", "See the guides")} →</a>' if href
             else f'<p class="label muted">{bi("Próximamente", "Coming soon")}</p>' if soon else "")
    return (f'      <div class="guide-level reveal{" open" if href else ""}"><p class="label kicker">{bi(n_es, n_en)}</p><h3>{bi(t_es, t_en)}</h3>'
            f'<p class="muted small">{bi(d_es, d_en)}</p><ul class="guide-topics">{items}</ul>{open_}</div>')
from guides import LEVELS as _LV, GUIDES as _G, TOPICS as _TT
_live = {t[0] for t in _TT if any(q["topic"] == t[1] for q in _G)}
_lk = {"Level 1": "nivel-1", "Level 2": "nivel-2", "Level 3": "nivel-3", "Level 4": "nivel-4"}
guide_levels = "\n".join(guide_level(*l, href=(f"guias/{_lk[l[1]]}.html" if _lk.get(l[1]) in _live else None)) for l in GUIDE_LEVELS)
_sk = {f"Sector {i}": f"sector-{i}" for i in range(1, 6)}
guide_sectors = "\n".join(guide_level(*l, soon=False, href=(f"guias/{_sk[l[1]]}.html" if _sk.get(l[1]) in _live else None)) for l in GUIDE_SECTORS)
def guide_card(href, tes, ten, hes, hen, des, den):
    ext = href.startswith("http")
    tgt = ' target="_blank" rel="noopener"' if ext else ""
    return (f'      <a class="etm-item reveal guide-card" href="{href}"{tgt}><p class="label muted">{bi(tes, ten)}</p>'
            f'<h3>{bi(hes, hen)} {"↗" if ext else "→"}</h3><p>{bi(des, den)}</p></a>')
guide_cards = "\n".join(guide_card(*g) for g in GUIDE_LINKS)
guides_body = page_hero(bi("Guías IT", "IT guides"),
    bi("Guías prácticas<br>para el día a día en IT.", "Practical guides<br>for everyday IT work."),
    bi("Paso a paso, con comandos y comprobaciones, sobre lo que uso en mi trabajo: Intune, Jamf Pro, Active Directory, GPO, Entra ID, MECM y operaciones en sede.",
       "Step by step, with commands and checks, on what I use at work: Intune, Jamf Pro, Active Directory, GPO, Entra ID, MECM and on-site operations.")) + f'''

<section class="section">
  <div class="wrap">
    <div class="numbers-head reveal" id="empieza-aqui">
      <div>
        <p class="label kicker">{bi("Empieza aquí", "Start here")}</p>
        <h2 class="h2 sm">{bi("Elige tu puesto<br>o tu tecnología.", "Pick your role<br>or your technology.")}</h2>
      </div>
    </div>
    <div class="guide-levels three">
{guide_paths}
    </div>
    <div class="t-index" id="por-tecnologia"><h3>{bi("Por tecnología", "By technology")}</h3><ul class="c-nav">{guide_tech}</ul>
    <h3 class="u-mt22">{bi("Listas para imprimir", "Printable checklists")}</h3><ul class="c-nav">{guide_checks}</ul></div>
    <div class="numbers-head reveal u-mt34">
      <div>
        <p class="label kicker">{bi("Lo que vas a encontrar", "What you'll find")}</p>
        <h2 class="h2 sm">{bi("De lo básico<br>a lo experto.", "From the basics<br>to expert level.")}</h2>
      </div>
    </div>
    <div class="guide-levels">
{guide_levels}
    </div>
    <div class="numbers-head reveal u-mt34">
      <div>
        <p class="label kicker">{bi("Desde la experiencia", "From experience")}</p>
        <h2 class="h2 sm">{bi("Casos reales<br>por sector.", "Real cases<br>by sector.")}</h2>
      </div>
    </div>
    <div class="guide-levels five">
{guide_sectors}
    </div>
    <div class="numbers-head reveal u-mt34">
      <div>
        <p class="label kicker">{bi("Mientras tanto", "In the meantime")}</p>
        <h2 class="h2 sm">{bi("Por dónde seguir.", "Where to go next.")}</h2>
      </div>
    </div>
    <div class="etm-grid guide-grid">
{guide_cards}
    </div>
  </div>
</section>

<section class="section" id="como-se-hacen">
  <div class="wrap now-grid">
    <div class="reveal">
      <p class="label kicker">{bi("Transparencia", "Transparency")}</p>
      <h2 class="h2 sm">{bi("Cómo se hacen las guías.", "How the guides are made.")}</h2>
    </div>
    <dl class="spec reveal">
      <div class="spec-row"><dt class="label">{bi("Ejemplos", "Examples")}</dt><dd>{bi("Los dominios, usuarios, equipos y empresas son ficticios. Las ventanas y los terminales están simulados para la guía: lo que veas en tu pantalla puede variar.", "Domains, users, devices and companies are fictional. Windows and terminals are simulated for the guide: what you see on your screen may differ.")}</dd></div>
      <div class="spec-row"><dt class="label">{bi("Versiones", "Versions")}</dt><dd>{bi("Las versiones de producto que nombra cada guía aparecen en su ficha. Si la tuya es otra, comprueba antes el paso en la documentación del fabricante. Las guías más buscadas la enlazan al final.", "The product versions each guide names are listed in its details. If yours is different, check the step in the vendor's documentation first. The most-searched guides link to it at the end.")}</dd></div>
      <div class="spec-row"><dt class="label">{bi("Fechas", "Dates")}</dt><dd>{bi("La fecha de actualización solo cambia cuando cambia el contenido de la guía.", "The updated date only changes when the content of the guide changes.")}</dd></div>
      <div class="spec-row"><dt class="label">{bi("Antes de aplicarlo", "Before you apply it")}</dt><dd>{bi("Prueba primero en un equipo o entorno de pruebas, y ten a mano la vuelta atrás.", "Try it first on a test device or environment, and have your way back ready.")}</dd></div>
      <div class="spec-row"><dt class="label">{bi("Correcciones", "Corrections")}</dt><dd><a href="about.html#contacto">{bi("Escríbeme", "Get in touch")}</a>{bi(" o deja un comentario en la guía si ves un error. Lo corrijo y actualizo la fecha.", " or leave a comment on the guide if you spot a mistake. I fix it and update the date.")}</dd></div>
      <div class="spec-row"><dt class="label">{bi("Autor", "Author")}</dt><dd><a href="about.html">Iñigo González</a>{bi(", en operaciones IT desde 2015.", ", in IT operations since 2015.")}</dd></div>
    </dl>
  </div>
</section>'''
sizes["guias.html"] = write("guias.html", layout(R="", path="guias.html", active="guides",
    title_en="IT guides · Iñigo González", title_es="Guías IT · Iñigo González",
    desc="Practical step-by-step IT guides, from first steps in support to expert level: Active Directory, Microsoft 365, Intune, Windows, Teams and more.",
    desc_es="Guías IT prácticas paso a paso, de los primeros pasos en soporte al nivel experto: Active Directory, Microsoft 365, Intune, Windows, Teams y más.", body=guides_body,
    ld=lambda l: [crumbs((HOME, ""), (("Guías", "Guides"), "guias.html"), lang=l)]))

# ---------------------------------------------------------------- guides: level 1 index + one page per guide
from guides import LEVELS, TOPICS, GUIDES

def _ginline(t):
    t = html.escape(t)
    t = _re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = _re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    # [text](other-guide.html): a link to another guide or to one of its sections (local slugs only)
    t = _re.sub(r"\[([^\[\]]+)\]\(((?:\.\./)?[a-z0-9-]+\.html(?:#[a-z0-9-]+)?|#[a-z0-9-]+)\)", r'<a href="\2">\1</a>', t)
    # [text](https://sysadmindesksbyigg.pages.dev/...): a link to practise the guide in SysAdmin Desks (that host only)
    t = _re.sub(r"\[([^\[\]]+)\]\((https://sysadmindesksbyigg\.pages\.dev/[a-z0-9/-]*)\)", r'<a href="\2">\1</a>', t)
    # *text* → italics (menu names, statuses), never inside <code>
    parts = _re.split(r"(<code>.*?</code>)", t)
    return "".join(x if x.startswith("<code>") else _re.sub(r"(?<![*\w])\*(\S(?:[^*\n]*?\S)?)\*(?![*\w])", r"<em>\1</em>", x) for x in parts)

def _term(title, lines, lang):
    """A simulated terminal: "$ " lines are commands (joined into the copy button), "# " lines are comments, the rest is output."""
    rows, cmds = [], []
    for l in lines:
        if l.startswith("$ "):
            cmds.append(l[2:]); rows.append(f'<span class="t-cmd"><span class="t-ps" aria-hidden="true">›</span>{html.escape(l[2:])}</span>')
        elif l.startswith("# "):
            rows.append(f'<span class="t-cmt">{html.escape(l)}</span>')
        else:
            rows.append(f'<span class="t-out">{html.escape(l) or " "}</span>')
    if cmds:
        lab = {"es": ("Copiar comandos", "Comandos copiados"), "en": ("Copy commands", "Commands copied")}[lang]
        text = "\n".join(cmds)
    else:  # a file shown whole (a script, a config): copy everything
        lab = {"es": ("Copiar", "Copiado"), "en": ("Copy", "Copied")}[lang]
        text = "\n".join(lines)
    copy = html.escape(text).replace("\n", "&#10;")
    btn = f'<button class="t-copy" type="button" data-copy="{copy}" data-copied="{lab[1]}">{lab[0]}</button>' if text.strip() else ""
    return (f'<figure class="term"><figcaption class="t-bar"><span class="t-dots" aria-hidden="true"><i></i><i></i><i></i></span>'
            f'<span class="t-title">{html.escape(title)}</span>{btn}</figcaption><pre class="t-body"><code>' + "".join(rows) + '</code></pre></figure>')

def _ui(title, lines):
    """A simulated window: "> " lines are a navigation path, "[ ]"/"[x]" are options, "= " is a field (label: value), "[Button]" a button, the rest is text."""
    rows = []
    for l in lines:
        if l.startswith("> "):
            parts = [f"<span>{_ginline(x.strip())}</span>" for x in l[2:].split("›")]
            rows.append('<div class="ui-path">' + '<span class="ui-sep" aria-hidden="true">›</span>'.join(parts) + "</div>")
        elif l.startswith("[x] ") or l.startswith("[ ] "):
            on = l.startswith("[x]")
            rows.append(f'<div class="ui-opt{" on" if on else ""}"><span class="ui-box" aria-hidden="true">{"✓" if on else ""}</span>{_ginline(l[4:])}</div>')
        elif l.startswith("= {$") and "} = " in l:
            # a Zabbix user macro, "{$NAME:context} = value": split at the "=" after the macro and show the value as written
            # (a regular expression keeps its "*" and ":")
            k, _, v = l[2:].partition("} = ")
            rows.append(f'<div class="ui-field"><span class="ui-k">{html.escape(k.strip())}}}</span><span class="ui-v"><code>{html.escape(v.strip())}</code></span></div>')
        elif l.startswith("= "):
            k, _, v = l[2:].partition(":")
            rows.append(f'<div class="ui-field"><span class="ui-k">{_ginline(k.strip())}</span><span class="ui-v">{_ginline(v.strip())}</span></div>')
        elif l.startswith("[") and l.endswith("]"):
            btns = re.findall(r"\[([^\[\]]+)\]", l)  # "[Save] [Cancel]" → two buttons
            rows.append("".join(f'<div class="ui-btn">{_ginline(b.strip())}</div>' for b in btns) if btns and l.count("[") == len(btns) else f'<div class="ui-btn">{_ginline(l[1:-1])}</div>')
        else:
            rows.append(f'<div class="ui-txt">{_ginline(l)}</div>')
    return (f'<figure class="ui"><figcaption class="ui-bar"><span class="t-dots" aria-hidden="true"><i></i><i></i><i></i></span>'
            f'<span class="t-title">{html.escape(title)}</span></figcaption><div class="ui-body">' + "".join(rows) + "</div></figure>")

def _shot(name, lines):
    """A real screenshot in a guide (":::img file.webp", then the alt text and, optionally, a caption): a WebP in assets/guides/shots/."""
    from pages import webp_size
    f = SITE / "assets" / "guides" / "shots" / name.strip()
    assert f.suffix == ".webp" and f.exists() and lines and lines[0].strip(), f"guide screenshot: {name}"
    w, h = webp_size(str(f))
    cap = f'<figcaption class="small muted">{_ginline(lines[1])}</figcaption>' if len(lines) > 1 and lines[1].strip() else ""
    return (f'<figure class="g-shot"><img src="../assets/guides/shots/{html.escape(name.strip())}" alt="{html.escape(lines[0].strip())}" '
            f'width="{w}" height="{h}" loading="lazy" decoding="async">{cap}</figure>')

def gmd(text, lang):
    out, para, ul, ol = [], [], [], []
    def flush():
        if para: out.append("<p>" + _ginline(" ".join(para)) + "</p>"); para.clear()
        if ul: out.append("<ul>" + "".join(f"<li>{_ginline(i)}</li>" for i in ul) + "</ul>"); ul.clear()
        if ol: out.append("<ol>" + "".join(f"<li>{_ginline(i)}</li>" for i in ol) + "</ol>"); ol.clear()
    lines = text.strip().split("\n"); i = 0
    while i < len(lines):
        line = lines[i].rstrip(); i += 1
        if line.startswith(":::"):
            flush()
            kind, _, title = line[3:].partition(" ")
            body = []
            while i < len(lines) and lines[i].rstrip() != ":::":
                body.append(lines[i].rstrip()); i += 1
            i += 1
            out.append(_term(title, body, lang) if kind == "term" else _shot(title, body) if kind == "img" else _ui(title, body))
            continue
        if not line: flush(); continue
        if line.startswith("|"):
            flush(); rows = [line]
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i].rstrip()); i += 1
            cells = [[c.strip() for c in _re.split(r"\|(?=(?:[^`]*`[^`]*`)*[^`]*$)", r.strip("|"))] for r in rows if not _re.match(r"^\|[\s|:-]+\|$", r)]
            head = "".join(f"<th>{_ginline(c)}</th>" for c in cells[0])
            body = "".join("<tr>" + "".join(f"<td>{_ginline(c)}</td>" for c in r) + "</tr>" for r in cells[1:])
            out.append(f'<div class="g-table"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'); continue
        if line.startswith("## "): flush(); out.append(f"<h2>{_ginline(line[3:])}</h2>"); continue
        if line.startswith("### "): flush(); out.append(f"<h3>{_ginline(line[4:])}</h3>"); continue
        if line.startswith("> "): flush(); out.append(f'<p class="g-tip">{_ginline(line[2:])}</p>'); continue
        if line.startswith("! "): flush(); out.append(f'<p class="g-warn">{_ginline(line[2:])}</p>'); continue
        if line.startswith("- "):
            if para or ol: flush()
            ul.append(line[2:]); continue
        if _re.match(r"\d+\. ", line):
            if para or ul: flush()
            ol.append(line.partition(". ")[2]); continue
        if ul or ol: flush()
        para.append(line)
    flush()
    return "\n".join(out)

# SysAdmin Desks (simulated tickets on Cloudflare Pages): the desk that practises each guide
SIM_URL = "https://sysadmindesksbyigg.pages.dev/"
_DESK = {
    "erp-renew-or-saas": ("Renovar el ERP o migrar a SaaS: business case al comité", "Renew the ERP or move to SaaS: the business case for the committee"),
    "copilot-group-wide": ("Copilot para toda la empresa: ¿sí o no?", "Copilot for the whole company: yes or no?"),
    "divestiture-tenant-split": ("Se vende una división: separar el tenant", "A division is sold: separating the tenant"),
    "three-year-board-plan": ("Plan de IT a tres años para el consejo", "A three-year IT plan for the Board"),
    "ransomware-board": ("Ransomware en una sede: decisión y comunicación al consejo", "Ransomware at a site: the decision and what the Board is told"),
    "budget-cut-15": ("Recorte del 15 % en el presupuesto de IT", "A 15 % cut in the IT budget"),
    "iso27001-six-weeks": ("Auditoría ISO 27001 en seis semanas", "An ISO 27001 audit in six weeks"),
    "critical-vulns-overdue": ("Vulnerabilidades críticas fuera de plazo", "Critical vulnerabilities past their deadline"),
    "three-projects-two-budgets": ("Tres proyectos y presupuesto para dos", "Three projects and a budget for two"),
    "worst-two-sites": ("Dos sedes con los peores indicadores", "Two sites with the worst indicators"),
    "global-admins-governance": ("Gobierno del tenant: quién es administrador global", "Tenant governance: who is a Global Administrator"),
    "euc-provider-sla": ("El proveedor de EUC incumple el SLA tres meses seguidos", "The EUC provider misses its SLA three months running"),
    "firewall-contract-renewal": ("El contrato del firewall vence en 30 días", "The firewall contract expires in 30 days"),
    "major-incident-mail": ("Cae el correo: lideras el incidente grave", "Mail is down: you lead the major incident"),
    "monday-problem": ("El mismo incidente cada lunes", "The same incident every Monday"),
    "risky-change-close": ("Un cambio de riesgo en semana de cierre", "A risky change in closing week"),
    "servicedesk-backlog": ("El backlog del service desk no para de crecer", "The service desk backlog keeps growing"),
    "cmdb-audit": ("La auditoría encuentra un 30 % de CI sin dueño", "The audit finds 30 % of CIs without an owner"),
    "dr-erp-rto": ("ERP con RTO 4 h y RPO 15 min: diseña la recuperación", "ERP with a 4 h RTO and a 15 min RPO: design the recovery"),
    "cloud-placement": ("La nueva app: ¿on-prem, Azure o AWS?", "The new app: on-premises, Azure or AWS?"),
    "new-site-network": ("Nueva sede de 120 personas: topología de red", "A new office for 120 people: the network design"),
    "erp-ha": ("El ERP cayó con el host: alta disponibilidad", "The ERP went down with its host: high availability"),
    "ot-integration": ("Integrar la red de planta con la corporativa", "Connecting the plant's network with the corporate one"),
    "finops-commitments": ("Reservas, savings plans o apagar: optimizar el gasto", "Reservations, savings plans or switching off: optimising the spend"),
    "hotel-preopening": ("Hotel: faltan 10 días para abrir y el checklist de IT", "Hotel: ten days to opening and the IT checklist"),
    "oracle-hw-change": ("Cambiar el servidor de Oracle sin parar el hospital", "Changing the Oracle server without stopping the hospital"),
    "win11-trading-hours": ("Migrar a Windows 11 las mesas de trading sin tocar el horario", "Windows 11 on the trading desks without touching market hours"),
    "corner-preopening": ("Corner en un gran almacén: abre el sábado", "A corner in a department store: it opens on Saturday"),
    "clinical-maintenance": ("Ventana de mantenimiento en un sistema clínico 24x7", "A maintenance window on a 24x7 clinical system"),
    "k8s-crashloop": ("Pod en CrashLoopBackOff tras el despliegue", "The pod is in CrashLoopBackOff after the release"),
    "terraform-drift": ("Alguien cambió el firewall a mano: el plan quiere deshacerlo", "Someone changed the firewall by hand: the plan wants to undo it"),
    "ansible-patch-fails": ("El playbook de parches falla en 3 servidores", "The patching playbook fails on three servers"),
    "jenkins-pipeline-red": ("El pipeline de los scripts está en rojo desde ayer", "The scripts' pipeline has been red since yesterday"),
    "grafana-slo-budget": ("Presupuesto de errores agotado en el portal", "The portal's error budget is spent"),
    "gpu-xid-errors": ("Nodo GPU con errores Xid y trabajos que fallan", "A GPU node with Xid errors and failing jobs"),
    "crypto-mining": ("CPU al 100 % de noche en tres equipos", "CPU at 100% at night on three PCs"),
    "sentinel-impossible-travel": ("Sentinel: inicio de sesión desde dos países en 10 minutos", "Sentinel: a sign-in from two countries in 10 minutes"),
    "azmon-agent-silent": ("Un servidor dejó de enviar datos a Log Analytics", "A server stopped sending data to Log Analytics"),
    "cyberark-cpm-fails": ("CyberArk no rota la contraseña de la cuenta de servicio", "CyberArk does not rotate the service account's password"),
    "openshift-route-503": ("La app de OpenShift da 503 por la Route", "The OpenShift app gives a 503 through its Route"),
    "voice-line-bank": ("Cae la línea de voz con un banco en plena sesión", "The voice line to a bank drops in the middle of the session"),
    "rabbitmq-queue-growing": ("Las órdenes clínicas no llegan: la cola crece", "The clinical orders do not arrive: the queue keeps growing"),
    "es-read-only": ("Elasticsearch en solo lectura", "Elasticsearch in read-only mode"),
    "puppet-cert-agent": ("Puppet: el agente nuevo no recibe configuración", "Puppet: the new agent gets no configuration"),
    "postgres-bloat": ("PostgreSQL: una tabla que no deja de crecer", "PostgreSQL: a table that never stops growing"),
    "zos-batch-abend": ("Un batch nocturno de z/OS termina en ABEND", "A z/OS night batch ends in ABEND"),
    "keycloak-ldap-login": ("Nadie del dominio entra en la app con Keycloak", "Nobody from the domain can sign in to the Keycloak app"),
    "pfsense-carp-failover": ("El firewall secundario no toma el control", "The secondary firewall does not take over"),
    "redfish-firmware": ("Actualizar el firmware de 20 servidores", "Update the firmware of 20 servers"),
    "powerchute-shutdown": ("El corte de luz apagó los hosts de golpe", "The power cut switched the hosts off hard"),
    "nginx-balancer-sticky": ("Los usuarios pierden la sesión al cargar", "Users lose their session while they work"),
    "grafana-site-panel": ("El panel por sede de Grafana no carga la sede nueva", "Grafana's per-site panel does not show the new site"),
    "fleet-agent-offline": ("Elastic Agent: 15 equipos fuera de línea en Fleet", "Elastic Agent: 15 computers offline in Fleet"),
    "splunk-source-missing": ("Splunk dejó de recibir los logs del firewall", "Splunk stopped receiving the firewall's logs"),
    "azure-bill-spike": ("La factura de Azure se ha disparado este mes", "The Azure bill has shot up this month"),
    "aws-no-share": ("El servidor de AWS no llega al recurso compartido de la oficina", "The AWS server cannot reach the office share"),
    "graph-429-report": ("El informe de dispositivos con Graph se queda a medias", "The Graph device report stops halfway"),
    "cloudpc-no-connect": ("Los Cloud PC de los externos no conectan", "The contractors' Cloud PCs do not connect"),
    "horizon-pool-error": ("Horizon: «no hay escritorios disponibles» en el turno de tarde", "Horizon: 'no desktops available' for the afternoon shift"),
    "docker-container-restarting": ("El contenedor del portal de RR. HH. se reinicia sin parar", "The HR portal container restarts over and over"),
    "elk-no-logs": ("Kibana no enseña los logs del servidor de nóminas", "Kibana shows no logs from the payroll server"),
    "hyperv-checkpoint-disk": ("La VM de Hyper-V se pausa sola", "The Hyper-V VM pauses by itself"),
    "ndes-wifi-cert": ("Los portátiles nuevos no entran en la WiFi corporativa", "The new laptops do not join the corporate Wi-Fi"),
    "landscape-patch-window": ("Los Ubuntu del almacén se reinician en horario", "The warehouse Ubuntu PCs reboot during the shift"),
    "vcenter-snapshot-aged": ("El datastore de vCenter al 97 %", "The vCenter datastore at 97 %"),
    "nutanix-disk-failed": ("Prism avisa de un disco caído en el nodo 2", "Prism reports a failed disk on node 2"),
    "purview-label-cant-open": ("Un proveedor no puede abrir el documento cifrado", "A supplier cannot open the encrypted document"),
    "o365-wrong-licence": ("La tienda tiene licencias E3 donde bastaba F3", "The store has E3 licences where F3 was enough"),
    "citrix-clinical-app": ("La aplicación clínica publicada no abre en planta", "The published clinical app does not open on the ward"),
    "rhel-slow-io": ("El servidor RHEL crítico va lento por la tarde", "The critical RHEL server is slow in the afternoons"),
    "winserver-patch-cluster": ("Parchear los servidores sin cortar el servicio", "Patch the servers without cutting the service"),
    "wan-site-slow": ("La sede de Polonia va lenta con el ERP", "The Poland site is slow with the ERP"),
    "sql-restore-pit": ("Han borrado filas del ERP esta mañana", "Someone deleted ERP rows this morning"),
    "vmware-host-maint": ("El host no entra en modo mantenimiento", "The host will not enter maintenance mode"),
    "trading-switch-loop": ("La sala de trading se queda sin red un minuto cada hora", "The trading floor loses the network for a minute every hour"),
    "tanium-stale-endpoint": ("Tanium enseña datos de hace 3 semanas de un equipo", "Tanium shows three-week-old data for one computer"),
    "python-report-fails": ("El informe programado en Python falla los lunes", "The scheduled Python report fails on Mondays"),
    "gpo-ntlm-pilot": ("Tras la GPO de seguridad, la impresora del almacén no autentica", "After the security GPO, the warehouse printer cannot authenticate"),
    "defender-asr-block": ("Defender bloquea la macro de Contabilidad", "Defender blocks the Accounting macro"),
    "nginx-502": ("El portal interno da 502 Bad Gateway", "The internal portal returns 502 Bad Gateway"),
    "iis-503": ("IIS: 503 Service Unavailable en la intranet", "IIS: 503 Service Unavailable on the intranet"),
    "wordpress-plugin-down": ("Un plugin tumba la web corporativa", "A plugin takes the corporate website down"),
    "gmsa-service-fails": ("El servicio con gMSA no arranca en el servidor nuevo", "The gMSA service will not start on the new server"),
    "iis-first-request-slow": ("La primera petición de la mañana tarda 40 s", "The first request of the morning takes 40 seconds"),
    "db-restore-test": ("La copia lógica de la BD no se puede restaurar", "The database's logical backup cannot be restored"),
    "mysql-slow-queries": ("La base de datos MySQL va lenta tras crecer", "The MySQL database is slow since it grew"),
    "ps-remoting-double-hop": ("Invoke-Command funciona, pero no llega al recurso compartido", "Invoke-Command works, but it cannot reach the share"),
    "zabbix-switch-snmp": ("Zabbix no ve las interfaces del switch nuevo", "Zabbix sees no interfaces on the new switch"),
    "zabbix-service-down": ("Zabbix no avisó de que se paró un servicio de Windows", "Zabbix did not warn that a Windows service stopped"),
    "zabbix-ups-ipmi": ("Zabbix no lee el SAI ni el iDRAC", "Zabbix reads neither the UPS nor the iDRAC"),
    "cisco-aaa-lockout": ("Nadie puede entrar al switch tras el cambio de AAA", "Nobody can log in to the switch after the AAA change"),
    "cisco-portchannel-member": ("Un miembro del port-channel en suspended", "A port-channel member is suspended"),
    "mikrotik-wireguard": ("La sucursal no llega a la central por WireGuard", "The store cannot reach head office over WireGuard"),
    "pfsense-nat-rule": ("Desde fuera no se llega al servidor publicado", "The published server cannot be reached from outside"),
    "opnsense-ips-block": ("Suricata bloquea la actualización del ERP", "Suricata blocks the ERP update"),
    "radius-peap-fail": ("La WiFi corporativa rechaza a los usuarios del dominio", "The corporate Wi-Fi rejects the domain users"),
    "asterisk-trunk-down": ("No se pueden hacer llamadas externas", "No outside calls can be made"),
    "audit-4740-missing": ("No hay eventos de bloqueo en el DC", "There are no lockout events on the DC"),
    "ad-time-skew": ("Kerberos falla: la hora del dominio va 7 minutos tarde", "Kerberos fails: the domain's clock is 7 minutes behind"),
    "ps-unsigned-script": ("El script programado ya no se ejecuta", "The scheduled script no longer runs"),
    "powercli-report": ("El informe de VMs para auditoría en una hora", "The VM report for the audit, in an hour"),
    "esxi-not-responding": ("Host ESXi «not responding» en vCenter", "ESXi host 'not responding' in vCenter"),
    "dc-no-replication": ("Un controlador de dominio no replica", "A domain controller does not replicate"),
    "zabbix-alert-storm": ("Tormenta de alertas en Zabbix tras una caída de la WAN", "An alert storm in Zabbix after a WAN outage"),
    "bash-disk-check": ("El script de comprobación avisa tarde de un disco lleno", "The check script warns too late about a full disk"),
    "git-script-overwritten": ("Alguien pisó el script de altas del equipo", "Someone overwrote the team's starter script"),
    "ps-inventory-csv": ("El inventario remoto deja huecos en el CSV", "The remote inventory leaves gaps in the CSV"),
    "ubuntu-ssh-locked": ("Nadie entra por SSH al Ubuntu nuevo", "Nobody can SSH into the new Ubuntu server"),
    "winserver-role-eventlog": ("El rol de impresión se cae cada noche", "The print role falls every night"),
    "graph-report-mfa": ("El informe de MFA que el portal no da", "The MFA report the portal does not give"),
    "solarwinds-alert-storm": ("SolarWinds avisa 200 veces al día del mismo switch", "SolarWinds alerts 200 times a day about the same switch"),
    "pms-room-charge": ("El cargo a habitación desde el TPV no llega al PMS", "The room charge from the POS never reaches the PMS"),
    "iptv-no-channels": ("Los televisores de la planta 4 no tienen canales", "The TVs on the 4th floor have no channels"),
    "tape-backup-unreadable": ("La cinta de la semana pasada no se puede leer", "Last week's tape cannot be read"),
    "veeam-restore-test": ("La prueba de restauración del servidor de ficheros falla", "The file server's restore test fails"),
    "ca-trading-block": ("Un trader no puede entrar fuera de la sede", "A trader cannot sign in away from the office"),
    "pim-role-expired": ("El administrador no puede tocar Exchange en mitad del cambio", "The admin cannot touch Exchange in the middle of the change"),
    "device42-rack-mismatch": ("El rack de Device42 no coincide con la sala", "The Device42 rack does not match the room"),
    "intune-ring-stuck": ("Un equipo que nunca se parchea", "A computer that never gets patched"),
    "idrac-no-alerts": ("El iDRAC no avisó de la fuente caída", "The iDRAC did not warn about the failed power supply"),
    "ups-runtime-low": ("El SAI solo aguanta 4 minutos", "The UPS only holds for 4 minutes"),
    "zabbix-pos-down": ("Zabbix no avisó de que el TPV de la sala estaba caído", "Zabbix did not warn that the dining room POS was down"),
    "omada-guest-wifi": ("Los clientes del restaurante ven la red interna", "The restaurant's guests can see the internal network"),
    "ps-ad-weekly-report": ("El informe semanal de AD no lista las cuentas inactivas", "The weekly AD report lists no inactive accounts"),
    "server-psu-rma": ("Un servidor con un disco y una fuente averiados", "A server with a failed disk and a failed power supply"),
    "apache-default-page": ("La web nueva enseña la página por defecto de Apache", "The new website shows Apache's default page"),
    "zabbix-agent-unreachable": ("Zabbix: el agente de un servidor no responde", "Zabbix: a server's agent does not answer"),
    "hotspot-vouchers": ("El portal cautivo de huéspedes no acepta vales", "The guests' captive portal does not accept vouchers"),
    "gpo-msi-not-installed": ("El MSI por GPO no se instala", "The MSI deployed by GPO does not install"),
    "aruba-voice-vlan": ("Los teléfonos IP no cogen la VLAN de voz", "The IP phones do not get the voice VLAN"),
    "wap-guest-portal": ("La WiFi de invitados no muestra el portal", "The guest Wi-Fi does not show the portal"),
    "cacti-graph-flat": ("La gráfica de tráfico del enlace se queda plana", "The link's traffic graph stays flat"),
    "nagios-flapping": ("Nagios avisa de caída cada 5 minutos", "Nagios reports an outage every 5 minutes"),
    "rdp-nla-denied": ("Escritorio remoto deniega al equipo de soporte", "Remote Desktop denies the support team"),
    "firewall-gpo-app": ("La aplicación nueva no recibe conexiones", "The new application gets no connections"),
    "chrome-extension-gpo": ("Chrome no respeta la lista de extensiones", "Chrome ignores the extension list"),
    "ubuntu-nfs-mount": ("El Ubuntu arranca sin el recurso NFS", "The Ubuntu server boots without its NFS share"),
    "confluence-runbook-stale": ("El runbook de Confluence lleva a un servidor que ya no existe", "The runbook in Confluence sends us to a server that no longer exists"),
    "jamf-policy-not-running": ("La política de Jamf no llega al MacBook nuevo", "The Jamf policy never reaches the new MacBook"),
    "pdq-deploy-fails": ("El despliegue de PDQ falla en 12 equipos", "The PDQ deployment fails on twelve PCs"),
    "sharepoint-shared-everyone": ("Un cliente puede ver la carpeta de Ventas", "A customer can see the Sales folder"),
    "pos-kitchen-printer": ("El TPV no saca las comandas en cocina", "The POS does not print the orders in the kitchen"),
    "cashdro-close-mismatch": ("El arqueo del CashDro no cuadra", "The CashDro cash count does not balance"),
    "as400-user-disabled": ("Un usuario del AS400 dice «perfil deshabilitado»", "An AS400 user gets 'profile disabled'"),
    "sap-printer-sap": ("SAP no imprime los albaranes", "SAP does not print the delivery notes"),
    "crestron-room-teams": ("La sala Crestron no se une a la reunión de Teams", "The Crestron room will not join the Teams meeting"),
    "store-4g-failover": ("La tienda se queda sin internet dos horas antes de abrir", "The store loses internet two hours before opening"),
    "win-update-rollback": ("Las actualizaciones de Windows se deshacen al reiniciar", "Windows updates are undone at every restart"),
    "tplink-dhcp-clash": ("Los portátiles del restaurante pierden la red", "The restaurant's laptops keep losing the network"),
    "squid-blocked-site": ("El proxy bloquea la web de un proveedor", "The proxy blocks a supplier's website"),
    "usb-blocked-camera": ("Recursos Humanos no puede descargar las fotos de la cámara por USB", "HR cannot download the camera's photos over USB"),
    "android-work-profile": ("El Android nuevo no ve las apps de empresa", "The new Android does not get the work apps"),
    "iphone-no-policies": ("El iPhone de la directora no recibe el correo de empresa", "The director's iPhone gets no work mail"),
    "retail-new-starter": ("Nueva dependienta sin acceso a la app de la tienda", "The new sales assistant cannot open the store app"),
    "anyconnect-hotel": ("AnyConnect no conecta desde el hotel", "AnyConnect will not connect from the hotel"),
    "store-label-printer": ("La impresora de etiquetas de la tienda saca símbolos raros", "The store's label printer prints strange symbols"),
    "poly-room-no-camera": ("Sala Poly: se oye pero no se ve", "Poly room: they can hear us but not see us"),
    "mdm-lost-phone": ("He perdido el móvil de empresa en la planta", "I've lost my company phone at the plant"),
    "net-err-disabled": ("El puerto del puesto que se apagó solo", "The desk port that switched itself off"),
    "net-wrong-vlan": ("La impresora de Ventas cambió de sitio y nadie puede imprimir", "The Sales printer moved and nobody can print"),
    "net-fortigate-branch": ("Valencia no llega al ERP desde el cambio de anoche", "Valencia cannot reach the ERP since last night's change"),
    "laptop-rma": ("El portátil que se congela y avisa de que el disco va a fallar", "The laptop that freezes and warns the drive will fail"),
    "net-psu-rma": ("Ha fallado la fuente de un switch, pero nadie lo ha notado", "A switch power supply failed, but nobody noticed"),
    "leaver-return": ("El portátil y el móvil de una baja: devolución, borrado y registro", "A leaver's laptop and phone: return, wipe and register"),
    "ad-lockout": ("La cuenta que se bloquea cada mañana", "The account that locks every morning"),
    "dns-intranet": ("Internet funciona, la intranet no", "Internet works, the intranet does not"),
    "disk-full": ("Disco lleno: Excel no puede guardar", "Disk full: Excel cannot save"),
    "print-queue": ("La cola de la impresora de recepción que no se vacía", "The reception printer queue that will not empty"),
    "mailbox-full": ("Los correos de clientes rebotan: el buzón del director comercial", "Customer emails bounce: the sales director's mailbox"),
    "intune-bitlocker": ("'Tu dispositivo no cumple los requisitos'", "'Your device does not meet requirements'"),
    "vpn-anyconnect": ("Teletrabajo: la VPN no conecta", "Working from home: the VPN will not connect"),
    "m365-licence": ("Nueva incorporación sin Outlook ni Teams", "New starter without Outlook or Teams"),
    "shared-mailbox": ("El buzón de facturas no aparece en Outlook", "The invoices mailbox does not appear in Outlook"),
    "aadc-sync": ("Creada en AD esta mañana, no aparece en Microsoft 365", "Created in AD this morning, missing in Microsoft 365"),
    "veeam-job": ("Tres noches sin copia del servidor de ficheros", "Three nights without a backup of the file server"),
    "mecm-app": ("Instalada, pero el Centro de software dice 'Error'", "Installed, but Software Center says 'Failed'"),
    "rhel-var-full": ("502 Bad Gateway: la aplicación de fichajes no funciona", "502 Bad Gateway: the timesheets app is down"),
    "citrix-session": ("El CRM de Citrix se queda en 'Iniciando...'", "The CRM in Citrix stays on 'Starting...'"),
    "ca-blocked": ("De viaje y sin acceso a Microsoft 365", "Abroad and locked out of Microsoft 365"),
    "sso-saml": ("Nadie puede entrar en Gastos con SSO", "Nobody can sign in to Expenses with SSO"),
    "linux-sssd": ("El servidor SFTP de nóminas rechaza las cuentas del dominio", "The payroll SFTP server rejects AD accounts"),
    "sql-log-full": ("El ERP no puede guardar: registro de transacciones lleno", "The ERP cannot save: transaction log full"),
    "new-laptops-intake": ("Llegan 12 portátiles: etiquetarlos y darlos de alta en el inventario", "Twelve new laptops: tag them and check them into the register"),
    "starter-desk-ready": ("Lunes: el puesto de la nueva incorporación no está listo", "Monday: the new starter's account is not ready"),
    "teams-no-audio": ("Teams: en las reuniones no me oyen", "Teams: in meetings nobody can hear me"),
    "room-no-display": ("La sala de reuniones no proyecta", "The meeting room screen stays black"),
    "win-temp-profile": ("Al iniciar sesión, el escritorio aparece vacío", "I signed in and my desktop is empty"),
    "gpo-drive-missing": ("La unidad P: de Proyectos no aparece", "The Projects drive P: is missing"),
    "epm-elevation": ("Necesito ser administradora para instalar el programa de planos", "I need to be an administrator to install the plans viewer"),
    "ad-deleted-user": ("Ha desaparecido la cuenta de un comercial", "A sales rep's account has disappeared"),
    "dhcp-scope-full": ("Planta 3: los portátiles nuevos no cogen IP", "Floor 3: the new laptops get no IP address"),
    "ntfs-access-denied": ("Acceso denegado a la carpeta de Contabilidad", "Access denied to the Accounting folder"),
    "ups-no-alert": ("Corte de luz: el SAI no avisó y un servidor se apagó de golpe", "Power cut: the UPS warned nobody and a server went down hard"),

}
PRACTICE = {
    "windows-update-error-0x8007027f-no-hay-suficiente-energia-bateria-y-firmware": ["win-update-rollback"],
    "winrm-client-cannot-process-the-request-trustedhosts-https-y-kerberos": ["ps-remoting-double-hop"],
    "esxi-this-host-currently-has-no-management-network-redundancy": ["esxi-not-responding"],
    "sql-server-log-reuse-wait-desc-oldest-page-y-los-demas-motivos": ["sql-log-full"],
    "mtpd-rto-y-rpo-diferencias-ejemplo-y-como-calcularlos": ["dr-erp-rto"],
    "gpresult-informe-html-que-gpo-se-aplican-y-por-que-una-se-deniega": ["gpo-drive-missing", "gpo-msi-not-installed"],
    "dhcp-opcion-5-o-6-cual-entrega-el-dns-y-como-comprobarlo": ["dns-intranet", "dhcp-scope-full"],
    "incidencia-grave-major-incident-declarar-roles-puente-comunicaciones-cronologia-y-revision-posterior": ["major-incident-mail"],
    "gestion-de-cambios-y-cab-tipos-de-cambio-riesgo-ventana-vuelta-atras-congelacion-y-cambios-de-emergencia": ["risky-change-close"],
    "gestion-de-problemas-de-incidencias-repetidas-a-la-causa-raiz-5-porques-ishikawa-errores-conocidos-y-soluciones-temporales": ["monday-problem"],
    "backlog-del-service-desk-antiguedad-de-los-tickets-rebotes-entre-grupos-reaperturas-y-un-plan-para-reducirlo": ["servicedesk-backlog"],
    "sql-server-mantenimiento-dbcc-checkdb-indices-estadisticas-copias-de-log-y-trabajos-del-agente": ["sql-log-full"],
    "citrix-inicio-de-sesion-lento-director-desglose-del-logon-perfiles-gpo-y-scripts": ["citrix-session"],
    "fortigate-revision-de-reglas-contador-de-usos-reglas-sin-uso-any-any-reglas-tapadas-dueno-y-caducidad": ["net-fortigate-branch"],
    "active-directory-cuentas-inactivas-de-usuarios-y-equipos-informe-deshabilitar-esperar-y-borrar-sin-romper-nada": ["ps-ad-weekly-report"],
    "microsoft-365-copilot-sobreexposicion-piloto-agentes-y-un-documento-que-no-deberia-ver": ["copilot-group-wide"],
    "migracion-de-tenant-microsoft-365-inventario-identidades-buzones-onedrive-y-dia-del-corte": ["divestiture-tenant-split"],
    "consejo-de-administracion-soporte-tecnico-a-la-reunion-sala-consejeros-remotos-y-plan-b": ["three-year-board-plan"],
    "iso-27001-nis2-y-rgpd-en-it-controles-evidencias-plazos-y-un-portatil-perdido": ["iso27001-six-weeks"],
    "qualys-agentes-etiquetas-priorizacion-y-la-vulnerabilidad-que-sigue-tras-parchear": ["critical-vulns-overdue"],
    "business-case-de-it-opciones-costes-beneficios-medibles-y-la-decision-del-comite": ["three-projects-two-budgets", "erp-renew-or-saas"],
    "microsoft-365-roles-de-administracion-pim-y-cuentas-de-emergencia": ["global-admins-governance"],
    "proveedores-de-conectividad-inventario-de-circuitos-averias-y-sla": ["euc-provider-sla"],
    "presupuesto-de-it-preparar-y-seguir-el-presupuesto-anual-en-una-empresa-multisede": ["firewall-contract-renewal", "budget-cut-15"],
    "entorno-de-pruebas-para-validar-cambios-en-plataformas-criticas": ["risky-change-close"],
    "jira-service-management-un-ticket-bien-hecho": ["servicedesk-backlog"],
    "cmdb-clases-de-ci-relaciones-reconciliacion-calidad-del-dato-y-auditorias": ["cmdb-audit"],
    "dr-bcp-rpo-y-rto-por-servicio-plan-de-recuperacion-y-prueba-completa": ["dr-erp-rto", "ransomware-board"],
    "oficina-que-crece-de-15-a-120-personas-con-sala-de-trading": ["new-site-network"],
    "replicacion-mysql-gtid-y-postgresql-streaming-conmutacion-planificada-failover-cadena-de-conexion-y-replica-con-horas-de-retraso": ["erp-ha"],
    "it-ot-integrar-la-red-de-planta-con-la-corporativa-inventario-zonas-dmz-industrial-y-una-linea-parada": ["ot-integration"],
    "hotel-en-pre-apertura-checklist-de-it-hasta-el-dia-de-apertura": ["hotel-preopening"],
    "oracle-cambiar-hardware-y-sistema-operativo-del-servidor-de-base-de-datos": ["oracle-hw-change"],
    "windows-11-migrar-los-equipos-de-una-sede-con-sala-de-trading": ["win11-trading-hours"],
    "corner-de-marca-en-gran-almacen-checklist-de-it-de-la-pre-apertura": ["corner-preopening"],
    "ventana-de-mantenimiento-de-un-sistema-clinico-24x7-contingencia-vuelta-atras-y-validacion": ["clinical-maintenance"],
    "kubernetes-de-docker-compose-a-un-cluster-gestionado-despliegue-y-un-pod-en-crashloopbackoff": ["k8s-crashloop", "gpu-xid-errors"],
    "terraform-modulo-estado-remoto-plan-en-el-pipeline-deriva-e-importacion": ["terraform-drift"],
    "ansible-primer-playbook-parchear-servidores-linux": ["ansible-patch-fails"],
    "jenkins-pipeline-que-prueba-los-scripts-del-equipo-en-cada-cambio": ["jenkins-pipeline-red"],
    "grafana-origen-de-datos-primer-panel-y-alerta-al-canal": ["grafana-slo-budget"],
    "criptomonedas-en-la-empresa-mineria-no-autorizada-bloqueo-politica-custodia-nodos-y-un-servidor-al-100-de-cpu": ["crypto-mining"],
    "microsoft-sentinel-conectores-una-regla-en-kql-y-un-incidente-de-principio-a-fin": ["sentinel-impossible-travel"],
    "azure-monitor-y-log-analytics-area-de-trabajo-reglas-de-recopilacion-alertas-y-un-servidor-que-deja-de-enviar-datos": ["azmon-agent-silent"],
    "cyberark-safes-rotacion-automatica-sesiones-grabadas-y-una-cuenta-que-el-cpm-no-cambia": ["cyberark-cpm-fails"],
    "openshift-proyectos-routes-scc-acceso-por-grupos-y-actualizaciones-por-canal": ["openshift-route-503"],
    "linea-de-voz-con-un-banco-caida-private-wire-turrets-y-grabacion": ["voice-line-bank"],
    "rabbitmq-colas-de-integracion-clinica-y-un-consumidor-parado": ["rabbitmq-queue-growing"],
    "kibana-paneles-alertas-ilm-data-streams-y-elasticsearch-en-solo-lectura-por-disco-lleno": ["es-read-only"],
    "puppet-servidor-y-agentes-linux-y-windows-certificados-primer-modulo-hiera-y-un-agente-que-deja-de-aplicar": ["puppet-cert-agent"],
    "postgresql-roles-pg-hba-autovacuum-pgbouncer-pg-stat-statements-y-una-aplicacion-que-no-conecta": ["postgres-bloat"],
    "z-os-para-quien-viene-de-windows-lpar-ipl-jes2-sdsf-racf-cics-y-un-batch-que-no-termina": ["zos-batch-abend"],
    "keycloak-sso-realm-clientes-oidc-y-saml-active-directory-por-ldap-mfa-e-invalid-redirect-uri": ["keycloak-ldap-login"],
    "pfsense-openvpn-con-ldap-o-radius-wireguard-entre-sedes-alta-disponibilidad-con-carp-y-una-vpn-que-cae-tras-la-conmutacion": ["pfsense-carp-failover"],
    "idrac-e-ilo-automatizar-con-redfish-racadm-e-ilorest-iso-remota-directorio-y-un-401": ["redfish-firmware"],
    "sai-powerchute-network-shutdown-en-vmware-y-windows-secuencia-de-apagado-prueba-y-hosts-que-se-apagan-antes": ["powerchute-shutdown"],
    "nginx-balanceo-de-carga-upstream-least-conn-keepalive-limit-req-pagina-de-mantenimiento-y-502-intermitentes": ["nginx-balancer-sticky"],
    "grafana-zabbix-y-elasticsearch-panel-por-sede-variables-aprovisionamiento-como-codigo-ldap-carpetas-y-no-data": ["grafana-site-panel", "worst-two-sites"],
    "elastic-agent-y-fleet-fleet-server-politicas-windows-y-linux-actualizaciones-y-un-agente-unhealthy": ["fleet-agent-offline"],
    "splunk-forwarders-indices-busquedas-spl-panel-alerta-licencia-y-una-fuente-que-deja-de-llegar": ["splunk-source-missing"],
    "azure-cost-management-ambitos-presupuestos-etiquetas-reservas-focus-y-la-factura-que-se-dispara": ["azure-bill-spike", "cloud-placement", "finops-commitments"],
    "amazon-aws-cuentas-iam-vpc-con-vpn-a-la-oficina-y-un-servidor-que-no-llega-al-recurso-compartido": ["aws-no-share"],
    "python-y-microsoft-graph-informe-de-usuarios-y-dispositivos-paginacion-429-y-un-403": ["graph-429-report"],
    "azure-virtual-desktop-y-windows-365-host-pool-cloud-pc-y-conexion-que-falla": ["cloudpc-no-connect"],
    "vmware-horizon-pool-de-escritorios-y-conexion-que-falla": ["horizon-pool-error"],
    "docker-contenedores-en-un-servidor-de-operaciones": ["docker-container-restarting"],
    "elk-centralizar-logs-de-servidores-y-buscar-un-error-en-kibana": ["elk-no-logs"],
    "hyper-v-crear-vm-conmutador-virtual-puntos-de-control-y-exportar": ["hyperv-checkpoint-disk"],
    "ndes-y-cloud-pki-certificados-a-los-dispositivos-desde-intune": ["ndes-wifi-cert"],
    "ubuntu-landscape-registrar-la-flota-y-parchear-por-grupos-con-ventana": ["landscape-patch-window"],
    "vsphere-vcenter-crear-vm-snapshots-con-caducidad-y-host-en-mantenimiento": ["vcenter-snapshot-aged"],
    "nutanix-ahv-para-quien-viene-de-vsphere-prism-proteccion-lcm-y-un-disco-caido": ["nutanix-disk-failed"],
    "microsoft-purview-etiquetas-de-confidencialidad-retencion-dlp-y-un-documento-cifrado-que-no-abre": ["purview-label-cant-open"],
    "licencias-office-365-por-perfil-con-el-service-desk-tiendas-y-oficina-central": ["o365-wrong-licence"],
    "citrix-publicar-aplicacion-clinica-y-dar-soporte-en-planta": ["citrix-clinical-app"],
    "red-hat-ajuste-de-rendimiento-de-un-servidor-critico": ["rhel-slow-io"],
    "windows-server-actualizaciones-planificadas-sin-cortar-el-servicio": ["winserver-patch-cluster", "monday-problem"],
    "lan-wan-y-wifi-conectar-plantas-y-sedes-de-varios-paises": ["wan-site-slow"],
    "sql-server-copias-y-restauracion-de-la-base-de-datos-del-erp": ["sql-restore-pit"],
    "vmware-mantenimiento-de-hosts-y-maquinas-virtuales-en-varias-plantas": ["vmware-host-maint"],
    "cisco-salas-de-comunicaciones-de-una-sede-con-sala-de-trading": ["trading-switch-loop"],
    "tanium-cliente-preguntas-parches-software-y-un-equipo-con-datos-antiguos": ["tanium-stale-endpoint"],
    "python-para-it-entorno-virtual-csv-api-informe-programado-y-un-script-que-falla": ["python-report-fails"],
    "gpo-de-seguridad-base-ntlm-llmnr-smb-laps-y-despliegue-en-piloto": ["gpo-ntlm-pilot"],
    "defender-antivirus-y-reglas-asr-de-auditoria-a-bloqueo-y-una-aplicacion-bloqueada": ["defender-asr-block"],
    "nginx-y-apache-proxy-inverso-tls-cabeceras-timeouts-y-un-502-bad-gateway": ["nginx-502"],
    "iis-sitios-enlaces-grupos-de-aplicaciones-certificados-y-un-503": ["iis-503"],
    "wordpress-en-docker-compose-copias-bastionado-y-un-plugin-que-tumba-la-web": ["wordpress-plugin-down"],
    "windows-server-cuentas-de-servicio-gmsa-tareas-programadas-y-un-servicio-que-no-arranca": ["gmsa-service-fails"],
    "iis-logs-w3c-reciclado-tiempo-de-inactividad-y-la-primera-peticion-lenta": ["iis-first-request-slow"],
    "mysql-mariadb-y-postgresql-permisos-minimos-copia-programada-restauracion-probada-y-copias-de-0-bytes": ["db-restore-test"],
    "mysql-y-mariadb-configuracion-buffer-pool-consultas-lentas-indices-replica-y-too-many-connections": ["mysql-slow-queries"],
    "powershell-remoto-winrm-invoke-command-en-lote-segundo-salto-jea-y-acceso-denegado": ["ps-remoting-double-hop"],
    "zabbix-switches-cisco-y-hp-aruba-por-snmp-descubrimiento-de-red-interfaces-y-un-switch-sin-datos": ["zabbix-switch-snmp"],
    "zabbix-windows-y-linux-a-fondo-servicios-eventlog-logs-procesos-userparameter-psk-y-un-elemento-no-soportado": ["zabbix-service-down"],
    "zabbix-fuera-de-banda-y-energia-idrac-ilo-sai-apc-vmware-proxy-de-sede-y-un-proxy-que-deja-de-enviar-datos": ["zabbix-ups-ipmi"],
    "cisco-gestion-segura-aaa-con-radius-ssh-snmpv3-syslog-ntp-y-bloqueo-tras-aaa-new-model": ["cisco-aaa-lockout"],
    "cisco-etherchannel-lacp-hsrp-relay-dhcp-y-un-miembro-del-port-channel-suspendido": ["cisco-portchannel-member"],
    "mikrotik-routeros-7-router-de-sucursal-doble-wan-wireguard-a-la-central-y-una-fibra-que-no-vuelve": ["mikrotik-wireguard"],
    "pfsense-firewall-de-oficina-interfaces-vlan-alias-reglas-nat-dns-y-un-servicio-publicado-que-no-se-ve": ["pfsense-nat-rule"],
    "opnsense-reglas-alias-grupos-suricata-ids-e-ips-y-una-alerta-que-bloquea-trafico-legitimo": ["opnsense-ips-block"],
    "freeradius-wifi-corporativa-peap-con-active-directory-acceso-a-switches-y-un-usuario-que-no-conecta": ["radius-peap-fail"],
    "asterisk-centralita-pjsip-troncal-sip-plan-de-marcacion-colas-buzon-y-llamadas-sin-audio": ["asterisk-trunk-down"],
    "auditoria-avanzada-por-gpo-tamano-de-registros-reenvio-de-eventos-wef-y-el-evento-que-no-esta": ["audit-4740-missing"],
    "active-directory-la-hora-del-dominio-emulador-de-pdc-ntp-dc-virtuales-y-un-equipo-con-seis-minutos-de-desfase": ["ad-time-skew"],
    "powershell-scripts-en-produccion-tarea-programada-firma-de-codigo-registro-avisos-y-una-tarea-que-no-termina": ["ps-unsigned-script"],
    "powercli-informes-a-csv-plantillas-especificaciones-de-personalizacion-ampliar-discos-y-consolidacion-pendiente": ["powercli-report"],
    "esxi-8-instalar-un-host-red-de-gestion-ntp-alta-en-vcenter-y-un-host-not-responding": ["esxi-not-responding"],
    "active-directory-comprobar-la-salud-dcdiag-repadmin-dns-sysvol-y-un-dc-que-no-replica": ["dc-no-replication"],
    "zabbix-en-operacion-escalados-teams-mantenimientos-por-api-ldap-housekeeping-y-tormenta-de-alertas-tras-caida-wan": ["zabbix-alert-storm"],
    "bash-primer-script-de-comprobacion-de-un-servidor": ["bash-disk-check"],
    "git-scripts-del-equipo-bajo-control-de-versiones": ["git-script-overwritten"],
    "powershell-script-de-inventario-remoto-con-csv": ["ps-inventory-csv"],
    "ubuntu-server-usuarios-ssh-firewall-y-actualizaciones": ["ubuntu-ssh-locked"],
    "windows-server-instalar-rol-parchear-y-leer-eventos": ["winserver-role-eventlog"],
    "microsoft-graph-primeras-consultas-con-powershell-y-un-informe-que-no-existe-en-el-portal": ["graph-report-mfa"],
    "solarwinds-anadir-un-nodo-afinar-una-alerta-y-leer-que-paso-antes-de-la-caida": ["solarwinds-alert-storm"],
    "pms-hotelero-soporte-interfaces-y-cargo-a-habitacion-desde-el-tpv": ["pms-room-charge"],
    "iptv-en-hotel-diagnostico-de-canales-multicast-y-televisores-de-habitacion": ["iptv-no-channels"],
    "backup-en-cinta-rotacion-gfs-custodia-y-comprobacion-de-copias": ["tape-backup-unreadable"],
    "veeam-planificar-y-probar-restauraciones-en-plantas-y-sedes": ["veeam-restore-test"],
    "conditional-access-politicas-para-una-sede-con-sala-de-trading": ["ca-trading-block"],
    "pim-acceso-just-in-time-para-administradores-de-una-sede-financiera": ["pim-role-expired"],
    "device42-inventario-de-racks-y-equipos-de-la-sala-de-comunicaciones": ["device42-rack-mismatch"],
    "intune-anillos-de-windows-update-plazos-actualizaciones-urgentes-y-un-equipo-que-no-se-parchea": ["intune-ring-stuck"],
    "idrac-e-ilo-gestion-fuera-de-banda-red-usuarios-consola-firmware-y-alertas": ["idrac-no-alerts"],
    "sai-de-la-sala-de-comunicaciones-dimensionado-pruebas-apagado-ordenado-y-un-corte-antes-de-la-apertura": ["ups-runtime-low"],
    "zabbix-monitorizar-un-restaurante-u-hotel-tpv-impresoras-de-cocina-e-internet": ["zabbix-pos-down"],
    "mikrotik-y-tp-link-omada-red-y-wifi-de-un-restaurante-u-hotel": ["omada-guest-wifi"],
    "powershell-informe-semanal-de-active-directory-inactivos-contrasenas-y-cuentas-deshabilitadas": ["ps-ad-weekly-report"],
    "idrac-e-ilo-disco-o-fuente-averiados-registros-recogida-para-el-fabricante-y-reconstruccion": ["server-psu-rma"],
    "apache-en-ubuntu-virtual-hosts-https-con-certbot-cabeceras-y-la-pagina-por-defecto": ["apache-default-page"],
    "zabbix-servidor-agente-2-plantillas-macros-dependencias-avisos-y-un-agente-no-disponible": ["zabbix-agent-unreachable"],
    "wifi-de-huespedes-en-mikrotik-hotspot-portal-cautivo-vales-y-limites": ["hotspot-vouchers"],
    "gpo-plantillas-admx-almacen-central-edge-office-instalacion-de-msi-y-directivas-que-tardan-en-aplicarse": ["gpo-msi-not-installed"],
    "switches-hp-aruba-vlan-de-voz-lldp-med-trunk-lacp-enrutamiento-y-telefonos-en-la-vlan-de-datos": ["aruba-voice-vlan"],
    "cisco-wap-y-cbw-ssid-por-vlan-wpa2-wpa3-radius-portal-de-invitados-y-clientes-sin-ip": ["wap-guest-portal"],
    "cacti-switches-y-routers-por-snmp-graficas-de-trafico-umbrales-y-un-enlace-saturado-a-las-nueve": ["cacti-graph-flat"],
    "nagios-core-objetos-plantillas-nrpe-ncpa-avisos-escalados-dependencias-y-un-falso-critical": ["nagios-flapping"],
    "escritorio-remoto-seguro-por-gpo-nla-limites-de-sesion-servidor-de-salto-restricted-admin-y-error-credssp": ["rdp-nla-denied"],
    "firewall-de-windows-por-gpo-perfiles-reglas-registro-y-una-aplicacion-que-deja-de-funcionar": ["firewall-gpo-app"],
    "gpo-google-chrome-y-firefox-plantillas-extensiones-proxy-pac-navegador-predeterminado-y-una-directiva-con-error": ["chrome-extension-gpo"],
    "ubuntu-server-netplan-vlan-y-bond-recursos-smb-y-nfs-temporizadores-systemd-y-un-montaje-que-falla-al-arrancar": ["ubuntu-nfs-mount"],
    "confluence-espacio-de-it-y-runbooks-que-se-usan": ["confluence-runbook-stale"],
    "jamf-pro-enrolar-un-mac-y-desplegar-una-politica": ["jamf-policy-not-running"],
    "pdq-y-mdt-desplegar-software-en-lote-e-instalar-windows": ["pdq-deploy-fails"],
    "sharepoint-sitio-de-equipo-permisos-y-uso-compartido": ["sharepoint-shared-everyone"],
    "icg-y-hiopos-puesta-en-marcha-de-un-tpv-red-impresoras-de-cocina-y-cierre": ["pos-kitchen-printer"],
    "cashdro-integracion-con-el-tpv-red-cobro-en-efectivo-y-arqueo": ["cashdro-close-mismatch"],
    "as400-alta-y-gestion-de-usuarios-en-ibm-i": ["as400-user-disabled"],
    "sap-soporte-a-usuarios-desde-it-sin-ser-consultor-sap": ["sap-printer-sap"],
    "microsoft-teams-rooms-salas-sobre-crestron-en-una-sede-financiera": ["crestron-room-teams"],
    "router-4g-la-conexion-de-la-tienda-cae-dos-horas-antes-de-abrir": ["store-4g-failover"],
    "windows-11-actualizaciones-que-fallan-o-se-deshacen-historial-registros-dism-sfc-y-reinicio-de-componentes": ["win-update-rollback"],
    "tp-link-archer-y-eap-sin-controlador-red-de-un-restaurante-o-tienda-y-un-datafono-que-se-desconecta": ["tplink-dhcp-clash"],
    "squid-proxy-de-oficina-acls-listas-por-categoria-kerberos-pac-y-una-web-que-no-carga": ["squid-blocked-site"],
    "usb-y-bitlocker-to-go-por-gpo-bloquear-almacenamiento-extraible-permitir-solo-cifrados-y-un-usb-que-no-deja-escribir": ["usb-blocked-camera"],
    "android-perfil-de-trabajo-intune": ["android-work-profile"],
    "iphone-ipad-enrolar-en-intune": ["iphone-no-policies"],
    "alta-de-usuario-en-retail-red-correo-y-aplicaciones-de-negocio": ["retail-new-starter"],
    "cisco-anyconnect-resolver-problemas-de-conexion-vpn-en-tiendas-y-viajes": ["anyconnect-hotel"],
    "impresoras-de-tienda-etiquetas-tickets-y-multifuncion-sin-it-en-sitio": ["store-label-printer"],
    "salas-de-videoconferencia-poly-en-la-oficina-central-aprovisionamiento-y-soporte": ["poly-room-no-camera"],
    "mdm-gestion-de-moviles-corporativos-en-plantas-y-sedes-de-varios-paises": ["mdm-lost-phone"],
    "cisco-primeros-comandos-copia-de-configuracion-y-un-puerto-err-disabled": ["net-err-disabled"],
    "cisco-vlans-troncales-router-de-la-sede-y-un-puerto-que-no-da-red": ["net-err-disabled", "net-wrong-vlan"],
    "switches-hp-aruba-vlans-copia-de-configuracion-firmware-y-puerto-a-100-mb": ["net-wrong-vlan"],
    "fortigate-politicas-con-minimo-privilegio-vpn-con-entra-id-tuneles-entre-sedes-y-un-usuario-que-no-llega": ["net-fortigate-branch"],
    "monitorizacion-desplegar-alarmas-y-responder-en-plataformas-24x7": ["net-psu-rma", "major-incident-mail"],
    "powershell-altas-masivas-en-active-directory-desde-csv-y-bajas-con-revision": ["leaver-return"],
    "active-directory-alta-usuario-grupos": ["ad-lockout", "starter-desk-ready"],
    "active-directory-directiva-de-contrasenas-pso-bloqueos-y-la-cuenta-que-se-bloquea-cada-manana": ["ad-lockout"],
    "windows-diagnostico-basico-equipo-lento-o-con-errores": ["dns-intranet", "disk-full"],
    "windows-11-diagnostico-de-red-ipconfig-test-netconnection-dns-puertos-proxy-wifi-e-internet-si-intranet-no": ["dns-intranet"],
    "impresoras-instalar-impresora-de-red-y-cola-atascada": ["print-queue"],
    "outlook-exchange-online-buzon-compartido-permisos-autorespuesta": ["shared-mailbox"],
    "outlook-exchange-online-buzon-lleno-cuotas-archivo-en-linea-y-ndr-5-2-2": ["mailbox-full"],
    "ubuntu-server-disco-lleno-journald-logrotate-y-un-servicio-que-no-arranca": ["rhel-var-full"],
    "cisco-localizar-un-equipo-descripciones-port-security-sticky-y-una-violacion-de-seguridad": ["net-err-disabled"],
    "switches-hp-aruba-localizar-equipos-por-lldp-bucles-con-loop-protect-y-port-security": ["net-wrong-vlan"],
    "intune-perfiles-y-cumplimiento-en-windows-macos-ios-android-y-dispositivo-que-no-cumple": ["intune-bitlocker"],
    "bitlocker-estado-y-clave-de-recuperacion": ["intune-bitlocker", "laptop-rma"],
    "anyconnect-instalar-y-diagnosticar-vpn": ["vpn-anyconnect"],
    "microsoft-365-asignar-y-retirar-licencias": ["m365-licence"],
    "azure-ad-connect-forzar-sincronizacion-y-objetos-que-no-pasan": ["aadc-sync"],
    "veeam-crear-un-job-comprobar-copias-y-restaurar": ["veeam-job"],
    "mecm-sccm-empaquetar-una-aplicacion-y-desplegarla": ["mecm-app"],
    "mecm-sccm-desplegar-parches-regla-automatica-ventanas-de-mantenimiento-y-un-servidor-que-no-se-parchea": ["winserver-patch-cluster"],
    "rhel-registrar-parchear-servicios-firewall-selinux": ["rhel-var-full"],
    "citrix-vdi-publicar-aplicacion-y-sesion-que-no-abre": ["citrix-session"],
    "entra-conditional-access-politicas-base-y-usuario-bloqueado": ["ca-blocked"],
    "entra-sso-saml-dar-de-alta-una-aplicacion-y-login-que-falla": ["sso-saml"],
    "linux-unir-un-servidor-a-active-directory-con-sssd": ["linux-sssd"],
    "postgresql-mysql-sql-server-tareas-de-operaciones-copia-restauracion-espacio-y-consulta-lenta": ["sql-log-full"],
    "glpi-inventario-con-glpi-agent-tickets-sla-y-un-equipo-que-deja-de-reportar": ["new-laptops-intake"],
    "teams-los-problemas-mas-comunes": ["teams-no-audio"],
    "teams-rooms-poner-en-marcha-una-sala": ["room-no-display"],
    "windows-11-perfil-temporal-o-danado-diagnostico-reparacion-y-datos-del-usuario": ["win-temp-profile"],
    "gpo-unidades-de-red-e-impresoras-con-preferencias-filtrado-y-una-unidad-que-no-aparece": ["gpo-drive-missing"],
    "intune-epm-quitar-administrador-local-y-elevar-solo-lo-necesario": ["epm-elevation"],
    "active-directory-delegar-permisos-papelera-y-quien-ha-cambiado-este-usuario": ["ad-deleted-user"],
    "dns-y-dhcp-en-windows-server-zonas-ambitos-conmutacion-y-un-equipo-sin-ip": ["dhcp-scope-full"],
    "windows-server-recursos-compartidos-y-permisos-ntfs-con-powershell-agdlp-informe-y-un-acceso-denegado": ["ntfs-access-denied"],
    "sai-apc-tarjeta-de-red-avisos-autotest-baterias-apagado-con-powerchute-y-un-corte-sin-aviso": ["ups-no-alert"],
}
def _desk_url(d, lang):
    return f"{SIM_URL}?lang={lang}#/desk/{d}"
def _pm(lang, a, b, c, lead):
    t = 'target="_blank" rel="noopener noreferrer"'
    h = "" if lang == "es" else "#en"  # clean, canonical URLs; the fragment only picks the language in doc.js
    return (f'{lead} <a href="{SIM_URL}help{h}" {t}>{a}</a> · <a href="{SIM_URL}faq{h}" {t}>{b}</a> · '
            f'<a href="{SIM_URL}tickets/{h}" {t}>{c}</a>')
_PRACTICE_MORE = ('<p class="practice-t practice-more">'
    + bi(_pm("es", "cómo funciona", "preguntas frecuentes", "todos los tickets", "Más sobre el simulador:"),
         _pm("en", "how it works", "FAQ", "all the tickets", "More about the simulator:")) + '</p>')
def practice_box(slug):
    desks = PRACTICE.get(slug, [])
    if not desks: return ""
    links = "".join(
        f'<a class="practice-desk es" href="{_desk_url(d, "es")}" target="_blank" rel="noopener noreferrer"><span>{html.escape(_DESK[d][0])}</span><span aria-hidden="true">↗</span></a>'
        f'<a class="practice-desk en" href="{_desk_url(d, "en")}" target="_blank" rel="noopener noreferrer"><span>{html.escape(_DESK[d][1])}</span><span aria-hidden="true">↗</span></a>'
        for d in desks)
    n = len(desks)
    return (f'<div class="practice"><div class="practice-bar" aria-hidden="true"><i></i><i></i><i></i><b>sysadmin-desks</b></div><div class="practice-body">'
            f'<p class="practice-kicker">{bi("Practícalo", "Practise it")}</p>'
            f'<p class="practice-h">{bi("Resuelve " + ("este ticket" if n == 1 else "estos tickets") + " en una consola simulada", "Solve " + ("this ticket" if n == 1 else "these tickets") + " in a simulated console")}</p>'
            f'<p class="practice-cmd" aria-hidden="true">PS C:\\&gt; </p>'
            f'<p class="practice-t">{bi("Investiga, arregla la causa y escribe la nota de trabajo: te puntúa al cerrar. Gratis, con tu propia cuenta.", "Investigate, fix the cause and write the work note: it is scored when you close the ticket. Free, with your own account.")}</p>'
            f'{links}'
            f'{_PRACTICE_MORE}'
            f'</div></div>')
def practice_end(slug, lang):
    # closing line of a guide: links to the public ticket pages of SysAdmin Desks (indexable), not to the app
    desks = PRACTICE.get(slug, [])
    if not desks: return ""
    i = 0 if lang == "es" else 1
    q = "" if lang == "es" else "#en"  # canonical URL; the fragment picks English in doc.js
    url = lambda d: f"{SIM_URL}en/tickets/{d}" if lang == "en" and d in SIM_EN else f"{SIM_URL}tickets/{d}{q}"
    a = [f'<a href="{url(d)}">{"«" if lang == "es" else "“"}{html.escape(_DESK[d][i])}{"»" if lang == "es" else "”"}</a>' for d in desks]
    y = " y " if lang == "es" else " and "
    lst = a[0] if len(a) == 1 else ", ".join(a[:-1]) + y + a[-1]
    if lang == "es":
        return f'<p class="practica">¿Quieres practicarlo? Resuelve {"el ticket" if len(a) == 1 else "los tickets"} {lst} en SysAdmin Desks, gratis y en el navegador.</p>\n'
    return f'<p class="practica">Want to practise it? Solve {"the ticket" if len(a) == 1 else "the tickets"} {lst} in SysAdmin Desks, free and in your browser.</p>\n'
def practice_strip(slug, lang):
    desks = PRACTICE.get(slug, [])
    if not desks: return ""
    d = desks[0]
    k, t = ("¿Prefieres practicarlo?", "Resuelve el ticket simulado") if lang == "es" else ("Rather practise it?", "Solve the simulated ticket")
    return (f'<a class="practice-strip" href="{_desk_url(d, lang)}" target="_blank" rel="noopener noreferrer"><b>{k}</b>'
            f'<span>{t} «{html.escape(_DESK[d][0 if lang == "es" else 1])}» en SysAdmin Desks ↗</span></a>\n'
            if lang == "es" else
            f'<a class="practice-strip" href="{_desk_url(d, lang)}" target="_blank" rel="noopener noreferrer"><b>{k}</b>'
            f'<span>{t} "{html.escape(_DESK[d][1])}" in SysAdmin Desks ↗</span></a>\n')

TOPIC = {t[1]: t for t in TOPICS}
TKEYS = [t[1] for t in TOPICS]
G_ORDER = sorted(GUIDES, key=lambda q: (TKEYS.index(q["topic"]), q["slug"]))
LVL_OF = {q["slug"]: TOPIC[q["topic"]][0] for q in GUIDES}
GUIDE_MAPS = extras.write_guide_maps(SITE, GUIDES)
# pages by technology and paths by role (src/tech.py): every start of a slug becomes its guide
import tech, codes
def _guide(start):
    m = [q for q in GUIDES if q["slug"].startswith(start)]
    assert len(m) == 1, f"tech.py: {start} matches {len(m)} guides"
    return m[0]
TECH_OF = {}  # guide -> the technology pages that list it, in the order of tech.TECH
for _t in tech.TECH:
    for _g in _t[9]:
        for _s in _g[4]: TECH_OF.setdefault(_guide(_s)["slug"], []).append(_t)
assert not {t[0] for t in tech.TECH + tech.PATHS} & ({q["slug"] for q in GUIDES} | set(LEVELS)), "tech.py: a key repeats a page"
def check_link(slug):
    """From a guide to its printable checklist, if it has one."""
    k = next((k for k in checklists.CHECKLISTS if slug.startswith(k[11])), None)
    return f'\n      <a class="arrow-link" href="{k[0]}.html">{bi("Checklist para imprimir", "Printable checklist")} →</a>' if k else ""
def tech_link(slug):
    """From a guide to the page of its technology."""
    if slug in KEEP_GUIDES or slug not in TECH_OF: return ""
    t = TECH_OF[slug][0]
    return "\n      " + f'<a class="arrow-link" href="{t[0]}.html">{bi(f"Todo sobre {t[1]}", f"More on {t[2]}")} →</a>'

def guide_map(q, lang):
    """The image with the steps of the guide, placed just before step 1."""
    m = GUIDE_MAPS.get((q["slug"], lang))
    if not m or q["slug"] in KEEP_GUIDES: return ""
    n = len(extras.guide_steps(q[lang]))
    alt = (f'Mapa de la guía «{extras.short_title(q, "es")}»: sus {n} pasos, en orden' if lang == "es" else
           f'Map of the guide "{extras.short_title(q, "en")}": its {n} steps, in order')
    cap = "Los pasos de esta guía, de un vistazo." if lang == "es" else "The steps of this guide at a glance."
    return (f'<figure class="g-map"><img src="../{m[0]}" alt="{html.escape(alt)}" width="{m[1]}" height="{m[2]}" loading="lazy" decoding="async">'
            f'<figcaption class="small muted">{cap}</figcaption></figure>\n')

def guide_toc(h, lang):
    """Gives every h2 of a guide an id taken from its text (without the step number, so links survive a reorder)
    and puts a closed list of contents at the top."""
    items, used = [], set(TOC_RESERVED)
    def head(m):
        text = re.sub(r"<[^>]+>", "", m.group(1))
        t = unicodedata.normalize("NFKD", re.sub(r"^\d+\.\s*", "", html.unescape(text))).encode("ascii", "ignore").decode().lower()
        words, base = re.findall(r"[a-z0-9]+", t), ""
        for w in words:
            if base and len(base) + len(w) >= 60: break
            base += ("-" if base else "") + w
        base = base or "paso"; i, n = base, 2
        while i in used: i = f"{base}-{n}"; n += 1
        used.add(i); items.append((i, text))
        return f'<h2 id="{i}">{m.group(1)}</h2>'
    h = re.sub(r"<h2>(.*?)</h2>", head, h, flags=re.S)
    if len(items) < 4: return h
    lis = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in items)
    label, count = pick(lang, "Contenido", "Contents"), pick(lang, "apartados", "sections")
    return f'<details class="g-toc"><summary>{label} <span>{len(items)} {count}</span></summary><nav aria-label="{label}"><ul>{lis}</ul></nav></details>\n{h}'

TOC_RESERVED = {"main", "top", "menu", "comments", "contacto"}

def guide_body(q, lang):
    h = gmd(q[lang], lang)
    fig = guide_map(q, lang)
    h = h.replace("<h2>1. ", fig + "<h2>1. ", 1) if fig and "<h2>1. " in h else h
    return h if q["slug"] in KEEP_GUIDES else guide_toc(h, lang)

for i, q in enumerate(G_ORDER):
    t = TOPIC[q["topic"]]
    L = LEVELS[t[0]]
    same = [x for x in G_ORDER if LVL_OF[x["slug"]] == t[0]]
    j = same.index(q)
    prev = same[j - 1] if j > 0 else None
    nxt = same[j + 1] if j + 1 < len(same) else None
    def gnav(x, label_es, label_en, cls):
        if not x: return "<span></span>"
        return f'<a class="post-nav-link {cls}" href="{x["slug"]}.html"><span class="label muted">{bi(label_es, label_en)}</span><span>{bi(html.escape(x["title_es"]), html.escape(x["title_en"]))}</span></a>'
    meta = f'{bi(L["n_es"], L["n_en"])} · {bi(html.escape(t[2]), html.escape(t[3]))} · {bi(str(minutes(q["es"])) + " min", str(minutes(q["en"])) + " min read")} · {bi("Actualizado", "Updated")} {fdate(q.get("updated") or q["date"])}'
    body = page_hero(f'<a href="../guias.html">{bi("Guías", "Guides")}</a> · <a href="{L["key"]}.html">{bi(L["n_es"], L["n_en"])}</a>',
                     bi(html.escape(q["title_es"]), html.escape(q["title_en"])),
                     bi(html.escape(q["dek_es"]), html.escape(q["dek_en"])), f'<p class="label post-meta">{meta}</p>').replace('class="page-hero"', 'class="page-hero post-hero"', 1) + f"""

<section class="section post">
  <div class="wrap post-grid">
    <article class="prose guide">
      <div class="es" lang="es">
{practice_strip(q["slug"], "es")}{guide_body(q, "es")}
{practice_end(q["slug"], "es")}{sources_html(q["slug"], "es")}<p>¿Falta algo o en tu entorno es distinto? <a href="../about.html#contacto">Escríbeme</a> y lo corrijo.</p>
      </div>
      <div class="en" lang="en">
{practice_strip(q["slug"], "en")}{guide_body(q, "en")}
{practice_end(q["slug"], "en")}{sources_html(q["slug"], "en")}<p>Is something missing, or different in your environment? <a href="../about.html#contacto">Get in touch</a> and I'll fix it.</p>
      </div>
      <div class="news-box">
        <p class="label kicker">Tech Career Lab · newsletter</p>
        <p class="news-box-t">{bi("¿Te ha servido? Cada dos semanas envío una idea práctica para perfiles IT: LinkedIn, proyectos, networking y procesos de selección.", "Found this useful? Every two weeks I send one practical idea for IT professionals: LinkedIn, projects, networking and hiring processes.")}</p>
        <a class="btn" href="../recursos.html">{bi("Apúntate y llévate las 33 ideas", "Sign up and get the 33 ideas")} →</a>
      </div>
      {author_box(guide=True) if q["slug"] not in KEEP_GUIDES else ""}
      {comments_html("guias/" + q["slug"])}
    </article>
    <aside class="post-aside">
      <p class="label muted">{bi("Esta guía", "This guide")}</p>
      <p class="repo-name">{bi(L["n_es"], L["n_en"])} · {bi(html.escape(t[2]), html.escape(t[3]))}</p>
      <p class="muted small">{bi("Los ejemplos (dominios, usuarios, nombres) son ficticios. Las ventanas y terminales están simuladas para la guía.", "The examples (domains, users, names) are fictional. The windows and terminals are simulated for the guide.")}</p>
      {guide_facts(q) if q["slug"] not in KEEP_GUIDES else ""}
      <a class="arrow-link" href="{L["key"]}.html">{bi("Todas las guías del " + L["n_es"], "All " + L["n_en"] + " guides")} →</a>{tech_link(q["slug"])}{check_link(q["slug"])}
      {practice_box(q["slug"])}
      <p class="share-msg small muted" role="status" aria-live="polite"></p>
    </aside>
  </div>
  {related_for_guide(q["topic"], q["slug"])}
  <div class="wrap post-nav">
    {gnav(prev, "Anterior", "Previous", "prev")}
    {gnav(nxt, "Siguiente", "Next", "next")}
  </div>
</section>"""
    sizes[f"guias/{q['slug']}.html"] = write(f"guias/{q['slug']}.html", layout(R="../", path=f"guias/{q['slug']}.html", active="guides",
        title_en=q.get("seo_title_en") or f'{q["title_en"]} · Iñigo González',
        title_es=q.get("seo_title_es") or f'{q["title_es"]} · Iñigo González',
        desc=q.get("seo_desc") or q["dek_en"], desc_es=q.get("seo_desc_es") or desc_cut(q["dek_es"]), body=body, og_type="article", og_image=OG_G[L["key"]],
        ld=lambda l, q=q, t=t, L=L: [{"@type": "TechArticle", "headline": pick(l, q["title_es"], q["title_en"]), "alternativeHeadline": pick(l, q["title_en"], q["title_es"]),
             "description": pick(l, q["dek_es"], q["dek_en"]),
             "datePublished": q["date"], "dateModified": q.get("updated") or q["date"], "inLanguage": l,
             **({"citation": [{"@type": "WebPage", "name": pick(l, a, b), "url": u} for _, u, a, b in guide_sources(q["slug"])]} if guide_sources(q["slug"]) else {}), "proficiencyLevel": "Beginner" if t[0] == "nivel-1" else "Expert",
             **({"image": SITE_URL + GUIDE_MAPS[(q["slug"], l)][0]} if (q["slug"], l) in GUIDE_MAPS and q["slug"] not in KEEP_GUIDES else {}),
             "url": lurl(f'guias/{q["slug"]}.html', l), "mainEntityOfPage": lurl(f'guias/{q["slug"]}.html', l),
             "author": PERSON_REF, "publisher": PERSON_REF, "publishingPrinciples": lurl("guias.html", l) + "#como-se-hacen", "articleSection": pick(l, t[2], t[3])},
            crumbs((HOME, ""), (("Guías", "Guides"), "guias.html"), ((L["n_es"], L["n_en"]), f'guias/{L["key"]}.html'),
                   ((q["title_es"], q["title_en"]), f'guias/{q["slug"]}.html'), lang=l)]))

# one index page per level: one block per topic with its guides
def topic_block(t):
    gs = [q for q in G_ORDER if q["topic"] == t[1]]
    items = "".join(f'<li><a href="{q["slug"]}.html">{bi(html.escape(q["title_es"]), html.escape(q["title_en"]))}</a>'
                    f'<span class="muted small">{bi(html.escape(q["dek_es"]), html.escape(q["dek_en"]))}</span></li>' for q in gs)
    n = bi(f"{len(gs)} guía" + ("s" if len(gs) != 1 else ""), f"{len(gs)} guide" + ("s" if len(gs) != 1 else ""))
    return (f'      <div class="guide-level reveal" id="{t[1]}"><p class="label kicker">{n}</p><h3>{bi(html.escape(t[2]), html.escape(t[3]))}</h3>'
            f'<p class="muted small">{bi(html.escape(t[4]), html.escape(t[5]))}</p><ul class="guide-topics guide-list">{items}</ul></div>')
for lk, L in LEVELS.items():
    lt = [t for t in TOPICS if t[0] == lk]
    lg = [q for q in G_ORDER if LVL_OF[q["slug"]] == lk]
    if not lg: continue
    others = [LEVELS[k] for k in LEVELS if k != lk and any(LVL_OF[q["slug"]] == k for q in G_ORDER)]
    other_links = " · ".join(f'<a class="arrow-link" href="{o["key"]}.html">{bi(o["n_es"] + ": " + o["t_es"], o["n_en"] + ": " + o["t_en"])} →</a>' for o in others)
    lbody = page_hero(f'<a href="../guias.html">{bi("Guías", "Guides")}</a> · {bi(L["n_es"], L["n_en"])}',
        bi(L["h_es"], L["h_en"]), bi(L["l_es"], L["l_en"]),
        f'<p class="label post-meta">{bi(str(len(lg)) + " guías · ES/EN · ejemplos ficticios", str(len(lg)) + " guides · ES/EN · fictional examples")}</p>') + f"""

<section class="section">
  <div class="wrap">
    <h2 class="sr-only">{bi("Temas y guías", "Topics and guides")}</h2>
    <div class="guide-levels three">
{chr(10).join(topic_block(t) for t in lt)}
    </div>
    <div class="numbers-head reveal u-mt34">
      <div>
        <p class="label kicker">{bi("Cómo están hechas", "How they are made")}</p>
        <h2 class="h2 sm">{bi("Terminales y ventanas<br>simuladas.", "Simulated terminals<br>and windows.")}</h2>
      </div>
    </div>
    <p class="lede reveal">{bi("Las guías no llevan capturas de sistemas reales: los terminales y las ventanas que ves son simulaciones con nombres, dominios y usuarios ficticios. Los comandos sí son los de verdad, y cada terminal tiene un botón para copiarlos.",
                               "The guides carry no screenshots of real systems: the terminals and windows you see are simulations with fictional names, domains and users. The commands are the real ones, and every terminal has a button to copy them.")}</p>
    <p class="reveal u-mt22">{other_links}{" · " if other_links else ""}<a class="arrow-link" href="../guias.html">{bi("Todos los niveles", "All levels")} →</a></p>
  </div>
</section>"""
    sizes[f"guias/{lk}.html"] = write(f"guias/{lk}.html", layout(R="../", path=f"guias/{lk}.html", active="guides",
        title_en=L.get("seo_title_en") or (f'{L["t_en"]} · IT guides · Iñigo González' if L["key"].startswith("sector") else f'{L["n_en"]} · {L["t_en"]} · IT guides · Iñigo González'),
        title_es=L.get("seo_title_es") or (f'{L["t_es"]} · Guías IT · Iñigo González' if L["key"].startswith("sector") else f'{L["n_es"]} · {L["t_es"]} · Guías IT · Iñigo González'),
        desc=L["seo"], desc_es=L["seo_es"], og_image=OG_G[L["key"]],
        body=lbody, ld=lambda l, L=L, lk=lk, lg=lg: [{"@type": "CollectionPage", "@id": lurl(f"guias/{lk}.html", l), "url": lurl(f"guias/{lk}.html", l),
                         "name": pick(l, f'{L["n_es"]} · {L["t_es"]}', f'{L["n_en"]} · {L["t_en"]}'), "inLanguage": l, "isPartOf": {"@id": SITE_URL + "#website"},
                         "hasPart": [{"@type": "TechArticle", "headline": pick(l, q["title_es"], q["title_en"]), "url": lurl(f'guias/{q["slug"]}.html', l)} for q in lg]},
                        crumbs((HOME, ""), (("Guías", "Guides"), "guias.html"), ((L["n_es"], L["n_en"]), f"guias/{lk}.html"), lang=l)]))

# guias/intune.html, guias/active-directory.html…: the guides of one technology in reading order; guias/empieza-*.html: a path by role
def _summary(q, l):
    return (q.get("seo_desc") or q["dek_en"]) if l == "en" else (q.get("seo_desc_es") or q["dek_es"])
def _ticket(slug, d=None):
    """Link to the public page of the first simulator ticket of a guide."""
    d = (PRACTICE.get(slug) or [""])[0] if d is None else d
    if not d: return ""
    en = f"{SIM_URL}en/tickets/{d}" if d in SIM_EN else f"{SIM_URL}tickets/{d}#en"
    return bi(f'<a href="{SIM_URL}tickets/{d}" target="_blank" rel="noopener">{html.escape(_DESK[d][0])} ↗</a>', f'<a href="{en}" target="_blank" rel="noopener">{html.escape(_DESK[d][1])} ↗</a>')
def _t_row(q, text, extra=""):
    mins = bi(f"{minutes(q['es'])} min", f"{minutes(q['en'])} min")
    return (f'<li><h3><a href="{q["slug"]}.html">{bi(*(html.escape(extras.short_title(q, l)) for l in ("es", "en")))}</a> <span class="t-min">{mins}</span></h3>'
            f'<p>{text}</p>{extra}</li>')
def _t_page(t, kind, body, guides, meta, names):
    others = " · ".join(f'<a href="{o[0]}.html">{bi(html.escape(o[1]), html.escape(o[2]))}</a>' for o in names if o[0] != t[0])
    k = bi("Por tecnología", "By technology") if kind == "tech" else bi("Empieza aquí", "Start here")
    anchor = "por-tecnologia" if kind == "tech" else "empieza-aqui"
    h1 = bi(f"Guías de {t[1]}, en orden", f"{t[2]} guides, in order") if kind == "tech" else bi(f"{t[1]}: por dónde empezar", f"{t[2]}: where to start")
    pbody = page_hero(f'<a href="../guias.html">{bi("Guías", "Guides")}</a> · <a href="../guias.html#{anchor}">{k}</a>', h1, bi(html.escape(t[7]), html.escape(t[8])),
        f'<p class="label post-meta">{meta}</p>').replace('class="page-hero"', 'class="page-hero post-hero"', 1) + f"""

<section class="section">
  <div class="wrap t-page">
{body}
    <section class="t-group"><h2>{bi("Otras tecnologías", "Other technologies") if kind == "tech" else bi("Otras rutas", "Other routes")}</h2><p class="t-more">{others}</p>
    <p><a class="arrow-link" href="../guias.html">{bi("Todas las guías", "All the guides")} →</a></p></section>
  </div>
</section>"""
    path = f"guias/{t[0]}.html"
    sizes[path] = write(path, layout(R="../", path=path, active="guides", title_en=f"{t[4]} · Iñigo González", title_es=f"{t[3]} · Iñigo González", desc=t[6], desc_es=t[5], body=pbody,
        ld=lambda l: [{"@type": "CollectionPage", "@id": lurl(path, l), "url": lurl(path, l), "name": pick(l, t[3], t[4]), "inLanguage": l, "author": PERSON_REF, "isPartOf": {"@id": SITE_URL + "#website"},
                       "mainEntity": {"@type": "ItemList", "itemListOrder": "https://schema.org/ItemListOrderAscending", "numberOfItems": len(guides),
                                      "itemListElement": [{"@type": "ListItem", "position": i, "name": extras.short_title(q, l), "url": lurl(f'guias/{q["slug"]}.html', l)} for i, q in enumerate(guides, 1)]}},
                      crumbs((HOME, ""), (("Guías", "Guides"), "guias.html"), ((t[1], t[2]), path), lang=l)]))
_POST_N = {p["n"]: p for p in POSTS}
_CODE_AREA = {g[0]: g for g in codes.GROUPS}
def _nmeta(guides):
    n = len(guides); m = lambda l: sum(minutes(q[l]) for q in guides)
    return bi(f"{n} guías · {m('es')} min de lectura", f"{n} guides · {m('en')} min read")
for t in tech.TECH:
    seen, out = [], []
    nav = "".join(f'<li><a href="#g{i}">{bi(html.escape(g[0]), html.escape(g[1]))}</a></li>' for i, g in enumerate(t[9], 1))
    for i, (hes, hen, wes, wen, starts) in enumerate(t[9], 1):
        gs = [_guide(x) for x in starts]; seen += gs
        out.append(f'    <section class="t-group" id="g{i}"><h2>{bi(html.escape(hes), html.escape(hen))}</h2><p class="t-why">{bi(html.escape(wes), html.escape(wen))}</p>'
                   f'<ol class="t-list">{"".join(_t_row(q, bi(*(html.escape(_summary(q, l)) for l in ("es", "en")))) for q in gs)}</ol></section>')
    assert len({q["slug"] for q in seen}) == len(seen), f"tech.py: {t[0]} repeats a guide"
    desks = list(dict.fromkeys(d for q in seen for d in PRACTICE.get(q["slug"], [])[:1]))
    if desks:
        out.append(f'    <section class="t-group" id="tickets"><h2>{bi("Practícalo en el simulador", "Practise it in the simulator")}</h2>'
                   f'<p class="t-why">{bi("Tickets de SysAdmin Desks sobre lo que explican estas guías. Gratis.", "SysAdmin Desks tickets on what these guides explain. Free.")}</p>'
                   f'<ul class="t-links">{"".join(f"<li>{_ticket(None, d)}</li>" for d in desks)}</ul></section>')
        nav += f'<li><a href="#tickets">{bi("Tickets para practicar", "Tickets to practise")}</a></li>'
    slugs = {q["slug"] for q in seen}
    areas = []
    for k in t[11]:
        cs = [c[0] for c in _CODE_AREA[k][5] if any(x.startswith(c[6]) for x in slugs)]
        if cs: areas.append(f'<li><a href="../error-codes.html#{k}">{bi(html.escape(_CODE_AREA[k][1]), html.escape(_CODE_AREA[k][2]))}</a> <span class="t-codes">{" ".join(f"<code>{c}</code>" for c in cs)}</span></li>')
    if areas:
        out.append(f'    <section class="t-group" id="codes"><h2>{bi("Códigos y eventos que resuelven", "Codes and events they solve")}</h2><ul class="t-links">{"".join(areas)}</ul></section>')
        nav += f'<li><a href="#codes">{bi("Códigos y eventos", "Codes and events")}</a></li>'
    tools = "".join(f'<li><a href="../blog/{p["repo"]}.html">{bi(*(html.escape(extras.short_title(p, l)) for l in ("es", "en")))}</a></li>' for p in (_POST_N[n] for n in t[10].split()))
    out.append(f'    <section class="t-group" id="tools"><h2>{bi("Herramientas de código abierto", "Open-source tools")}</h2>'
               f'<p class="t-why">{bi("Hechas por mí, con datos de ejemplo ficticios.", "Built by me, with fictional sample data.")}</p><ul class="t-links">{tools}</ul></section>')
    nav += f'<li><a href="#tools">{bi("Herramientas", "Tools")}</a></li>'
    _t_page(t, "tech", f'    <ul class="c-nav">{nav}</ul>\n' + "\n".join(out), seen, _nmeta(seen), tech.TECH)
for t in tech.PATHS:
    steps = [(_guide(a), es, en, d) for a, es, en, d in t[9]]
    rows = ""
    for q, es, en, d in steps:
        tk = _ticket(q["slug"], d)
        rows += _t_row(q, bi(html.escape(es), html.escape(en)), f'<p class="t-ticket">{bi("Practícalo:", "Practise it:")} {tk}</p>' if tk else "")
    _t_page(t, "path", f'    <ol class="t-list t-steps">{rows}</ol>', [x[0] for x in steps], _nmeta([x[0] for x in steps]), tech.PATHS)

def _k_page(k):
    """A printable checklist: tick boxes in plain HTML, print styles in style.css, buttons in assets/checklist.js."""
    key, nes, nen, tes, ten, des, den, les, len_, kes, ken, start, tool, fields, groups = k
    q = _guide(start); path = f"guias/{key}.html"
    secs = {l: {re.match(r"\d+", t).group(): i for i, t in re.findall(r'<h2 id="([^"]+)">(\d+\..*?)</h2>', guide_toc(gmd(q[l], l), l))} for l in LANGS}
    e, out, n = html.escape, [], sum(len(g[3]) for g in groups)
    for hes, hen, sec, items in groups:
        rows = "".join(f'<li><label><input type="checkbox"><span><span class="k-t">{bi(e(a), e(b))}</span>' + (f"<code>{e(c)}</code>" if c else "")
                       + f'<span class="k-ok">{bi("Bien si: " + e(oa), "Right if: " + e(ob))}</span></span></label></li>' for a, b, c, oa, ob in items)
        why = bi(*(f'<a class="k-more" href="{q["slug"]}.html#{secs[l][str(sec)]}">{t}</a>' for l, t in (("es", "Cómo se hace, paso a paso"), ("en", "How to do it, step by step"))))
        out.append(f'<section class="t-group"><h2>{bi(e(hes), e(hen))}</h2><p class="t-why k-more">{why}</p><ul class="k-list">{rows}</ul></section>')
    p = _POST_N[tool]
    others = "".join(f'<li><a href="{o[0]}.html">{bi("Checklist: " + e(o[1]), "Checklist: " + e(o[2]))}</a></li>' for o in checklists.CHECKLISTS if o[0] != key)
    body = page_hero(f'<a href="../guias.html">{bi("Guías", "Guides")}</a> · {bi(e(kes), e(ken))}', bi(e(tes), e(ten)), bi(e(les), e(len_)),
        f'<p class="label post-meta">{bi(f"{n} comprobaciones", f"{n} checks")} · {fdate(CHECK_DATE)}</p>').replace('class="page-hero"', 'class="page-hero post-hero"', 1) + f"""

<section class="section">
  <div class="wrap t-page k-page">
    <div class="k-bar" id="kbar" hidden><button class="btn" id="kprint" type="button">{bi("Imprimir o guardar en PDF", "Print or save as PDF")}</button><button class="k-clear" id="kclear" type="button">{bi("Desmarcar todo", "Clear all")}</button><p class="k-stat" id="kstat" role="status" aria-live="polite"></p></div>
    <ul class="k-fields">{"".join(f"<li>{bi(e(a), e(b))}</li>" for a, b in fields)}</ul>
    {chr(10).join(out)}
    <section class="t-group"><h2>{bi("Notas y tickets", "Notes and tickets")}</h2><div class="k-notes"></div></section>
    <section class="t-group k-more"><h2>{bi("De dónde sale", "Where it comes from")}</h2><p class="t-why">{bi("Las casillas no se guardan al cerrar la página: si quieres conservarla, imprímela o guárdala en PDF.", "The ticks are not kept when you close the page: to keep it, print it or save it as a PDF.")}</p>
    <ul class="t-links"><li><a href="{q["slug"]}.html">{bi(*(e(extras.short_title(q, l)) for l in ("es", "en")))}</a> · {bi("la guía completa", "the full guide")}</li><li><a href="../blog/{p["repo"]}.html">{bi(*(e(extras.short_title(p, l)) for l in ("es", "en")))}</a> · {bi("la herramienta que lo comprueba por ti", "the tool that checks it for you")}</li>{others}</ul></section>
  </div>
</section>
<script src="../assets/checklist.js" defer></script>"""
    sizes[path] = write(path, layout(R="../", path=path, active="guides", title_en=f"{ten} · Iñigo González", title_es=f"{tes} · Iñigo González", desc=den, desc_es=des, body=body,
        ld=lambda l: [{"@type": "ItemList", "@id": lurl(path, l), "url": lurl(path, l), "name": pick(l, tes, ten), "inLanguage": l, "author": PERSON_REF, "numberOfItems": n,
                       "itemListElement": [{"@type": "ListItem", "position": i, "name": pick(l, x[0], x[1])} for i, x in enumerate((x for g in groups for x in g[3]), 1)]},
                      crumbs((HOME, ""), (("Guías", "Guides"), "guias.html"), ((tes, ten), path), lang=l)]))
for k in checklists.CHECKLISTS: _k_page(k)

# legal pages (legal notice, terms); privacidad.html stays hand-written
import legal
for path, kw in legal.PAGES.items():
    sizes[path] = write(path, legal.shell(path=path, **kw))

# 404: GitHub Pages serves /404.html for any missing URL, at that URL, so every link is root-absolute (R="/")
nf_latest = "\n".join(f'      <a class="link-btn" href="/blog/{q["repo"]}.html"><span>{bi(html.escape(q["title_es"]), html.escape(q["title_en"]))}</span><span aria-hidden="true">→</span></a>' for q in POSTS_SORTED[:3])
nf_body = page_hero("404", bi("Esta página<br>no existe.", "This page<br>doesn't exist."),
    bi("Puede que el enlace sea antiguo o tenga una errata. Estos caminos sí funcionan:", "The link may be old or have a typo. These ones work:")) + f'''

<section class="section links-section">
  <div class="wrap links-list">
      <a class="link-btn" href="/"><span>{bi("Inicio", "Home")}</span><span aria-hidden="true">→</span></a>
      <a class="link-btn" href="/blog/"><span>{bi("Blog: labs y herramientas", "Blog: labs & tools")}</span><span aria-hidden="true">→</span></a>
{nf_latest}
      <a class="link-btn" href="/about.html#contacto"><span>{bi("Contacto", "Contact")}</span><span aria-hidden="true">→</span></a>
  </div>
</section>'''
sizes["404.html"] = write("404.html", layout(R="/", path="404.html", active="", title_en="Page not found · Iñigo González",
    title_es="Página no encontrada · Iñigo González", desc="This page doesn't exist.", desc_es="Esta página no existe.", body=nf_body, robots="noindex", single=True))

# sitemap.xml + robots.txt: every indexable page (not noindex, not redirects); lastmod = post date, or the newest
# post date for pages that list posts, so the file only changes when content does
for _k in sources.SOURCES:
    assert sum(q["slug"].startswith(_k) for q in GUIDES) == 1, f"sources.py: {_k} must match one guide"
# error-codes.html: every code and event ID the guides explain, in one table that filters in the browser (assets/codes.js)
import codes
_CODES_SKIP = {"what-you-ll-get", "what-you-will-achieve", "before-you-start", "next-steps", "que-vas-a-conseguir", "antes-de-empezar", "siguientes-pasos"}
def _codes_page():
    n, used = 0, {}
    def guide_of(code, start):
        m = [q for q in GUIDES if q["slug"].startswith(start)]
        assert len(m) == 1, f"codes.py: {code}: {start} matches {len(m)} guides"
        q = m[0]
        for l in LANGS: assert re.search(rf"(?<![0-9a-z]){re.escape(code.lower())}(?![0-9a-z])", q[l].lower()), f"codes.py: {q['slug']} ({l}) does not name {code}"
        return q
    def anchor(q, code, l):
        """The section that explains the code: one with the code in a table first, then the one that names it most. None if only the intro or the closing links name it."""
        if q["slug"] in KEEP_GUIDES: return ""
        best, hit = "", 0
        for i, body in re.findall(r'<h2 id="([^"]+)">(.*?)(?=<h2 id=|$)', guide_toc(gmd(q[l], l), l), flags=re.S):
            if i in _CODES_SKIP: continue
            pat = rf"(?<![0-9a-z]){re.escape(code.lower())}(?![0-9a-z])"
            c = 100 * bool(re.search(pat, " ".join(re.findall(r"<td>(.*?)</td>", body, flags=re.S)).lower())) + len(re.findall(rf"(?<![0-9a-z]){re.escape(code.lower())}(?![0-9a-z])", re.sub(r"<[^>]+>", " ", body).lower()))
            if c > hit: best, hit = i, c
        # named only in the intro or the closing links: the code does not belong here
        assert best, f"codes.py: {q['slug']} ({l}) names {code} but no section explains it"
        return "#" + best if best else ""
    secs, seen = [], set()
    for key, tes, ten, des, den, rows in codes.GROUPS:
        trs = []
        for code, alt, mes, men, ses, sen, start in rows:
            assert (key, code) not in seen, f"codes.py: {code} twice"; seen.add((key, code)); n += 1
            q = guide_of(code, start)
            link = bi(*(f'<a href="guias/{q["slug"]}.html{anchor(q, code, l)}">{html.escape(extras.short_title(q, l))}</a>' for l in ("es", "en")))
            find = html.escape(f"{code} {alt}".lower(), quote=True)
            more = f'<span class="c-alt">{html.escape(alt)}</span>' if alt else ""
            trs.append(f'<tr data-c="{find}"><th scope="row"><code>{code}</code>{more}</th><td><strong>{bi(html.escape(mes), html.escape(men))}</strong> {bi(html.escape(ses), html.escape(sen))}</td><td>{link}</td></tr>')
        secs.append(f'<section class="c-group" id="{key}"><h2>{bi(html.escape(tes), html.escape(ten))}</h2><p class="small muted">{bi(html.escape(des), html.escape(den))}</p>'
                    f'<table class="c-table"><thead><tr><th scope="col">{bi("Código", "Code")}</th><th scope="col">{bi("Qué significa y por dónde empezar", "What it means and where to start")}</th><th scope="col">{bi("Guía", "Guide")}</th></tr></thead><tbody>{"".join(trs)}</tbody></table></section>')
    nav = "".join(f'<li><a href="#{k}">{bi(html.escape(a), html.escape(b))}</a></li>' for k, a, b, *_ in codes.GROUPS)
    body = page_hero(f'<a href="guias.html">{bi("Guías", "Guides")}</a>', bi("Códigos de error e ID de evento de Windows, Intune y Active Directory", "Windows, Intune and Active Directory error codes and event IDs"),
        bi(f"{n} códigos explicados en una línea: qué significan, por dónde empezar y la guía que los resuelve.", f"{n} codes explained in one line: what they mean, where to start and the guide that solves them.")).replace('class="page-hero"', 'class="page-hero post-hero"', 1) + f"""

<section class="section">
  <div class="wrap c-page">
    <form class="search-form" id="cform" role="search" hidden>
      <label class="skip" for="cq">{bi("Buscar un código", "Search for a code")}</label>
      <input id="cq" name="q" type="search" autocomplete="off" spellcheck="false" maxlength="60" placeholder="[es]Pega un código: 0x80070643, 1603, 4740…[en]Paste a code: 0x80070643, 1603, 4740…">
    </form>
    <p class="small muted" id="cstat" role="status" aria-live="polite" hidden></p>
    <ul class="c-nav">{nav}</ul>
{chr(10).join(secs)}
    <p>{bi("¿Falta el código que buscas? <a href='about.html#contacto'>Escríbeme</a> y lo añado con su guía, o <a href='search.html'>busca en toda la web</a>.", "Is the code you need missing? <a href='about.html#contacto'>Get in touch</a> and I'll add it with its guide, or <a href='search.html'>search the whole site</a>.")}</p>
  </div>
</section>
<script src="assets/codes.js" defer></script>"""
    return n, body
N_CODES, _codes_body = _codes_page()
sizes["error-codes.html"] = write("error-codes.html", layout(R="", path="error-codes.html", active="guides",
    title_en="Windows & Intune error codes and event IDs · Iñigo González", title_es="Códigos de error y eventos de Windows · Iñigo González",
    desc=f"{N_CODES} Windows, Intune, Entra ID and Active Directory error codes and event IDs: what each one means, where to start and the guide that solves it.",
    desc_es=f"{N_CODES} códigos de error e ID de evento de Windows, Intune, Entra ID y Active Directory: qué significan, por dónde empezar y la guía que los resuelve.",
    body=_codes_body, ld=lambda l: [{"@type": "CollectionPage", "url": lurl("error-codes.html", l), "inLanguage": l, "name": pick(l, "Códigos de error e ID de evento", "Error codes and event IDs"), "author": PERSON_REF, "isPartOf": {"@id": SITE_URL + "#website"}},
        crumbs((HOME, ""), (("Guías", "Guides"), "guias.html"), (("Códigos de error", "Error codes"), "error-codes.html"), lang=l)]))

# search: a page with a box and its results, filled in the browser from assets/search-<lang>.json
sizes["search.html"] = write("search.html", layout(R="", path="search.html", active="", noindex=True,
    title_en="Search · Iñigo González", title_es="Buscar · Iñigo González",
    desc="Search the IT guides and the tools of the blog.", desc_es="Busca en las guías de IT y en las herramientas del blog.",
    body=page_hero(bi("Buscar", "Search"), bi("Busca en las guías y en el blog", "Search the guides and the blog"),
                   bi(f"{len(GUIDES)} guías y {len(POSTS)} artículos. La búsqueda se hace en tu navegador: no se envía nada.",
                      f"{len(GUIDES)} guides and {len(POSTS)} posts. The search runs in your browser: nothing is sent anywhere.")) + f"""

<section class="section">
  <div class="wrap">
    <form class="search-form" id="sform" role="search" action="search.html" method="get">
      <label class="skip" for="sq">{bi("Buscar", "Search")}</label>
      <input id="sq" name="q" type="search" autocomplete="off" spellcheck="false" maxlength="120" placeholder="[es]Por ejemplo: perfil temporal, BitLocker, 0x80070005[en]For example: temp profile, BitLocker, 0x80070005">
      <button class="btn" type="submit">{bi("Buscar", "Search")}</button>
    </form>
    <p class="small muted" id="sstat" role="status" aria-live="polite">{bi("El buscador necesita JavaScript. Sin él, usa el índice de <a href='guias.html'>guías</a> o el <a href='blog/'>blog</a>.", "The search needs JavaScript. Without it, use the <a href='guias.html'>guides</a> index or the <a href='blog/'>blog</a>.")}</p>
    <ol class="search-res" id="sres"></ol>
  </div>
</section>
<script src="assets/search.js" defer></script>"""))
_topic_name = lambda q, lang="en": TOPIC[q["topic"]][3 if lang == "en" else 2]
extras.write_search(SITE, POSTS, GUIDES, _topic_name, extra=lambda i: [{"u": f"guias/{t[0]}.html", "k": "g", "t": t[4 - i], "a": t[2 - i], "s": ["By technology", "Por tecnología"][i] if t in tech.TECH else ["Start here", "Empieza aquí"][i],
                    "d": t[6 - i], "h": ""} for t in tech.TECH + tech.PATHS] + [{"u": f"guias/{k[0]}.html", "k": "g", "t": k[4 - i], "a": k[2 - i], "s": ["Printable checklist", "Lista para imprimir"][i], "d": k[6 - i], "h": ""} for k in checklists.CHECKLISTS])
extras.write_feeds(SITE, POSTS, GUIDES, SITE_URL)
extras.write_llms(SITE, POSTS, GUIDES, SITE_URL, _topic_name, tech.TECH + tech.PATHS + checklists.CHECKLISTS)

NOINDEX = {"404.html", "asesoria.html", "privacidad.html", "search.html"} | set(legal.PAGES)
NOINDEX |= {lpath(r, "es") for r in NOINDEX}
newest = max(q["date"] for q in POSTS)
# optional "updated" (YYYY-MM-DD) on a post or guide: set it when its description, related links or text change, so lastmod moves
post_date = {f'blog/{q["repo"]}.html': q.get("updated") or q["date"] for q in POSTS}
post_date.update({f'guias/{q["slug"]}.html': q.get("updated") or q["date"] for q in GUIDES})
assert all(re.fullmatch(r"\d{4}-\d{2}-\d{2}", q["updated"]) and q["updated"] >= q["date"] for q in POSTS + GUIDES if q.get("updated")), "bad updated date"
post_date["guias.html"] = max(["2026-12-24"] + [q["date"] for q in GUIDES])
post_date["error-codes.html"] = "2026-12-26"  # move it when src/codes.py changes
for _t in tech.TECH: post_date[f"guias/{_t[0]}.html"] = max(["2026-12-24"] + [_guide(s)["date"] for g in _t[9] for s in g[4]])
for _t in tech.PATHS: post_date[f"guias/{_t[0]}.html"] = "2026-12-24"  # move it when its steps change
for _k in checklists.CHECKLISTS: post_date[f"guias/{_k[0]}.html"] = CHECK_DATE
for _k in LEVELS: post_date[f"guias/{_k}.html"] = max((q["date"] for q in GUIDES if LVL_OF[q["slug"]] == _k), default=post_date["guias.html"])
# every page is listed in both languages, each <url> with its hreflang alternates (en, es, x-default = en)
urls = []
_page = lambda r: "" if r == "index.html" else r.replace("index.html", "")  # file -> page path ("" is the home page)
for rel in sorted((r for r in sizes if not r.startswith("es/")), key=lambda r: (r != "index.html", r.startswith("blog/") or r.startswith("guias/"), r)):
    if rel in NOINDEX: continue
    assert lpath(rel, "es") in sizes, f"{rel}: no Spanish copy"
    pg = _page(rel)
    alts = "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{lurl(pg, l)}"/>' for h, l in (("en", "en"), ("es", "es"), ("x-default", "en")))
    for l in LANGS:
        urls.append(f"  <url><loc>{lurl(pg, l)}</loc><lastmod>{post_date.get(rel, newest)}</lastmod>{alts}</url>")
(SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
                                  + "\n".join(urls) + "\n</urlset>\n")
# the same URLs split by language, under a sitemap index (a second way in for Google; sitemap.xml stays for Bing and IndexNow)
_head = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
_es = [u for u in urls if u.startswith(f"  <url><loc>{SITE_URL}es/")]
_en = [u for u in urls if u not in _es]
assert len(_en) == len(_es) and _en and len(_en) + len(_es) == len(urls), "sitemap split by language"
(SITE / "sitemap-en.xml").write_text(_head + "\n".join(_en) + "\n</urlset>\n")
(SITE / "sitemap-es.xml").write_text(_head + "\n".join(_es) + "\n</urlset>\n")
(SITE / "sitemap_index.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                        + "".join(f"  <sitemap><loc>{SITE_URL}{n}</loc></sitemap>\n" for n in ("sitemap-en.xml", "sitemap-es.xml"))
                                        + "</sitemapindex>\n")
(SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}sitemap.xml\nSitemap: {SITE_URL}sitemap_index.xml\n")

data = {"cities": {c["id"]: c for c in CITIES}, "hero": CONF["hero_photos"], "about": CONF.get("about_photo"),
        "formspree": bool(CONF.get("formspree_id")), "ga4": CONF.get("ga4_id", "")}
(SITE / "assets" / "data.js").write_text("window.SITE=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n")

# privacy: hand-written in both languages in src/privacidad.html; written here as privacidad.html and es/privacidad.html,
# with the security <meta> block and new-tab links in sync with the rest of the site
pt = (ROOT / "privacidad.html").read_text()
pt = _re.sub(r"(<!-- sec:start[^>]*-->\n).*?(<!-- sec:end -->)", lambda m: m.group(1) + SEC_HEAD + "\n" + m.group(2), pt, count=1, flags=_re.S)
from pages import site_footer as _site_footer
pt = _re.sub(r"<footer>.*?</footer>", lambda m: _site_footer("", home_link=True), pt, count=1, flags=_re.S)
sizes["privacidad.html"] = write("privacidad.html", bilingual_static(pt, "privacidad.html",
    "Política de privacidad y cookies de inigogonzalezgarcia.github.io: qué datos se tratan, para qué, cuánto tiempo y tus derechos.",
    "Privacy and cookie policy for inigogonzalezgarcia.github.io: what data is processed, why, for how long and your rights."))

# guide pages whose guide was removed from guides.py are deleted, so they stop being served
for _d in ("guias", "es/guias", "es/blog"):
    for _f in (SITE / _d).glob("*.html"):
        if f"{_d}/{_f.name}" not in sizes: _f.unlink()

# short-link redirect stubs (/b/NN, /g/<name>) rewritten here, so the checks below see this run's compliant ones
import shortlinks
shortlinks.main()

# security checks on everything that is served
problems = []
for f in sorted(SITE.rglob("*.html")):
    rel = f.relative_to(SITE).as_posix()
    if rel.startswith("src/"): continue
    t = f.read_text()
    head = t.split("</head>")[0]
    if 'http-equiv="Content-Security-Policy"' not in head: problems.append(f"{rel}: no CSP")
    elif head.find("<script") != -1 and head.find("<script") < head.find("Content-Security-Policy"): problems.append(f"{rel}: script before CSP")
    if 'name="referrer"' not in head: problems.append(f"{rel}: no referrer policy")
    for sc in _re.findall(r"<script(?![^>]*\bsrc=)([^>]*)>", t):
        if 'type="application/ld+json"' not in sc: problems.append(f"{rel}: inline script")
    if _re.search(r'<[a-zA-Z][^>]*\sstyle="', t): problems.append(f"{rel}: inline style attribute")
    if _re.search(r"<style\b", t): problems.append(f"{rel}: <style> block")
    if _re.search(r'<[a-zA-Z][^>]*\son[a-z]+="', t): problems.append(f"{rel}: inline event handler")
    if "javascript:" in t: problems.append(f"{rel}: javascript: URL")
    for a in _BLANK.findall(t):
        if not ("noopener" in a and "noreferrer" in a): problems.append(f"{rel}: target=_blank without noopener noreferrer")
    if MAIL in t: problems.append(f"{rel}: email address in plain text")
for f in list(SITE.rglob("*.html")) + list((SITE / "assets").glob("*.js")) + list((SITE / "assets").glob("*.css")):
    if "xkeysib-" in f.read_text(errors="ignore"): problems.append(f"{f.relative_to(SITE)}: Brevo API key")
if problems:
    raise SystemExit("security check failed:\n  " + "\n  ".join(problems))
import check_i18n
_i18n = check_i18n.check(SITE)
if _i18n["problems"]:
    raise SystemExit("i18n check failed:\n  " + "\n  ".join(_i18n["problems"][:40]))
_nes = sum(1 for r in sizes if r.startswith("es/"))
print("ok", len(sizes), f"pages ({len(sizes) - _nes} en + {_nes} es),", sum(sizes.values()) // 1024, "KB · security checks passed ·", _i18n["summary"])
