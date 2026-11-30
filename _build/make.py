# Assemble the site pages: shared head, nav, footer + each page's own body.
# Usage: python3 _build/make.py   (run from the site folder)
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
parts = root / '_build' / 'parts'

SITE = 'https://gatewaymetalindustries.com/'
PHONE = '919769655152'          # used for tel: and wa.me links
PHONE_SHOWN = '+91 97696 55152'

PAGES = {
  # file: (title, description, nav item, uses the 3D intro)
  'index.html':     ('Tin Box & Tin Can Manufacturer in Mumbai — Gateway Metal Industries',
                     'Tin box and tin can manufacturer in Mumbai since 1975, supplying all over India. Spice, paint, chemical and cookie tins, 50 ml to 1 kg, or any size to order.', None, True),
  'catalogue.html': ('Tin Boxes & Tin Cans Catalogue — Gateway Metal Industries, Mumbai',
                     '19 standard tin boxes and tin cans, 50 ml to 1 kg: curry powder tins, paint and adhesive tins, dye and chemical boxes, cookie tins and rectangular metal boxes.', 'Catalogue', False),
  'process.html':   ('How Tin Containers Are Made & How to Order — Gateway Metal Industries',
                     'How we make tin boxes and tin cans at our works in Taloja MIDC, Navi Mumbai, from tinplate sheet to cap, and how bulk orders work, from enquiry to dispatch.', 'Process', False),
  'about.html':     ('About — Tin Box Makers in Mumbai since 1975 | Gateway Metal Industries',
                     'A family tin box and tin container manufacturer since 1975, from a workshop in Lower Parel, Mumbai to our works in Taloja MIDC, Navi Mumbai.', 'About', False),
  'contact.html':   ('Contact — Tin Container Manufacturer, Taloja MIDC, Navi Mumbai | Gateway',
                     'Get a quote for tin boxes, tin cans and metal containers, delivered all over India. WhatsApp or call +91 97696 55152, or visit our works in Taloja MIDC.', 'Contact', False),
  '404.html':       ('Page not found — Gateway Metal Industries', 'This page does not exist.', None, False),
}
MARK = '<svg viewBox="120 398 1022 405" fill="currentColor" aria-hidden="true"><path d="M127 492 215 403H515L448 490H253L213 530V672L253 713H418V645H290L350 569H510V798H215L127 712Z"/><path d="M550 403H653L784 584 913 403H1005V798H915V548L780 733 640 545V798H550Z"/><path d="M1045 403H1133L1045 495Z"/><path d="M1045 525 1137 430V798H1045Z"/></svg>'
WA = f'https://wa.me/{PHONE}'

BIZ = '''{"@type":"LocalBusiness","@id":"%s#business","name":"Gateway Metal Industries","alternateName":"GMI",
"description":"Tin box, tin can and metal container manufacturer in Mumbai since 1975, supplying brands all over India: spice tins, paint and adhesive tins, dye and chemical boxes, cookie tins and custom tinplate packaging.",
"url":"%s","logo":"%simg/og.png","image":"%simg/og.png","telephone":"+91-%s-%s","email":"sales@gatewaymetalindustries.com",
"foundingDate":"1975","founder":{"@type":"Person","name":"Ismail Sulemanji Patrawala"},
"address":{"@type":"PostalAddress","streetAddress":"A87, MIDC Taloja","addressLocality":"Panvel","addressRegion":"Maharashtra","postalCode":"410208","addressCountry":"IN"},
"hasMap":"https://maps.google.com/?q=Gateway+Metal+Industries,+A87,+MIDC+Taloja,+Panvel,+Maharashtra+410208",
"areaServed":{"@type":"Country","name":"India"},
"openingHoursSpecification":{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],"opens":"09:00","closes":"18:00"},
"knowsAbout":["Tin boxes","Tin cans","Metal containers","Tinplate packaging","Spice tins","Paint tins","Chemical tins","Cookie tins"]}''' % (SITE, SITE, SITE, SITE, PHONE[2:7], PHONE[7:])

def ld(name, page):
    """Structured data for Google: the business (home, contact) and a breadcrumb trail (inner pages)."""
    graph = []
    if name in ('index.html', 'contact.html'):
        graph.append(BIZ)
    if name == 'index.html':
        graph.append('{"@type":"WebSite","@id":"%s#site","url":"%s","name":"Gateway Metal Industries","publisher":{"@id":"%s#business"}}' % (SITE, SITE, SITE))
    elif name != '404.html':
        graph.append('{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"%s"},'
                     '{"@type":"ListItem","position":2,"name":"%s","item":"%s%s"}]}' % (SITE, page, SITE, name))
    if not graph:
        return ''
    return '<script type="application/ld+json">\n{"@context":"https://schema.org","@graph":[\n' + ',\n'.join(graph) + ']}\n</script>\n'

# The catalogue grid is written into catalogue.html (not drawn by JS) so search engines see every tin.
import json, re, html as H
def products():
    src = (root / 'js' / 'data.js').read_text()
    uses = dict(re.findall(r"^\s+(\w+): '([^']+)'", src[src.index('USES'):src.index('};')], re.M))
    rows = re.findall(r'^\s*(\{ id:.*\})\s*,?\s*$', src, re.M)
    items = [json.loads(re.sub(r"(\w+):", r'"\1":', r.replace("'", '"'))) for r in rows]
    return uses, items

def dims(p):
    d = [f'{x:g}' for x in p['dims']]
    return f'Ø {d[0]} × {d[1]} cm' if len(d) == 2 else ' × '.join(d) + ' cm'

def grid():
    uses, items = products()
    assert len(items) == 19, len(items)
    return '<div class="grid" data-grid>\n' + '\n'.join(tile(p, uses) for p in items) + '\n</div>'

RANGE_IDS = ['gmi-02', 'gmi-15', 'gmi-17', 'gmi-08', 'gmi-13', 'gmi-10', 'gmi-19', 'gmi-06']
def range_strip():
    """The home page's swipeable strip of real tins; each opens that tin in the catalogue."""
    uses, items = products()
    by = {p['id']: p for p in items}
    cards = []
    for i in RANGE_IDS:
        p = by[i]; n = H.escape(p['name'])
        cards.append(f'    <a class="r-card" href="{slug(p)}"><span class="code">{i.upper()}</span>'
                     f'<span class="r-img"><img src="img/p/sm/{p["img"]}.1.jpg" alt="{n}, made by Gateway Metal Industries" loading="lazy" width="540" height="720"></span>'
                     f'<b>{n}</b><span class="dim">{dims(p)}</span></a>')
    return '<div class="r-track" tabindex="0" aria-label="Some of our tins">\n' + '\n'.join(cards) + '\n  </div>'

def nav(cur):
    link = lambda name, href: f'<a href="{href}"' + (' aria-current="page"' if name == cur else '') + f'>{name}</a>'
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="nav" aria-label="Main">
  <div class="nav-in">
    <a class="mark" href="index.html" aria-label="Gateway Metal Industries, home">{MARK}</a>
    <nav class="links">{link('Catalogue','catalogue.html')}{link('Process','process.html')}{link('About','about.html')}{link('Contact','contact.html')}</nav>
    <a class="nav-cta" href="{WA}" target="_blank" rel="noopener">WhatsApp</a>
    <button class="menu-btn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="sheet"><span></span></button>
  </div>
</header>
<div class="sheet" id="sheet" role="dialog" aria-modal="true" aria-label="Menu">
  <div class="sheet-top"><span class="mark">{MARK}</span><button class="sheet-close" type="button" aria-label="Close menu"><span></span></button></div>
  <nav><a href="index.html">Home</a><a href="catalogue.html">Catalogue</a><a href="process.html">Process</a><a href="about.html">About</a><a href="contact.html">Contact</a></nav>
  <a class="btn" href="{WA}" target="_blank" rel="noopener">WhatsApp {PHONE_SHOWN}</a>
</div>
"""

FOOT = f"""<footer class="foot">
  <div class="wrap">
    <div class="foot-grid">
      <div><span class="mark" role="img" aria-label="Gateway Metal Industries">{MARK}</span><p>Tin boxes, tin cans and metal containers.<br>Made by a family business in Navi Mumbai since 1975.<br>Delivered all over India.</p></div>
      <div><h2>Tins</h2><ul><li><a href="spice-tins.html">Spice tins</a></li><li><a href="paint-tins.html">Paint tins</a></li><li><a href="chemical-tins.html">Chemical tins</a></li><li><a href="tin-boxes.html">Tin boxes</a></li><li><a href="catalogue.html">All 19 tins</a></li></ul></div>
      <div><h2>Company</h2><ul><li><a href="process.html">Process</a></li><li><a href="about.html">About</a></li><li><a href="contact.html">Contact</a></li></ul></div>
      <div><h2>Talk to us</h2><ul><li><a href="{WA}" target="_blank" rel="noopener">WhatsApp</a></li><li><a href="tel:+{PHONE}">{PHONE_SHOWN}</a></li><li><a href="mailto:sales@gatewaymetalindustries.com">Email us</a></li></ul></div>
      <div><h2>The works</h2><p>A87, MIDC Taloja<br>Panvel, Maharashtra 410208<br>Mon–Sat, 9:00–18:00</p></div>
    </div>
    <div class="foot-base"><span>© Gateway Metal Industries</span><span>Est. 1975 · Taloja MIDC · Navi Mumbai</span></div>
  </div>
</footer>"""

import hashlib
def bust(html):
    """Stamp local CSS/JS links with a hash of the file, so phones fetch a changed file
    straight away instead of using a cached copy (GitHub Pages lets browsers keep files 10 min)."""
    def tag(m):
        f = root / m.group(2)
        return f'{m.group(1)}="{m.group(2)}?v={hashlib.md5(f.read_bytes()).hexdigest()[:8]}"'
    return re.sub(r'(href|src)="(site\.css|js/[\w-]+\.js)"', tag, html)

import datetime, urllib.parse
MONO, LAZY = ' class="mono"', ' loading="lazy"'
TODAY = datetime.date.today().isoformat()

def page(name, title, desc, cur, three, main, scripts, extra_ld='', og_img=None, og_alt=None, std_ld=True):
    """One finished HTML page: shared head, nav and footer around the page's own content."""
    url = SITE if name == 'index.html' else SITE + name
    lost = name == '404.html'
    # 404 is served from any path, so it resolves its links from the site root
    index_meta = '<base href="/">\n<meta name="robots" content="noindex">' if lost else f'<link rel="canonical" href="{url}">'
    og = og_img or f'{SITE}img/og.png'
    og_dims = '' if og_img else '<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
    t, d = H.escape(title), H.escape(desc)
    html = f'''<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
{index_meta}
<meta name="theme-color" content="#ECEEEF">
<meta name="geo.region" content="IN-MH">
<meta name="geo.placename" content="Taloja MIDC, Navi Mumbai">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_IN">
<meta property="og:site_name" content="Gateway Metal Industries">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
{og_dims}<meta property="og:image:alt" content="{H.escape(og_alt or 'Gateway Metal Industries logo, est. 1975')}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32x32.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..700&family=Geist+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="site.css">
<script>document.documentElement.classList.add('js')</script>
{ld(name, cur) if std_ld else ''}{extra_ld}{'<script type="importmap">{ "imports": { "three": "https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.min.js" } }</script>' if three else ''}
</head>
<body>
{nav(cur)}
<main id="main">
{main.strip()}
</main>
{FOOT}
<script src="js/site.js"></script>
{scripts.strip()}
</body>
</html>
'''
    (root / name).write_text(bust(html))
    print('wrote', name)

def jsonld(*objs):
    return '<script type="application/ld+json">\n' + json.dumps({'@context': 'https://schema.org', '@graph': list(objs)}, ensure_ascii=False, indent=1) + '\n</script>\n'

def crumbs(*trail):
    return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + (u if u != 'index.html' else '')} for i, (n, u) in enumerate(trail)]}

def crumb_nav(*trail):
    links = ' <span aria-hidden="true">/</span> '.join(f'<a href="{u}">{H.escape(n)}</a>' for n, u in trail[:-1])
    return f'<nav class="crumbs label" aria-label="Breadcrumb">{links} <span aria-hidden="true">/</span> <span aria-current="page">{H.escape(trail[-1][0])}</span></nav>'

# ── The four kinds of tin, each with its own landing page ──
CATS = {
  'spice': dict(file='spice-tins.html', crumb='Spice tins',
    title='Spice Tin Boxes & Curry Powder Tins — Manufacturer in Mumbai | Gateway',
    desc='Curry powder tin boxes from 125 g to 500 g and round slip-lid cookie tins, made in Navi Mumbai since 1975. Plain tinplate or lacquered. Get a quote on WhatsApp.',
    label='Spice tin manufacturer · Mumbai', h='Tins for spices<br>&amp; food.',
    intro='Plug-lid curry powder boxes from 125&nbsp;g to 500&nbsp;g, and round slip-lid tins for biscuits, sweets and dry foods. Gateway has made tins for Mumbai’s spice merchants since 1975, and every one is still made at our own works in Taloja MIDC.'),
  'paint': dict(file='paint-tins.html', crumb='Paint tins',
    title='Paint & Adhesive Tins, 50–500 ml — Lever-Lid Tin Manufacturer, Mumbai',
    desc='Round lever-lid paint and adhesive tins from 50 ml to 500 ml, made in Navi Mumbai by Gateway Metal Industries. Plain tinplate or lacquered. Ask for a price on WhatsApp.',
    label='Paint tin manufacturer · Mumbai', h='Tins for paints<br>&amp; adhesives.',
    intro='Round lever-lid tins from 50&nbsp;ml to 500&nbsp;ml for paints and adhesives. The lid presses into a ring seamed onto the body, so the tin closes tight again after every use.'),
  'chemical': dict(file='chemical-tins.html', crumb='Chemical tins',
    title='Dye & Chemical Tin Boxes, 1 kg — Tin Container Manufacturer in Mumbai',
    desc='Square 1 kg plug-lid tin boxes for dyes, powders and chemicals, made in Navi Mumbai by Gateway Metal Industries since 1975. Plain tinplate or lacquered.',
    label='Chemical tin manufacturer · Mumbai', h='Tins for dyes<br>&amp; chemicals.',
    intro='Square plug-lid boxes that hold 1&nbsp;kg, in a standard and a tall size, for dyes, powders and chemicals. Gateway has made them for dye and chemical companies for decades.'),
  'general': dict(file='tin-boxes.html', crumb='Tin boxes',
    title='Rectangular, Square & Mini Tin Boxes — Tin Box Manufacturer in Mumbai',
    desc='Rectangular tin boxes, square tin containers and mini tin boxes in eight sizes, made in Navi Mumbai by Gateway Metal Industries. Plain tinplate or lacquered.',
    label='Tin box manufacturer · Mumbai', h='Rectangular, square<br>&amp; mini tin boxes.',
    intro='Flat and deep rectangular tins up to 33&nbsp;×&nbsp;22.5&nbsp;cm, square containers and mini boxes, for any product that needs a tin. Every size here can be made plain or lacquered.'),
}

def slug(p):
    return re.sub(r'[^a-z0-9]+', '-', p['name'].lower().replace('&', '')).strip('-') + '.html'

def lid_of(p):
    # only where the photos make it certain (same rule as the catalogue's lightbox)
    return 'Lever lid' if p['use'] == 'paint' else 'Slip lid' if p['id'] in ('gmi-02', 'gmi-04') else None

def shape(p):
    if len(p['dims']) == 2: return 'round'
    return 'square' if p['dims'][0] == p['dims'][1] else 'rectangular'

def tile(p, uses):
    n = H.escape(p['name'])
    return (f'  <a class="card" href="{slug(p)}" data-id="{p["id"]}" data-use="{p["use"]}" aria-label="{n}">\n'
            f'    <span class="code">{p["id"].upper()}</span>\n'
            f'    <span class="card-img"><img src="img/p/sm/{p["img"]}.1.jpg" alt="{n}, {shape(p)} tinplate tin made by Gateway Metal Industries, Mumbai" loading="lazy" width="540" height="720"></span>\n'
            f'    <span class="card-body"><b>{n}</b><span class="dim">{dims(p)}</span><small>{H.escape(uses[p["use"]])}{" · " + p["fill"] if p.get("fill") else ""}</small></span>\n'
            f'  </a>')

def product_ld(p, uses):
    props = [{'@type': 'PropertyValue', 'name': 'Size', 'value': dims(p)}, {'@type': 'PropertyValue', 'name': 'Material', 'value': 'Tinplate'},
             {'@type': 'PropertyValue', 'name': 'Finish', 'value': 'Plain tinplate or lacquered'}]
    if p.get('fill'): props.append({'@type': 'PropertyValue', 'name': 'Holds', 'value': p['fill']})
    if lid_of(p): props.append({'@type': 'PropertyValue', 'name': 'Lid', 'value': lid_of(p)})
    return {'@type': 'Product', '@id': SITE + slug(p) + '#tin', 'name': p['name'], 'sku': p['id'].upper(), 'mpn': p['id'].upper(),
            'url': SITE + slug(p), 'category': uses[p['use']] + ' tins', 'material': 'Tinplate',
            'image': [f'{SITE}img/p/lg/{p["img"]}.{v}.jpg' for v in (1, 2, 3)],
            'description': f'{p["name"]}: a {shape(p)} tinplate tin, {dims(p)}, made by Gateway Metal Industries in Navi Mumbai.',
            'brand': {'@type': 'Brand', 'name': 'Gateway Metal Industries'}, 'manufacturer': {'@id': SITE + '#business'}, 'additionalProperty': props}

def build_tins():
    uses, items = products()
    for p in items:
        n, sl, c = H.escape(p['name']), slug(p), CATS[p['use']]
        rows = [('Code', p['id'].upper(), True), ('Size', dims(p), True)]
        if p.get('fill'): rows.append(('Holds', p['fill'], True))
        if lid_of(p): rows.append(('Lid', lid_of(p), False))
        rows += [('Shape', shape(p).capitalize(), False), ('Material', 'Tinplate', False), ('Finish', 'Plain tinplate or lacquered', False), ('Used for', uses[p['use']], False)]
        specs = '\n'.join(f'        <dt>{k}</dt><dd{MONO if m else ""}>{H.escape(v)}</dd>' for k, v, m in rows)
        msg = urllib.parse.quote(f"Hi Gateway, I'd like a price for the {p['name']} ({p['id'].upper()}, {dims(p)}). Quantity: ")
        shots = '\n'.join(f'      <img src="img/p/lg/{p["img"]}.{v}.jpg" alt="{n}, view {v}: {shape(p)} tinplate tin by Gateway Metal Industries" width="1050" height="1400"{LAZY if v > 1 else ""}>' for v in (1, 2, 3))
        related = [q for q in items if q['use'] == p['use'] and q['id'] != p['id']][:4]
        if len(related) < 3: related += [q for q in items if q['use'] != p['use']][:4 - len(related)]
        about = (f'The {p["name"].lower()} is a {shape(p)} tinplate tin, {dims(p)}' + (f', that holds {p["fill"]}' if p.get('fill') else '') +
                 f'. Gateway makes it at our works in Taloja MIDC, Navi Mumbai, in plain tinplate or lacquered, for {uses[p["use"]].lower()}, and delivers it anywhere in India.')
        trail = [('Home', 'index.html'), ('Catalogue', 'catalogue.html'), (c['crumb'], c['file']), (p['name'], sl)]
        main = f'''<div class="wrap tin-page">
  {crumb_nav(*trail)}
  <div class="tin">
    <div class="tin-shots">
{shots}
    </div>
    <div class="tin-info">
      <h1 class="h1-pair"><span class="label"><b>{p["id"].upper()}</b> · {H.escape(uses[p["use"]])} tin</span><span class="d2">{n}</span></h1>
      <p class="lead">{H.escape(about)}</p>
      <dl class="lb-specs">
{specs}
      </dl>
      <div class="lb-actions">
        <a class="btn" href="https://wa.me/{PHONE}?text={msg}" target="_blank" rel="noopener">Ask for a price on WhatsApp</a>
        <a class="btn btn--ghost" href="mailto:sales@gatewaymetalindustries.com?subject={urllib.parse.quote('Quote: ' + p['name'])}&amp;body={msg}">Email us</a>
      </div>
      <p class="note">Need a different size? We make tins to your drawing or sample, and send a sample tin before production. <a class="more" href="contact.html">Get a quote</a></p>
    </div>
  </div>
  <section class="tin-more" aria-labelledby="more-h">
    <h2 class="d3" id="more-h">More {H.escape(uses[p["use"]].lower())} tins</h2>
    <div class="grid">
{chr(10).join(tile(q, uses) for q in related)}
    </div>
  </section>
</div>'''
        title = f'{p["name"]} | Tin Manufacturer in Mumbai — Gateway'
        desc = f'{p["name"]} ({p["id"].upper()}): {shape(p)} tinplate tin, {dims(p)}' + (f', holds {p["fill"]}' if p.get('fill') else '') + '. Made in Navi Mumbai, delivered all over India. Ask for a price on WhatsApp.'
        page(sl, title, desc, 'Catalogue', False, main, '', jsonld(crumbs(*trail), product_ld(p, uses)),
             og_img=f'{SITE}img/p/lg/{p["img"]}.1.jpg', og_alt=f'{p["name"]} by Gateway Metal Industries', std_ld=False)
    for use, c in CATS.items():
        mine = [p for p in items if p['use'] == use]
        trail = [('Home', 'index.html'), ('Catalogue', 'catalogue.html'), (c['crumb'], c['file'])]
        others = ' · '.join(f'<a href="{o["file"]}">{o["crumb"]}</a>' for u, o in CATS.items() if u != use)
        main = f'''<div class="wrap">
  <header class="page-head page-head--tight">
    {crumb_nav(*trail)}
    <h1 class="h1-pair"><span class="label"><b>{len(mine)} tins</b> · {c["label"]}</span><span class="d1">{c["h"]}</span></h1>
    <p class="lead">{c["intro"]}</p>
  </header>
  <div class="grid cat-grid">
{chr(10).join(tile(p, uses) for p in mine)}
  </div>
  <div class="cat-foot">
    <p class="label">Also: {others} · <a href="catalogue.html">All 19 tins</a></p>
  </div>
  <div class="cta-band reveal">
    <div>
      <h2 class="d2">Need a size<br>that isn’t here?</h2>
      <p class="lead">Send a drawing or a sample tin. We make a sample first, and nothing goes into production until you approve it.</p>
    </div>
    <div class="acts"><a class="btn" href="https://wa.me/{PHONE}" target="_blank" rel="noopener">WhatsApp us</a><a class="btn btn--ghost" href="contact.html">Other ways</a></div>
  </div>
</div>'''
        lst = {'@type': 'ItemList', 'name': c['crumb'], 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': SITE + slug(p), 'name': p['name']} for i, p in enumerate(mine)]}
        page(c['file'], c['title'], c['desc'], 'Catalogue', False, main, '', jsonld(crumbs(*trail), lst), std_ld=False)
    return items

def sitemap(items):
    """Every page, plus the tin photos for Google Images."""
    uses, _ = products()
    def u(path, pri, imgs=()):
        im = ''.join(f'<image:image><image:loc>{SITE}{i}</image:loc><image:title>{H.escape(t)}</image:title></image:image>' for i, t in imgs)
        return f'  <url><loc>{SITE}{path}</loc><lastmod>{TODAY}</lastmod><priority>{pri}</priority>{im}</url>'
    rows = [u('', '1.0'), u('catalogue.html', '0.9', [(f'img/p/lg/{p["img"]}.1.jpg', p['name']) for p in items]),
            *[u(c['file'], '0.8') for c in CATS.values()],
            *[u(slug(p), '0.7', [(f'img/p/lg/{p["img"]}.{v}.jpg', f'{p["name"]}, view {v}') for v in (1, 2, 3)]) for p in items],
            u('process.html', '0.6'), u('about.html', '0.6'), u('contact.html', '0.8')]
    (root / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + '\n'.join(rows) + '\n</urlset>\n')
    print('wrote sitemap.xml', len(rows), 'urls')

for name, (title, desc, cur, three) in PAGES.items():
    body = (parts / name).read_text().replace('@@NEXT@@', (parts / '_next.html').read_text()).replace('<div class="grid" data-grid></div>', grid()).replace('@@RANGE@@', range_strip())
    main, scripts = body.split('<!--SCRIPTS-->')
    extra = ''
    if name == 'index.html' and (parts / '_faq.json').exists():
        qa = json.loads((parts / '_faq.json').read_text())
        extra = jsonld({'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub('<[^>]+>', '', a)}} for q, a in qa]})
        main = main.replace('@@FAQ@@', '\n'.join(f'      <details class="faq-item reveal"><summary>{H.escape(q)}</summary><p>{a}</p></details>' for q, a in qa))
    if name == 'catalogue.html':
        uses, items = products()
        extra = jsonld({'@type': 'ItemList', 'name': 'Gateway Metal Industries tin catalogue', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': SITE + slug(p), 'name': p['name']} for i, p in enumerate(items)]})
    page(name, title, desc, cur, three, main, scripts, extra)

sitemap(build_tins())
