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
  'index.html':     ('Gateway Metal Industries — Tin crafters since 1975', 'Tinplate containers for spices, paints and chemicals, made in Mumbai since 1975. 19 standard tins from 50 ml to 1 kg, and any size to order.', None, True),
  'catalogue.html': ('Catalogue — Gateway Metal Industries', '19 standard tins from 50 ml to 1 kg: cookie tins, curry powder boxes, paint tins and chemical boxes.', 'Catalogue', False),
  'process.html':   ('Process — Gateway Metal Industries', 'How a Gateway tin is made, from sheet to cap, and how we take orders: enquiry, quote, sample, production, dispatch.', 'Process', False),
  'about.html':     ('About — Gateway Metal Industries', 'A family tin maker since 1975, from Lower Parel to Taloja MIDC.', 'About', False),
  'contact.html':   ('Contact — Gateway Metal Industries', 'WhatsApp, call or email us for a quote. A87, MIDC Taloja, Panvel, Maharashtra 410208.', 'Contact', False),
  '404.html':       ('Page not found — Gateway Metal Industries', 'This page does not exist.', None, False),
}
MARK = '<svg viewBox="120 398 1022 405" fill="currentColor" aria-hidden="true"><path d="M127 492 215 403H515L448 490H253L213 530V672L253 713H418V645H290L350 569H510V798H215L127 712Z"/><path d="M550 403H653L784 584 913 403H1005V798H915V548L780 733 640 545V798H550Z"/><path d="M1045 403H1133L1045 495Z"/><path d="M1045 525 1137 430V798H1045Z"/></svg>'
WA = f'https://wa.me/{PHONE}'

ORG = f'''<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Organization","name":"Gateway Metal Industries","url":"{SITE}","logo":"{SITE}img/og.png","foundingDate":"1975",
"founder":{{"@type":"Person","name":"Ismail Sulemanji Patrawala"}},
"address":{{"@type":"PostalAddress","streetAddress":"A87, MIDC Taloja","addressLocality":"Panvel","addressRegion":"Maharashtra","postalCode":"410208","addressCountry":"IN"}},
"contactPoint":{{"@type":"ContactPoint","telephone":"+{PHONE[:2]}-{PHONE[2:7]}-{PHONE[7:]}","email":"sales@gatewaymetalindustries.com","contactType":"sales","availableLanguage":["English","Hindi"]}}}}
</script>
'''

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

for name, (title, desc, cur, three) in PAGES.items():
    body = (parts / name).read_text().replace('@@NEXT@@', (parts / '_next.html').read_text())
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
{ORG if name == 'index.html' else ''}{'<script type="importmap">{ "imports": { "three": "https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.min.js" } }</script>' if three else ''}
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
    (root / name).write_text(html)
    print('wrote', name)
