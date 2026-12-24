"""Files built next to the pages: the map of each guide (an SVG with its numbered steps), the RSS feeds, llms.txt and
the search index. Everything here is derived from posts.py and guides.py, so it never says more than the pages do."""
import html
import json
import re
from email.utils import format_datetime
from datetime import datetime, timezone

SUFFIX = " · Iñigo González"
_STEP = re.compile(r"^## (\d+)\. (.+)$")


def short_title(q, lang):
    """The search title of a post or guide without the site name."""
    t = q.get(f"seo_title_{lang}") or q[f"title_{lang}"]
    return t[:-len(SUFFIX)] if t.endswith(SUFFIX) else t


def _plain(t):
    """Guide markdown inline marks (`code`, **bold**, *italics*, [text](url)) as plain text."""
    t = re.sub(r"\[([^\[\]]+)\]\([^)]+\)", r"\1", t)
    return re.sub(r"[`*]", "", t).strip()


def guide_steps(text):
    return [(m.group(1), _plain(m.group(2))) for m in (_STEP.match(l.rstrip()) for l in text.split("\n")) if m]


def _wrap(t, n):
    out, line = [], ""
    for w in t.split():
        if line and len(line) + 1 + len(w) > n:
            out.append(line); line = w
        else:
            line = f"{line} {w}".strip()
    if line: out.append(line)
    return out


def guide_map_svg(q, lang):
    """The steps of a guide as one image: a numbered column, in the site's colours. Returns (svg, width, height)."""
    steps = guide_steps(q[lang])
    W, top, row = 760, 96, 58
    H = top + row * len(steps) + 26
    x = html.escape
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" font-family="system-ui,-apple-system,Segoe UI,Helvetica,Arial,sans-serif">',
         f'<title>{x(short_title(q, lang))}</title>',
         f'<rect width="{W}" height="{H}" fill="#fbf8f3"/><rect width="{W}" height="5" fill="#c4672b"/>',
         f'<text x="32" y="40" font-size="12" letter-spacing="2" fill="#9a4c1c" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace">'
         f'{"MAPA DE LA GUÍA" if lang == "es" else "GUIDE MAP"} · {len(steps)} {"PASOS" if lang == "es" else "STEPS"}</text>']
    title = _wrap(short_title(q, lang), 62)[:1][0]
    o.append(f'<text x="32" y="70" font-size="21" font-weight="700" fill="#0e1a24">{x(title)}</text>')
    o.append(f'<line x1="52" y1="{top + 22}" x2="52" y2="{top + row * (len(steps) - 1) + 22}" stroke="#d9d2c3" stroke-width="2"/>')
    for i, (n, t) in enumerate(steps):
        y = top + row * i
        lines = _wrap(t, 70)[:2]
        if len(_wrap(t, 70)) > 2: lines[1] = lines[1][:67].rstrip() + "…"
        o.append(f'<circle cx="52" cy="{y + 22}" r="16" fill="#0e1a24"/><text x="52" y="{y + 27}" font-size="14" font-weight="700" fill="#fbf8f3" text-anchor="middle">{x(n)}</text>')
        y0 = y + (27 if len(lines) == 1 else 18)
        for k, ln in enumerate(lines):
            o.append(f'<text x="86" y="{y0 + 20 * k}" font-size="16" fill="#0e1a24">{x(ln)}</text>')
    o.append("</svg>\n")
    return "\n".join(o), W, H


def write_guide_maps(site, guides):
    """One SVG per guide and language in assets/guides/. Returns {(slug, lang): (path, width, height)}."""
    d = site / "assets" / "guides"
    d.mkdir(parents=True, exist_ok=True)
    out, keep = {}, set()
    for q in guides:
        for lang in ("en", "es"):
            if len(guide_steps(q[lang])) < 3: continue
            svg, w, h = guide_map_svg(q, lang)
            name = f'{q["slug"]}-{lang}.svg'
            f = d / name
            if not f.exists() or f.read_text() != svg: f.write_text(svg)
            keep.add(name)
            out[(q["slug"], lang)] = (f"assets/guides/{name}", w, h)
    for f in d.glob("*.svg"):
        if f.name not in keep: f.unlink()
    return out


def _items(posts, guides, lang, site_url):
    pre = site_url + ("es/" if lang == "es" else "")
    rows = []
    for p in posts:
        rows.append((p.get("updated") or p["date"], p["date"], short_title(p, lang), p[f"title_{lang}"], p[f"dek_{lang}"], f'{pre}blog/{p["repo"]}.html', "blog"))
    for q in guides:
        rows.append((q.get("updated") or q["date"], q["date"], short_title(q, lang), q[f"title_{lang}"], q[f"dek_{lang}"], f'{pre}guias/{q["slug"]}.html', "guide"))
    return rows


# The Intune feed (feed-intune.xml): only what is about Intune and the devices it manages, for directories on that subject
INTUNE_TOPICS = {"intune", "intune-anillos", "intune-epm", "android", "ios", "ndes-pki", "mdm-moviles", "mecm-sccm", "windows11-migracion"}
INTUNE_POSTS = {"02", "18", "41", "52", "67", "68", "80"}


def write_feeds(site, posts, guides, site_url, n=60):
    """RSS 2.0, two feeds per language: the newest posts and guides by publication date, and the ones about Intune."""
    _feeds(site, posts, guides, site_url, n, "feed.xml",
           ("Iñigo González · IT operations tools and guides", "Iñigo González · herramientas y guías de operaciones IT"),
           ("Open tools and step-by-step guides on IT operations, Modern Workplace and infrastructure.",
            "Herramientas abiertas y guías paso a paso de operaciones IT, Modern Workplace e infraestructura."))
    _feeds(site, [p for p in posts if p["n"] in INTUNE_POSTS], [q for q in guides if q["topic"] in INTUNE_TOPICS], site_url, n, "feed-intune.xml",
           ("Iñigo González · Intune guides and tools", "Iñigo González · guías y herramientas de Intune"),
           ("Step-by-step Intune guides and open-source reporting tools for Intune and the devices it manages.",
            "Guías de Intune paso a paso y herramientas abiertas de informes para Intune y los dispositivos que gestiona."))


def _feeds(site, posts, guides, site_url, n, name, titles, descs):
    for lang in ("en", "es"):
        pre = site_url + ("es/" if lang == "es" else "")
        rows = sorted(_items(posts, guides, lang, site_url), key=lambda r: (r[1], r[5]), reverse=True)[:n]
        x = html.escape
        kind = {"blog": ("Blog", "Blog"), "guide": ("Guide", "Guía")}
        items = "".join(
            f"<item><title>{x(headline)}</title><link>{url}</link><guid isPermaLink=\"true\">{url}</guid>"
            f"<pubDate>{format_datetime(datetime.fromisoformat(pub).replace(hour=9, tzinfo=timezone.utc))}</pubDate>"
            f"<category>{kind[k][lang == 'es']}</category><description>{x(dek)}</description></item>\n"
            for upd, pub, short, headline, dek, url, k in rows)
        last = format_datetime(datetime.fromisoformat(max(r[1] for r in rows)).replace(hour=9, tzinfo=timezone.utc))
        title, desc = titles[lang == "es"], descs[lang == "es"]
        feed = (f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n<channel>\n'
                f"<title>{x(title)}</title><link>{pre}</link><description>{x(desc)}</description><language>{lang}</language>\n"
                f'<lastBuildDate>{last}</lastBuildDate><atom:link href="{pre}{name}" rel="self" type="application/rss+xml"/>\n'
                f"{items}</channel>\n</rss>\n")
        f = site / (f"es/{name}" if lang == "es" else name)
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(feed)


def write_llms(site, posts, guides, site_url, topic_name, collections=()):
    """llms.txt: what the site is and where everything is, as a plain list (English pages; each has a Spanish twin under /es/)."""
    tools = [p for p in posts if str(p["n"]).isdigit()]
    o = ["# Iñigo González · IT operations tools and guides", "",
         "> Personal site of Iñigo González García, IT Site Leader in Madrid. It publishes open-source IT operations tools "
         "(each with a write-up and a public repository that runs on fictional demo data), step-by-step guides for IT support, "
         "Modern Workplace and infrastructure, and links to SysAdmin Desks, a free simulator to practise IT support tickets.", "",
         "Every page exists in English and in Spanish (the Spanish copy is the same path under /es/). All examples, companies, "
         "people and figures in the tools and guides are fictional. Windows and terminals shown in the guides are simulated.", "",
         "## Main pages", "",
         f"- [Home]({site_url}): who the author is and what the site holds",
         f"- [About]({site_url}about.html): background and contact form",
         f"- [Blog]({site_url}blog/): one story per open-source tool",
         f"- [Guides]({site_url}guias.html): step-by-step IT guides by level and by sector",
         f"- [Error codes and event IDs]({site_url}error-codes.html): Windows, Intune, Entra ID and Active Directory codes, each with its meaning and its guide",
         f"- [SysAdmin Desks](https://sysadmindesksbyigg.pages.dev/): free IT support ticket simulator linked from the guides",
         f"- [RSS feed]({site_url}feed.xml)",
         f"- [RSS feed, Intune only]({site_url}feed-intune.xml)", "",
         "## Guides by technology and by role", ""]
    o += [f"- [{t[4]}]({site_url}guias/{t[0]}.html): {t[6]}" for t in collections] + ["", "## Guides", ""]
    for q in sorted(guides, key=lambda q: (topic_name(q), q["slug"])):
        o.append(f'- [{short_title(q, "en")}]({site_url}guias/{q["slug"]}.html): {q.get("seo_desc") or q["dek_en"]}')
    o += ["", "## Tools (blog)", ""]
    for p in sorted(tools, key=lambda p: p["n"], reverse=True):
        o.append(f'- [{short_title(p, "en")}]({site_url}blog/{p["repo"]}.html): {p.get("seo_desc") or p["dek_en"]}')
    (site / "llms.txt").write_text("\n".join(o) + "\n")


def write_search(site, posts, guides, topic_name, extra=lambda i: []):
    """assets/search-<lang>.json: title, description, section and headings of every post and guide (paths without /es/)."""
    for lang in ("en", "es"):
        rows = extra(int(lang == "es"))  # pages by technology and paths by role
        for q in guides:
            heads = [_plain(l.lstrip("# ")) for l in q[lang].split("\n") if l.startswith("## ") or l.startswith("### ")]
            rows.append({"u": f'guias/{q["slug"]}.html', "k": "g", "t": q[f"title_{lang}"], "a": short_title(q, lang), "s": topic_name(q, lang),
                         "d": q[f"dek_{lang}"], "h": " · ".join(heads)})
        for p in posts:
            heads = [l[3:].strip() for l in p[lang].split("\n") if l.startswith("## ")]
            rows.append({"u": f'blog/{p["repo"]}.html', "k": "b", "t": p[f"title_{lang}"], "a": short_title(p, lang), "s": p["repo"].replace("-", " "),
                         "d": p[f"dek_{lang}"], "h": " · ".join(heads)})
        (site / "assets" / f"search-{lang}.json").write_text(json.dumps(rows, ensure_ascii=False, separators=(",", ":")) + "\n")
