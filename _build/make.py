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
                     'Tin box, tin can and metal container manufacturer in Mumbai since 1975. Spice, paint, chemical and cookie tins from 50 ml to 1 kg, or any size to order.', None, True),
  'catalogue.html': ('Tin Boxes & Tin Cans Catalogue — Gateway Metal Industries, Mumbai',
                     '19 standard tin boxes and tin cans, 50 ml to 1 kg: curry powder tins, paint and adhesive tins, dye and chemical boxes, cookie tins and rectangular metal boxes.', 'Catalogue', False),
  'process.html':   ('How Tin Containers Are Made & How to Order — Gateway Metal Industries',
                     'How we make tin boxes and tin cans at our works in Taloja MIDC, Navi Mumbai, from tinplate sheet to cap, and how bulk orders work: enquiry, quote, sample, production, dispatch.', 'Process', False),
  'about.html':     ('About — Tin Box Makers in Mumbai since 1975 | Gateway Metal Industries',
                     'A family tin box and tin container manufacturer since 1975, from a workshop in Lower Parel, Mumbai to our works in Taloja MIDC, Navi Mumbai.', 'About', False),
  'contact.html':   ('Contact — Tin Container Manufacturer, Taloja MIDC, Navi Mumbai | Gateway',
                     'Get a quote for tin boxes, tin cans and metal containers. WhatsApp or call +91 97696 55152, or visit A87, MIDC Taloja, Panvel, Maharashtra 410208.', 'Contact', False),
  '404.html':       ('Page not found — Gateway Metal Industries', 'This page does not exist.', None, False),
}
MARK = '<svg viewBox="120 398 1022 405" fill="currentColor" aria-hidden="true"><path d="M127 492 215 403H515L448 490H253L213 530V672L253 713H418V645H290L350 569H510V798H215L127 712Z"/><path d="M550 403H653L784 584 913 403H1005V798H915V548L780 733 640 545V798H550Z"/><path d="M1045 403H1133L1045 495Z"/><path d="M1045 525 1137 430V798H1045Z"/></svg>'
WA = f'https://wa.me/{PHONE}'

BIZ = '''{"@type":"LocalBusiness","@id":"%s#business","name":"Gateway Metal Industries","alternateName":"GMI",
"description":"Tin box, tin can and metal container manufacturer in Mumbai since 1975: spice tins, paint and adhesive tins, dye and chemical boxes, cookie tins and custom tinplate packaging.",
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
    cards = []
    for p in items:
        n = H.escape(p['name'])
        extra = f" · {p['fill']}" if p.get('fill') else ''
        cards.append(
            f'  <button class="card" type="button" data-id="{p["id"]}" data-use="{p["use"]}" aria-label="View photos of {n}">\n'
            f'    <span class="card-img"><img src="img/p/sm/{p["img"]}.1.jpg" alt="{n}, tinplate, made by Gateway Metal Industries" loading="lazy" width="540" height="720"></span>\n'
            f'    <span class="card-body"><b>{n}</b><span class="mono">{dims(p)}</span><small>{H.escape(uses[p["use"]])}{extra}</small></span>\n'
            f'  </button>')
    assert len(cards) == 19, len(cards)
    return '<div class="grid" data-grid>\n' + '\n'.join(cards) + '\n</div>'

def nav(cur):
    link = lambda name, href: f'<a href="{href}"' + (' aria-current="page"' if name == cur else '') + f'>{name}</a>'
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="nav" aria-label="Main">
  <a class="mark" href="index.html" aria-label="Gateway Metal Industries, home">{MARK}</a>
  <nav class="links">{link('Catalogue','catalogue.html')}{link('Process','process.html')}{link('About','about.html')}{link('Contact','contact.html')}</nav>
  <a class="pill" href="{WA}" target="_blank" rel="noopener">WhatsApp</a>
  <button class="menu-btn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="sheet"><span></span></button>
</header>
<div class="sheet" id="sheet" role="dialog" aria-modal="true" aria-label="Menu">
  <div class="sheet-top"><img src="img/gmi.svg" alt="Gateway Metal Industries"><button class="sheet-close" type="button" aria-label="Close menu">×</button></div>
  <nav><a href="index.html">Home</a><a href="catalogue.html">Catalogue</a><a href="process.html">Process</a><a href="about.html">About</a><a href="contact.html">Contact</a></nav>
  <a class="btn btn--red" href="{WA}" target="_blank" rel="noopener">WhatsApp {PHONE_SHOWN}</a>
</div>
'''

FOOT = f'''<footer class="foot">
  <div class="wrap">
    <div class="foot-grid">
      <div><span class="flogo" role="img" aria-label="Gateway Metal Industries">{MARK}</span><p>Tinplate containers for spices, paints and chemicals.<br>Family-made in Mumbai since 1975.</p></div>
      <div><h2>Site</h2><ul><li><a href="catalogue.html">Catalogue</a></li><li><a href="process.html">Process</a></li><li><a href="about.html">About</a></li><li><a href="contact.html">Contact</a></li></ul></div>
      <div><h2>Talk to us</h2><ul><li><a href="{WA}" target="_blank" rel="noopener">WhatsApp</a></li><li><a href="tel:+{PHONE}">{PHONE_SHOWN}</a></li><li><a href="mailto:sales@gatewaymetalindustries.com">sales@gatewaymetalindustries.com</a></li></ul></div>
      <div><h2>Works</h2><p>A87, MIDC Taloja<br>Panvel, Maharashtra 410208<br>Mon–Sat, 9:00–18:00 IST</p></div>
    </div>
    <div class="foot-base"><span>© Gateway Metal Industries</span><span>Taloja · Navi Mumbai · India</span></div>
  </div>
</footer>'''

import hashlib
def bust(html):
    """Stamp local CSS/JS links with a hash of the file, so phones fetch a changed file
    straight away instead of using a cached copy (GitHub Pages lets browsers keep files 10 min)."""
    def tag(m):
        f = root / m.group(2)
        return f'{m.group(1)}="{m.group(2)}?v={hashlib.md5(f.read_bytes()).hexdigest()[:8]}"'
    return re.sub(r'(href|src)="(site\.css|js/[\w-]+\.js)"', tag, html)

for name, (title, desc, cur, three) in PAGES.items():
    body = (parts / name).read_text().replace('@@NEXT@@', (parts / '_next.html').read_text()).replace('<div class="grid" data-grid></div>', grid())
    main, scripts = body.split('<!--SCRIPTS-->')
    url = SITE if name == 'index.html' else SITE + name
    lost = name == '404.html'
    # 404 is served from any path, so it resolves its links from the site root
    index_meta = '<base href="/">\n<meta name="robots" content="noindex">' if lost else f'<link rel="canonical" href="{url}">'
    html = f'''<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{index_meta}
<meta name="theme-color" content="#EEEDE9">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Gateway Metal Industries">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}img/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Gateway Metal Industries logo, est. 1975">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32x32.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@200..600&family=Geist+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="site.css">
<script>document.documentElement.classList.add('js')</script>
{ld(name, cur)}{'<script type="importmap">{ "imports": { "three": "https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.min.js" } }</script>' if three else ''}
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
