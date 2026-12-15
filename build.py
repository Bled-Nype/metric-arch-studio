#!/usr/bin/env python3
"""Static multi-page site generator for Metric Architecture Studio.

  python3 build.py          -> writes the whole site into ./dist/
Text lives in content.py (en / sq / de), styles in site.css, scripts in site.js.
Put real photos in ./images/ and rebuild:
  hero.jpg                      home page hero image (optional)
  <category>-<n>.jpg            project cover, e.g. residential-1.jpg, houses-2.jpg
  <category>-<n>-2.jpg, -3.jpg  extra gallery photos for that project
Anything in [[double brackets]] is a placeholder, highlighted in yellow in preview.
"""
import html, json, os, posixpath, re, shutil, datetime
from content import *

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "dist")
IMG = os.path.join(HERE, "images")
PREVIEW = True            # False for the live site: removes the yellow preview bar and index.html in links
LANGS = ["en", "sq", "de"]
LOCALE = {"en": "en", "sq": "sq-XK", "de": "de"}
TODAY = datetime.date.today().isoformat()
D = SITE["domain"]

# ------------------------------------------------------------------ helpers
def esc(s): return html.escape(s, quote=True)

def ph(text):
    out = []
    for p in re.split(r"(\[\[.*?\]\])", text):
        out.append('<mark class="tbc">%s</mark>' % esc(p[2:-2]) if p.startswith("[[") else esc(p))
    return "".join(out)

def clean(text): return re.sub(r"<[^>]+>", "", text.replace("[[", "").replace("]]", ""))

# page keys: home, services, kosovo, worldwide, projects, about, faq, contact, cat:<slug>, proj:<cat>:<n>
def segs(key):
    if key == "home": return []
    if key.startswith("cat:"): return ["projects", key[4:]]
    if key.startswith("proj:"):
        _, c, n = key.split(":"); return ["projects", c, "project-" + n]
    return [key]

def dirof(lang, key): return ([] if lang == "en" else [lang]) + segs(key)

def href(fl, fk, tl, tk):
    f, t = "/".join(dirof(fl, fk)) or ".", "/".join(dirof(tl, tk)) or "."
    r = posixpath.relpath(t, f)
    base = "" if r == "." else r + "/"
    return base + ("index.html" if PREVIEW else "") if (base or PREVIEW) else "./"

def absurl(lang, key):
    d = "/".join(dirof(lang, key))
    return D + "/" + (d + "/" if d else "")

def root(lang, key): return "../" * len(dirof(lang, key))

CAT = {c[0]: c for c in CATS}
def projects_of(c): return range(1, c[4] + 1)
def has_detail(c): return c[0] not in ("visualization", "modeling")

ALLKEYS = ["home", "services", "projects", "about", "faq", "contact"]
for c in CATS:
    ALLKEYS.append("cat:" + c[0])
    if has_detail(c):
        ALLKEYS += ["proj:%s:%d" % (c[0], n) for n in projects_of(c)]

# ------------------------------------------------------------------ images / art
_uid = [0]
def art(kind, s=0):
    _uid[0] += 1; u = _uid[0]
    G = "#c9a45c"
    o = ['<svg viewBox="0 0 800 500" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs><linearGradient id="g%d" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#25221b"/><stop offset="1" stop-color="#0b0b0a"/></linearGradient></defs><rect width="800" height="500" fill="url(#g%d)"/>' % (u, u)]
    o.append('<g stroke="#fff" stroke-opacity=".05">' + "".join('<path d="M%d 0V500"/>' % x for x in range(0, 801, 50)) + "".join('<path d="M0 %dH800"/>' % y for y in range(0, 501, 50)) + "</g>")
    o.append('<g fill="none" stroke="%s" stroke-width="1.5">' % G)
    lit = lambda x, y, w, h: '<rect x="%d" y="%d" width="%d" height="%d" fill="%s" fill-opacity=".28"/>' % (x, y, w, h, G)
    if kind == "res":
        fl = 7 + s % 2; x0 = 240 + s * 12; w = 320; top = 430 - fl * 42
        o.append('<rect x="%d" y="%d" width="%d" height="%d"/>' % (x0, top, w, fl * 42))
        for f in range(fl):
            y = top + f * 42
            o.append('<path d="M%d %dH%d"/>' % (x0 - 14, y, x0 + w + 14))
            for c in range(5):
                if (f * 5 + c * 3 + s) % 3 == 0: o.append(lit(x0 + 18 + c * 60, y + 10, 40, 24))
                else: o.append('<rect x="%d" y="%d" width="40" height="24"/>' % (x0 + 18 + c * 60, y + 10))
    elif kind == "house":
        o.append('<rect x="%d" y="330" width="400" height="100"/>' % (150 + s * 20))
        o.append('<rect x="%d" y="240" width="330" height="92"/>' % (300 - s * 30))
        o.append('<path d="M%d 232H%d M%d 322H%d"/>' % (280 - s * 30, 650 - s * 30, 130 + s * 20, 570 + s * 20))
        o.append(lit(180 + s * 20, 350, 160, 62) + lit(330 - s * 30, 258, 200, 56))
        o.append('<path d="M%d 350V412 M%d 350V412 M%d 258V314"/>' % (260 + s * 20, 340 + s * 20, 430 - s * 30))
    elif kind == "mixed":
        o.append('<rect x="210" y="130" width="380" height="300"/><path d="M210 360H590"/>')
        for f in range(5):
            for c in range(6):
                x, y = 226 + c * 60, 146 + f * 44
                o.append(lit(x, y, 38, 28) if (f + c + s) % 4 == 0 else '<rect x="%d" y="%d" width="38" height="28"/>' % (x, y))
        o.append(lit(226, 372, 150, 50) + lit(400, 372, 170, 50))
    elif kind == "int":
        o.append('<rect x="250" y="130" width="300" height="210"/><path d="M250 130L120 40M550 130L680 40M250 340L120 470M550 340L680 470"/>')
        o.append(lit(320, 170, 160, 110) + '<path d="M400 170V280M320 225H480"/>')
        o.append('<rect x="300" y="365" width="200" height="50" rx="6"/><rect x="300" y="340" width="200" height="25" rx="6"/>')
        o.append('<path d="M620 40V120"/><circle cx="620" cy="130" r="16"/>')
    elif kind == "adm":
        o.append('<rect x="300" y="60" width="200" height="370"/><rect x="190" y="360" width="420" height="70"/>')
        o.append("".join('<path d="M%d 60V360"/>' % x for x in range(312, 500, 12)))
        o.append(lit(340, 120, 120, 40) + lit(340, 220, 120, 40) + lit(230, 376, 140, 40) + lit(430, 376, 140, 40))
    else:  # viz
        o.append('<path d="M400 90L560 170V330L400 410L240 330V170Z M400 90V250 M240 170L400 250L560 170 M400 250V410"/>')
        o.append('<path d="M240 330L160 290 M560 330L640 290 M400 410V470" stroke-dasharray="4 6"/>')
        o.append('<path d="M400 90L560 170L400 250L240 170Z" fill="%s" fill-opacity=".18"/>' % G)
    o.append("</g>")
    o.append('<path d="M0 430H800" stroke="%s" stroke-opacity=".6"/>' % G)
    o.append("</svg>")
    return "".join(o)

def media(lang, key, name, kind, s, alt, slotlabel=True, eager=False, note=False, sizes="(max-width: 900px) 100vw, 1100px"):
    for ext in ("jpg", "jpeg", "png", "webp"):
        p = os.path.join(IMG, "%s.%s" % (name, ext))
        if os.path.exists(p):
            dst = os.path.join(OUT, "assets/img"); os.makedirs(dst, exist_ok=True)
            shutil.copy(p, os.path.join(dst, "%s.%s" % (name, ext)))
            wh = img_size(p)
            dims = ' width="%d" height="%d"' % wh if wh else ""
            load = ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"'
            lab = '<span class="slotlbl">%s</span>' % esc(UI["render_note"][lang]) if (note and PREVIEW) else ""
            srcset = ""
            sm = os.path.join(IMG, "%s-800.%s" % (name, ext))
            if os.path.exists(sm) and wh:
                shutil.copy(sm, os.path.join(dst, "%s-800.%s" % (name, ext)))
                b = "%sassets/img/%s" % (root(lang, key), name)
                srcset = ' srcset="%s-800.%s 800w, %s.%s %dw" sizes="%s"' % (b, ext, b, ext, wh[0], sizes)
            return '<div class="media"><img src="%sassets/img/%s.%s"%s alt="%s"%s%s>%s</div>' % (root(lang, key), name, ext, srcset, esc(alt), dims, load, lab)
    lab = '<span class="slotlbl">%s</span>' % esc(UI["slot"][lang]) if slotlabel else ""
    return '<div class="media slot" role="img" aria-label="%s">%s%s</div>' % (esc(alt), art(kind, s), lab)

def img_size(p):
    """(width, height) of a JPEG or PNG without extra packages; None if unknown."""
    import struct
    with open(p, "rb") as f:
        d = f.read(64 * 1024)
    if d[:8] == b"\x89PNG\r\n\x1a\n": return struct.unpack(">II", d[16:24])
    i = 2
    while d[:2] == b"\xff\xd8" and i < len(d) - 9:
        if d[i] != 0xFF: return None
        m, ln = d[i + 1], struct.unpack(">H", d[i + 2:i + 4])[0]
        if m in (0xC0, 0xC1, 0xC2): h, w = struct.unpack(">HH", d[i + 5:i + 9]); return (w, h)
        i += 2 + ln
    return None

def has_img(name): return any(os.path.exists(os.path.join(IMG, "%s.%s" % (name, e))) for e in ("jpg", "jpeg", "png", "webp"))

# ------------------------------------------------------------------ project data
def pdata(c, n): return PROJ.get("%s-%d" % (c, n))
def pv(v, lang): return v if isinstance(v, str) else v[lang]
def ptitle(c, n, lang="en"):
    d = pdata(c, n)
    return d["name"][lang] if d else "[[Project name %d]]" % n
def pmeta(c, n, lang):
    d = pdata(c, n)
    if not d: return ph("[[City]]") + " · " + ph("[[Year]]")
    parts = [pv(d["city"], lang), pv(d["year"], lang)]
    return " · ".join(ph(x) for x in parts if "[[" not in x) or esc(CAT[c][1][lang])

def tile(lang, fk, c, n):
    cat = CAT[c]
    alt = clean(ptitle(c, n, lang)) if pdata(c, n) else "%s %d" % (cat[1][lang], n)
    if has_detail(cat):
        cap = '<div class="cap"><span class="catlbl">%s</span><h3>%s</h3><span class="meta">%s</span></div>' % (esc(cat[1][lang]), ph(ptitle(c, n, lang)), pmeta(c, n, lang))
    else:
        cap = '<div class="cap"><span class="catlbl">%s</span></div>' % esc(cat[1][lang])
    inner = media(lang, fk, "%s-%d" % (c, n), cat[3], n, alt, slotlabel=False, sizes="(max-width: 700px) 100vw, (max-width: 1100px) 50vw, 420px") + cap
    if has_detail(cat):
        return '<a class="tile rv" data-cat="%s" href="%s">%s</a>' % (c, href(lang, fk, lang, "proj:%s:%d" % (c, n)), inner)
    return '<div class="tile rv" data-cat="%s">%s</div>' % (c, inner)

# ------------------------------------------------------------------ structured data
def org_id(): return D + "/#studio"

def org_node(lang):
    sv = [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s[1][lang], "description": s[2][lang], "provider": {"@id": org_id()}}} for s in SERVICES]
    return {"@type": ["ProfessionalService", "HomeAndConstructionBusiness"], "@id": org_id(), "name": SITE["name"],
            "alternateName": [SITE["short"], "metric.archstudio"], "description": clean(HOME["desc"][lang]), "url": D + "/", "foundingDate": SITE["founded"], "founder": {"@type": "Person", "name": "Arberie Imeri"},
            "logo": D + "/assets/logo.svg", "image": D + "/assets/og.png", "telephone": clean(SITE["phone"]), "email": clean(SITE["email"]),
            "address": {"@type": "PostalAddress", "streetAddress": clean(SITE["street"]), "addressLocality": SITE["city"], "postalCode": SITE["postal"], "addressCountry": SITE["cc"]},
            "geo": {"@type": "GeoCoordinates", "latitude": SITE["lat"], "longitude": SITE["lng"]},
            "areaServed": [{"@type": "Country", "name": n} for n in ("Kosovo",)] + ["Worldwide"],
            "knowsLanguage": ["sq", "en", "de"],
            "knowsAbout": ["Architecture", "Residential architecture", "House design", "Villa design", "Warehouse design", "3D modeling", "Interior design", "Architectural visualization", "Construction supervision in Kosovo", "Remote architectural design"],
            "sameAs": [SITE["instagram"], SITE["linkedin"]],
            "hasOfferCatalog": {"@type": "OfferCatalog", "name": HOME["services_h"][lang], "itemListElement": sv}}

def faq_node(lang, key, items):
    return {"@type": "FAQPage", "@id": absurl(lang, key) + "#faq", "inLanguage": LOCALE[lang],
            "mainEntity": [{"@type": "Question", "name": clean(q[lang]), "acceptedAnswer": {"@type": "Answer", "text": clean(a[lang])}} for q, a in items]}

def crumbs(lang, labels):
    items = [(UI["breadcrumb_home"][lang], "home")] + labels
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": clean(n), "item": absurl(lang, k)} for i, (n, k) in enumerate(items)]}

def jsonld(lang, key, title, desc, extra, trail):
    g = [org_node(lang),
         {"@type": "WebSite", "@id": D + "/#website", "url": D + "/", "name": SITE["name"], "publisher": {"@id": org_id()}, "inLanguage": ["en", "sq", "de"]},
         {"@type": "WebPage", "@id": absurl(lang, key) + "#page", "url": absurl(lang, key), "name": clean(title), "description": clean(desc), "inLanguage": LOCALE[lang], "isPartOf": {"@id": D + "/#website"}, "about": {"@id": org_id()}, "dateModified": TODAY}]
    if key != "home": g.append(crumbs(lang, trail))
    g += extra
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False, indent=1)

# ------------------------------------------------------------------ layout
LOGO = '<svg viewBox="0 0 64 64" aria-hidden="true" class="mk"><path d="M10 52V14l22 22 22-22v38" fill="none" stroke="currentColor" stroke-width="4"/><path d="M20 52V30l12 12 12-12v22" fill="none" stroke="#c9a45c" stroke-width="4"/></svg>'

def layout(lang, key, title, desc, body, extra=None, trail=None):
    r = root(lang, key)
    def cur(k): return key == k or (k == "projects" and (key.startswith("cat:") or key.startswith("proj:")))
    nav = "".join('<a href="%s"%s>%s</a>' % (href(lang, key, lang, k), ' aria-current="page"' if cur(k) else "", esc(l[lang])) for k, l in NAV)
    langs = "".join('<a href="%s" hreflang="%s" lang="%s"%s>%s</a>' % (href(lang, key, l, key), l, l, ' aria-current="true"' if l == lang else "", l.upper()) for l in LANGS)
    alts = "".join('<link rel="alternate" hreflang="%s" href="%s">\n' % (LOCALE[l], absurl(l, key)) for l in LANGS) + '<link rel="alternate" hreflang="x-default" href="%s">\n' % absurl("en", key)
    bar = '<div class="pbar">%s · <mark class="tbc">highlighted</mark> %s</div>' % (esc(UI["preview"][lang]), esc(UI["preview2"][lang])) if PREVIEW else ""
    ftl = "".join('<a href="%s">%s</a>' % (href(lang, key, lang, k), esc(l[lang])) for k, l in NAV + [("contact", CTA)])
    ftc = "".join('<a href="%s">%s</a>' % (href(lang, key, lang, "cat:" + c[0]), esc(c[1][lang])) for c in CATS)
    meta = '<meta name="claude:search" content="Draft multi-page website for an architecture studio in Prishtina, Kosovo, in English, Albanian and German. Dark charcoal and gold design with services, project categories with image slots, Kosovo and worldwide offers, FAQ and contact. Placeholders are highlighted in yellow.">\n<meta name="robots" content="noindex, nofollow">\n' if PREVIEW else ""
    return """<!DOCTYPE html>
<html lang="%(loc)s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>%(title)s</title>
%(meta)s<meta name="description" content="%(desc)s">
<link rel="canonical" href="%(canon)s">
%(alts)s<meta property="og:type" content="website"><meta property="og:site_name" content="%(site)s">
<meta property="og:title" content="%(title)s"><meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(canon)s"><meta property="og:image" content="%(D)s/assets/og.png"><meta property="og:locale" content="%(ogl)s">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0d0d0c">
<meta name="geo.region" content="XK"><meta name="geo.placename" content="Prishtina">
<link rel="icon" href="%(r)sassets/logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@200;300;400;500;700&display=swap">
<link rel="stylesheet" href="%(r)sassets/site.css">
<script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">
%(ld)s
</script>
</head>
<body>
%(bar)s
<header class="top" id="top">
 <a class="brand" href="%(home)s" aria-label="%(site)s">%(logo)s<span><b>METRIC</b><small>Architecture Studio</small></span></a>
 <nav class="nav" id="nav" aria-label="Main">%(nav)s<a class="btn sm" href="%(contact)s">%(cta)s</a></nav>
 <div class="langs">%(langs)s</div>
 <button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="nav"><i></i><i></i></button>
</header>
<main>
%(body)s
</main>
<footer class="foot">
 <div class="wrap fgrid">
  <div><a class="brand" href="%(home)s">%(logo)s<span><b>METRIC</b><small>Architecture Studio</small></span></a><p>%(footer)s</p></div>
  <div><h4>Menu</h4>%(ftl)s</div>
  <div><h4>%(projects)s</h4>%(ftc)s</div>
  <div><h4>%(ct)s</h4><p>%(phone)s<br>%(email)s<br>%(addr)s</p><p><a href="%(ig)s" rel="me noopener">Instagram</a> · <a href="%(li)s" rel="noopener">LinkedIn</a></p></div>
 </div>
 <div class="wrap fbase"><span>© %(year)s %(site)s</span><a class="totop" href="#">%(totop)s ↑</a><span class="langs">%(langs)s</span></div>
</footer>
<script src="%(r)sassets/site.js"></script>
</body>
</html>
""" % dict(loc=LOCALE[lang], title=esc(clean(title)), desc=esc(clean(desc)), meta=meta, canon=absurl(lang, key), alts=alts, site=esc(SITE["name"]),
           D=D, ogl=LOCALE[lang].replace("-", "_"), r=r, ld=jsonld(lang, key, title, desc, extra or [], trail or []), bar=bar, home=href(lang, key, lang, "home"),
           logo=LOGO, nav=nav, contact=href(lang, key, lang, "contact"), cta=esc(CTA[lang]), langs=langs, body=body, footer=esc(UI["footer"][lang]),
           ftl=ftl, projects=esc(NAV[1][1][lang]), ftc=ftc, ct=esc(UI["contact_us"][lang]), phone=ph(SITE["phone"]), email=ph(SITE["email"]),
           addr="%s, %s %s" % (ph(SITE["street"]), SITE["postal"], SITE["city"]), ig=SITE["instagram"], li=SITE["linkedin"], year=datetime.date.today().year, totop=esc(UI["to_top"][lang]))

def wideimg(lang, key):
    """Wide image under the page head (images/studio.jpg). Skipped if the file is missing."""
    if not has_img("studio"): return ""
    return '<section class="wrap sec"><figure class="wide rv">%s</figure></section>' % media(lang, key, "studio", "house", 1, UI["studio_alt"][lang])

def pagehead(lang, key, h1, lead, eyebrow=None, trail=None, after=""):
    bc = ""
    if trail:
        parts = ['<a href="%s">%s</a>' % (href(lang, key, lang, "home"), esc(UI["breadcrumb_home"][lang]))] + ['<a href="%s">%s</a>' % (href(lang, key, lang, k), esc(clean(n))) for n, k in trail[:-1]] + ["<span>%s</span>" % esc(clean(trail[-1][0]))]
        bc = '<nav class="crumbs" aria-label="Breadcrumb">%s</nav>' % " / ".join(parts)
    return '<section class="phead"><div class="wrap">%s%s<h1 class="rv">%s</h1><p class="lead rv">%s</p>%s</div></section>' % (bc, '<p class="eyebrow">%s</p>' % esc(eyebrow) if eyebrow else "", h1, ph(lead), after)

def ctaband(lang, key):
    return '<section class="band"><div class="wrap"><h2 class="rv">%s</h2><p class="rv">%s</p><a class="btn big rv" href="%s">%s</a></div></section>' % (ph(HOME["cta_h"][lang]), ph(HOME["cta_p"][lang]), href(lang, key, lang, "contact"), esc(CTA[lang]))

def faq_html(lang, items):
    return "".join('<details class="rv"><summary><h3>%s</h3></summary><p>%s</p></details>' % (ph(q[lang]), ph(a[lang])) for q, a in items)

def steps_html(items, cls="steps"):
    return '<ol class="%s">%s</ol>' % (cls, "".join('<li class="rv"><h3>%s</h3><p>%s</p></li>' % (ph(a), ph(b)) for a, b in items))

def svc_cards(lang, key, n=None):
    sv = SERVICES if n is None else SERVICES[:n]
    return '<div class="cards">%s</div>' % "".join('<a class="card rv" href="%s#%s"><h3>%s</h3><p>%s</p><span class="more">%s →</span></a>' % (href(lang, key, lang, "services"), s[0], esc(s[1][lang]), esc(s[2][lang]), esc(UI["more"][lang])) for s in sv)

# ------------------------------------------------------------------ pages
HERO_SVG = """<svg class="draw" viewBox="0 0 640 520" aria-hidden="true" fill="none" stroke="#c9a45c" stroke-width="1.6">
<path pathLength="1" d="M20 470H620"/>
<path pathLength="1" d="M120 470V150H330V470"/><path pathLength="1" d="M330 470V70H470V470"/><path pathLength="1" d="M470 470V230H590V470"/>
<path pathLength="1" d="M120 150L225 100L330 150"/>
<path pathLength="1" d="M120 200H330M120 250H330M120 300H330M120 350H330M120 400H330"/>
<path pathLength="1" d="M330 120H470M330 170H470M330 220H470M330 270H470M330 320H470M330 370H470M330 420H470"/>
<path pathLength="1" d="M470 280H590M470 330H590M470 380H590M470 430H590"/>
<path pathLength="1" d="M160 200V470M210 200V470M250 200V470M290 200V470" stroke-opacity=".45"/>
<path pathLength="1" d="M370 70V470M420 70V470" stroke-opacity=".45"/>
<path pathLength="1" d="M80 150V470M70 150H90M70 470H90" stroke-opacity=".7"/><path pathLength="1" d="M120 500H590M120 490V510M590 490V510" stroke-opacity=".7"/>
<path pathLength="1" d="M610 70V470M600 70H620" stroke-opacity=".7"/>
</svg>"""

def page_home(lang):
    k = "home"; H = HOME
    art_html = media(lang, k, "hero", "house", 0, UI["hero_alt"][lang], slotlabel=False, eager=True) if has_img("hero") else HERO_SVG
    hero = ('<section class="hero"><div class="wrap hgrid"><div><p class="eyebrow rv">%s</p><h1 class="rv">%s</h1><p class="lead rv">%s</p>'
            '<p class="ctas rv"><a class="btn big" href="%s">%s</a><a class="btn ghost big" href="%s">%s</a></p></div><div class="hart">%s</div></div><a class="cue" href="#scope">%s <span aria-hidden="true">↓</span></a></section>') % (
        esc(H["eyebrow"][lang]), H["h1"][lang], ph(H["lead"][lang]), href(lang, k, lang, "contact"), esc(CTA[lang]),
        href(lang, k, lang, "projects"), esc(UI["all"][lang]), art_html, esc(UI["scroll"][lang]))
    mq = "".join("<span>%s</span>" % esc(x) for x in H["marquee"][lang])
    marquee = '<div class="marquee" aria-hidden="true"><div class="track">%s%s</div></div>' % (mq, mq)
    sp = SCOPE["points"][lang]
    offers = ('<section class="wrap sec" id="scope"><div class="scope"><div><h2 class="rv">%s</h2><p class="lead rv">%s</p></div><ul class="ticks rv">%s</ul></div></section>') % (
        esc(SCOPE["h"][lang]), esc(SCOPE["p"][lang]), "".join("<li><strong>%s</strong><span>%s</span></li>" % (esc(a), esc(b2)) for a, b2 in sp))
    services = '<section class="wrap sec"><div class="shead"><h2 class="rv">%s</h2><a class="more" href="%s">%s →</a></div>%s</section>' % (esc(H["services_h"][lang]), href(lang, k, lang, "services"), esc(NAV[0][1][lang]), svc_cards(lang, k, 4))
    tiles = "".join(tile(lang, k, c[0], 1) for c in CATS[:4])
    projects = '<section class="wrap sec"><div class="shead"><h2 class="rv">%s</h2><a class="more" href="%s">%s →</a></div><div class="tiles">%s</div></section>' % (esc(H["projects_h"][lang]), href(lang, k, lang, "projects"), esc(UI["all"][lang]), tiles)
    where = '<section class="where"><div class="wrap"><h2 class="rv">%s</h2><div class="three">%s</div></div></section>' % (esc(H["where_h"][lang]), "".join('<div class="rv"><span>%s</span><strong>%s</strong></div>' % (esc(a), esc(b)) for a, b in H["where"][lang]))
    process = '<section class="wrap sec"><h2 class="rv">%s</h2>%s</section>' % (esc(H["process_h"][lang]), steps_html(H["process"][lang]))
    top3 = FAQ[:3]
    faq = '<section class="wrap sec narrow"><h2 class="rv">%s</h2>%s<p><a class="more" href="%s">%s →</a></p></section>' % (esc(H["faq_h"][lang]), faq_html(lang, top3), href(lang, k, lang, "faq"), esc(NAV[3][1][lang]))
    body = hero + marquee + offers + services + projects + where + process + faq + ctaband(lang, k)
    return layout(lang, k, H["title"][lang], H["desc"][lang], body, extra=[faq_node(lang, k, top3)])

def page_services(lang):
    k = "services"; P = SERVICES_PAGE; trail = [(P["h1"][lang], k)]
    items = ""
    for s in SERVICES:
        items += ('<article class="svc rv" id="%s"><div><h2>%s</h2></div><div><p class="big">%s</p><p>%s</p><p class="avail"><span>%s</span> %s</p><p><a class="more" href="%s">%s →</a></p></div></article>') % (
            s[0], esc(s[1][lang]), esc(s[2][lang]), esc(s[3][lang]), esc(P["where"][lang]), esc(P["where_txt"][lang][0]), href(lang, k, lang, "cat:" + s[0]), esc(P["see"][lang]))
    stages = '<section class="wrap sec"><h2 class="rv">%s</h2><p class="lead rv">%s</p><div class="cards">%s</div></section>' % (
        esc(P["stages_h"][lang]), esc(P["stages_p"][lang]), "".join('<div class="card rv"><h3>%s</h3><p>%s</p></div>' % (esc(a[lang]), esc(b[lang])) for a, b in STAGES))
    fq = [FAQ[0], FAQ[1], FAQ[2], FAQ[4]]
    sp = SCOPE["points"][lang]
    scope = ('<section class="wrap sec"><div class="panel dark rv"><h2>%s</h2><p>%s</p><ul class="ticks">%s</ul><p class="small">%s</p></div></section>') % (
        esc(SCOPE["h"][lang]), esc(SCOPE["p"][lang]), "".join("<li><strong>%s</strong><span>%s</span></li>" % (esc(a), esc(b2)) for a, b2 in sp), esc(SCOPE["note"][lang]))
    proc = '<section class="wrap sec"><h2 class="rv">%s</h2>%s</section>' % (esc(HOME["process_h"][lang]), steps_html(HOME["process"][lang]))
    faqs = '<section class="wrap sec narrow"><h2 class="rv">%s</h2>%s</section>' % (esc(HOME["faq_h"][lang]), faq_html(lang, fq))
    jump = '<nav class="chips jump" aria-label="%s">%s</nav>' % (esc(UI["on_page"][lang]), "".join('<a href="#%s">%s</a>' % (s[0], esc(s[1][lang])) for s in SERVICES))
    body = (pagehead(lang, k, esc(P["h1"][lang]), P["lead"][lang], trail=trail, after=jump) + wideimg(lang, k) +
            '<section class="wrap sec">%s</section>' % items + stages + scope + proc + faqs + ctaband(lang, k))
    ex = [faq_node(lang, k, fq)] + [{"@type": "Service", "@id": absurl(lang, k) + "#" + s[0], "name": s[1][lang], "description": s[3][lang], "provider": {"@id": org_id()}, "areaServed": ["Kosovo", "Worldwide"]} for s in SERVICES]
    return layout(lang, k, P["title"][lang], P["desc"][lang], body, extra=ex, trail=trail)

def page_projects(lang):
    k = "projects"; P = PROJECTS_PAGE; trail = [(P["h1"][lang], k)]
    filt = '<div class="filters" role="group"><button class="on" data-f="all">%s</button>%s</div>' % (esc(P["filter_all"][lang]), "".join('<button data-f="%s">%s</button>' % (c[0], esc(c[1][lang])) for c in CATS))
    tiles = "".join(tile(lang, k, c[0], n) for c in CATS for n in projects_of(c))
    body = (pagehead(lang, k, esc(P["h1"][lang]), P["lead"][lang], trail=trail) +
            '<section class="wrap sec"><p class="small">%s</p>%s<div class="tiles" id="grid">%s</div></section>' % (ph(P["note"][lang]), filt, tiles) + ctaband(lang, k))
    ex = [{"@type": "ItemList", "name": P["h1"][lang], "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": c[1][lang], "url": absurl(lang, "cat:" + c[0])} for i, c in enumerate(CATS)]}]
    return layout(lang, k, P["title"][lang], P["desc"][lang], body, extra=ex, trail=trail)

def page_cat(lang, c):
    cat = CAT[c]; k = "cat:" + c; trail = [(PROJECTS_PAGE["h1"][lang], "projects"), (cat[1][lang], k)]
    title = "%s | %s" % (cat[1][lang], SITE["name"])
    desc = "%s %s" % (cat[2][lang], SITE["name"] + ", " + SITE["city"] + ", " + SITE["country"] + ".")
    tiles = "".join(tile(lang, k, c, n) for n in projects_of(cat))
    empty = '<a class="tile slotmore rv" href="%s"><div class="cap"><h3>%s</h3><span class="meta">→ %s</span></div></a>' % (href(lang, k, lang, "contact"), esc(UI["slots_more"][lang]), esc(CTA[lang]))
    others = "".join('<a href="%s">%s</a>' % (href(lang, k, lang, "cat:" + o[0]), esc(o[1][lang])) for o in CATS if o[0] != c)
    body = (pagehead(lang, k, esc(cat[1][lang]), cat[2][lang], trail=trail) +
            '<section class="wrap sec"><p class="small">%s</p><div class="tiles">%s%s</div><div class="chips">%s</div></section>' % (ph(PROJECTS_PAGE["note"][lang]), tiles, empty, others) + ctaband(lang, k))
    return layout(lang, k, title, desc, body, trail=trail)

def page_proj(lang, c, n):
    cat = CAT[c]; k = "proj:%s:%d" % (c, n); ck = "cat:" + c
    d = pdata(c, n); name = ptitle(c, n, lang)
    trail = [(PROJECTS_PAGE["h1"][lang], "projects"), (cat[1][lang], ck), (name, k)]
    title = "%s – %s | %s" % (clean(name), cat[1][lang], SITE["name"])
    text = d["text"][lang] if d else UI["project_ph"][lang]
    desc = clean(text)[:155].rsplit(" ", 1)[0] + "…" if len(clean(text)) > 158 else clean(text)
    if d: vals = [ph(pv(d[f], lang)) for f in ("city", "year", "area", "status", "role")]
    else: vals = [ph("[[City]]"), ph("[[Year]]"), ph("[[m²]]"), ph("[[Completed / In progress]]"), ph(UI["role_ph"][lang])]
    dl = '<dl class="spec rv">%s</dl>' % "".join("<dt>%s</dt><dd>%s</dd>" % (esc(a), b) for a, b in zip(UI["details"][lang], vals))
    ng = d["gallery"] if d else 2
    gal = "".join(media(lang, k, "%s-%d-%d" % (c, n, i), cat[3], n + i, "%s, %d" % (clean(name), i), sizes="(max-width: 900px) 100vw, 640px") for i in range(2, ng + 2))
    galsec = '<section class="wrap sec"><h2 class="rv">%s</h2><div class="gal rv">%s</div></section>' % (esc(UI["gallery"][lang]), gal) if ng else ""
    nxt = n + 1 if n < cat[4] else 1
    body = (pagehead(lang, k, ph(name), cat[2][lang], eyebrow=cat[1][lang], trail=trail) +
            '<section class="wrap sec"><div class="hero-media rv">%s</div></section>' % media(lang, k, "%s-%d" % (c, n), cat[3], n, clean(name), eager=True) +
            '<section class="wrap sec pgrid"><div class="rv"><h2>%s</h2><p>%s</p></div>%s</section>' % (esc(UI["about_project"][lang]), ph(text), dl) +
            galsec +
            '<section class="wrap sec nav2"><a href="%s">← %s</a><a href="%s">%s →</a></section>' % (href(lang, k, lang, ck), esc(UI["back"][lang]), href(lang, k, lang, "proj:%s:%d" % (c, nxt)), esc(UI["next"][lang])) + ctaband(lang, k))
    ex = [{"@type": "CreativeWork", "name": clean(name), "genre": cat[1][lang], "creator": {"@id": org_id()}, "inLanguage": LOCALE[lang], "description": clean(text)}]
    if d:
        ex[0]["image"] = D + "/assets/img/%s-%d.jpg" % (c, n)
        if "[[" not in pv(d["city"], lang): ex[0]["locationCreated"] = {"@type": "Place", "name": pv(d["city"], lang)}
        if isinstance(d["year"], str): ex[0]["dateCreated"] = d["year"]
    return layout(lang, k, title, desc, body, extra=ex, trail=trail)

def page_about(lang):
    k = "about"; P = ABOUT; trail = [(NAV[2][1][lang], k)]
    vals = '<div class="cards">%s</div>' % "".join('<div class="card rv"><h3>%s</h3><p>%s</p></div>' % (esc(a), esc(b)) for a, b in P["values"][lang])
    body = (pagehead(lang, k, esc(P["h1"][lang]), P["p1"][lang], trail=trail) + wideimg(lang, k) +
            '<section class="wrap sec narrow"><p class="big rv">%s</p><p class="rv">%s</p><p class="rv">%s</p></section>' % (esc(P["p2"][lang]), esc(P["p3"][lang]), esc(P["p4"][lang])) +
            '<section class="wrap sec">%s</section>' % vals +
            '<section class="where"><div class="wrap"><div class="three">%s</div></div></section>' % "".join('<div class="rv"><span>%s</span><strong>%s</strong></div>' % (esc(a), esc(b)) for a, b in P["where"][lang]) +
            '<section class="wrap sec narrow"><h2 class="rv">%s</h2><p class="rv">%s</p><h2 class="rv">%s</h2><p class="rv">%s</p></section>' % (esc(P["team_h"][lang]), ph(P["team_ph"][lang]), esc(P["lang_h"][lang]), esc(P["lang_p"][lang])) + ctaband(lang, k))
    return layout(lang, k, P["title"][lang], P["desc"][lang], body, trail=trail)

def page_faq(lang):
    k = "faq"; P = FAQ_PAGE; trail = [(P["h1"][lang], k)]
    body = pagehead(lang, k, esc(P["h1"][lang]), P["desc"][lang], trail=trail) + '<section class="wrap sec narrow">%s</section>' % faq_html(lang, FAQ) + ctaband(lang, k)
    return layout(lang, k, P["title"][lang], P["desc"][lang], body, extra=[faq_node(lang, k, FAQ)], trail=trail)

def page_contact(lang):
    k = "contact"; P = CONTACT; trail = [(CTA[lang], k)]
    f = UI["form"][lang]
    form = ('<form class="form rv" onsubmit="event.preventDefault();this.querySelector(\'.ok\').hidden=false">'
            '<label>%s<input name="name" required autocomplete="name"></label><label>%s<input name="email" type="email" required autocomplete="email"></label>'
            '<label>%s<input name="where"></label><label>%s<textarea name="msg" rows="5" required></textarea></label>'
            '<button class="btn big" type="submit">%s</button><p class="small">%s</p><p class="ok small" hidden>✓</p></form>') % (esc(f[0]), esc(f[1]), esc(f[2]), esc(f[3]), esc(f[4]), ph(UI["form_note"][lang]))
    dl = ('<dl class="spec rv"><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>%s, %s %s, %s</dd><dt>Instagram</dt><dd><a href="%s" rel="me noopener">@metric.archstudio</a></dd><dt>LinkedIn</dt><dd><a href="%s" rel="noopener">LinkedIn</a></dd></dl>') % (
        esc(UI["phone"][lang]), ph(SITE["phone"]), esc(UI["wa"][lang]), ph(SITE["whatsapp"]), esc(UI["email"][lang]), ph(SITE["email"]), esc(UI["addr"][lang]), ph(SITE["street"]), SITE["postal"], SITE["city"], SITE["country"], SITE["instagram"], SITE["linkedin"])
    body = pagehead(lang, k, esc(P["h1"][lang]), P["p"][lang], trail=trail) + '<section class="wrap sec cgrid"><div>%s</div>%s</section>' % (dl, form)
    return layout(lang, k, P["title"][lang], P["desc"][lang], body, trail=trail)

def render(lang, key):
    if key == "home": return page_home(lang)
    if key.startswith("cat:"): return page_cat(lang, key[4:])
    if key.startswith("proj:"):
        _, c, n = key.split(":"); return page_proj(lang, c, int(n))
    return globals()["page_" + {}.get(key, key)](lang)

# ------------------------------------------------------------------ assets
def read(n):
    p = os.path.join(HERE, n)
    return open(p, encoding="utf-8").read() if os.path.exists(p) else ""

LOGO_FILE = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="32" fill="#0d0d0c"/><path d="M14 48V18l18 18 18-18v30" fill="none" stroke="#fff" stroke-width="3.5"/><path d="M22 48V30l10 10 10-10v18" fill="none" stroke="#c9a45c" stroke-width="3.5"/></svg>'

def llms():
    L = ["# Metric Architecture Studio", "",
         "> Architecture studio based in Prishtina, Kosovo. Focus on residential and mixed-use projects. In Kosovo: full architectural design, interior design, technical documentation, permit documents and construction supervision. Worldwide: complete architectural design delivered remotely to clients in any country, open to collaborations worldwide. Languages: Albanian, English, German.", "",
         "Key facts:", "- Location: Prishtina, Kosovo", "- Founded: February 2016. Founder: Arberie Imeri.",
         "- Kosovo clients: design + permit documentation + engineer coordination + construction supervision on site.",
         "- Clients abroad: remote architectural design, drawings (PDF/DWG), 3D visualization. A locally licensed architect/engineer signs the permit application where required. No construction supervision abroad.",
         "- What we design: residential buildings, private houses, interior design, warehouse projects, architectural visualization, 3D design & modeling.", "- Services: architectural design, conceptual projects, detailed design & technical documentation for building permits, project supervision & execution (Kosovo), interior design.",
         "- Contact: %s, %s, Instagram %s" % (clean(SITE["email"]), clean(SITE["phone"]), SITE["instagram"]), "", "## Pages (English)"]
    pages = {"home": HOME, "services": SERVICES_PAGE, "projects": PROJECTS_PAGE, "about": ABOUT, "faq": FAQ_PAGE, "contact": CONTACT}
    for k, d in pages.items():
        L.append("- [%s](%s): %s" % (clean(d["title"]["en"]).split(" | ")[0], absurl("en", k), clean(d["desc"]["en"])))
    L += ["", "## Project categories"] + ["- [%s](%s): %s" % (c[1]["en"], absurl("en", "cat:" + c[0]), c[2]["en"]) for c in CATS]
    L += ["", "## Selected projects"] + ["- [%s](%s): %s" % (clean(d["name"]["en"]), absurl("en", "proj:%s:%s" % tuple(key.rsplit("-", 1))), clean(d["text"]["en"])) for key, d in PROJ.items()]
    L += ["", "## Other languages", "- Shqip: %s" % absurl("sq", "home"), "- Deutsch: %s" % absurl("de", "home"), "", "## FAQ"]
    L += ["- **%s** %s" % (clean(q["en"]), clean(a["en"])) for q, a in FAQ]
    return "\n".join(L) + "\n"

def main():
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(os.path.join(OUT, "assets"))
    n = 0
    for lang in LANGS:
        for key in ALLKEYS:
            d = os.path.join(OUT, *dirof(lang, key)); os.makedirs(d, exist_ok=True)
            open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(render(lang, key)); n += 1
    open(os.path.join(OUT, "assets/site.css"), "w", encoding="utf-8").write(read("site.css"))
    open(os.path.join(OUT, "assets/site.js"), "w", encoding="utf-8").write(read("site.js"))
    open(os.path.join(OUT, "assets/logo.svg"), "w").write(LOGO_FILE)
    open(os.path.join(OUT, ".nojekyll"), "w").close()  # GitHub Pages: serve files as-is
    open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8").write(llms())
    bots = "".join("User-agent: %s\nAllow: /\n" % b for b in ("GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "PerplexityBot", "Google-Extended"))
    open(os.path.join(OUT, "robots.txt"), "w").write("User-agent: *\nAllow: /\n\n# AI search crawlers are welcome\n%s\nSitemap: %s/sitemap.xml\n" % (bots, D))
    urls = []
    for lang in LANGS:
        for key in ALLKEYS:
            alt = "".join('<xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (LOCALE[l], absurl(l, key)) for l in LANGS)
            urls.append("<url><loc>%s</loc><lastmod>%s</lastmod>%s</url>" % (absurl(lang, key), TODAY, alt))
    open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(urls) + "\n</urlset>\n")
    print("built %d pages -> %s" % (n, OUT))

if __name__ == "__main__":
    main()
