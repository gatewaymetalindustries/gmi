# gatewaymetalindustries.com

Static site for Gateway Metal Industries, hosted on GitHub Pages (`CNAME`).

| Path | What it is |
| --- | --- |
| `index.html` | Home: the exploded-view gold tin (3D, assembles on scroll), then links to every page. |
| `catalogue.html` | All 19 standard tins with filters and a photo lightbox. |
| `process.html` | How a tin is made, and how orders work. |
| `about.html`, `contact.html`, `404.html` | The rest. |
| `site.css` | All styles. |
| `js/data.js` | **The catalogue.** Add or edit a tin here. |
| `js/intro-xray.js`, `js/tinlib.js`, `js/art.js` | The 3D tin on the home page (three.js from jsDelivr). |
| `img/p/sm`, `img/p/lg` | Product photos, 720 px and 1400 px JPEGs, named `<img number>.<1-3>.jpg`. |

## Editing

The pages are assembled from `_build/parts/` by `_build/make.py`, which holds the shared header, footer and the phone number.
Edit a part (or the number in `make.py`), then run:

    python3 _build/make.py

The build stamps `site.css` and the page scripts with `?v=<hash>`, so visitors get changes straight away.
Modules imported from those scripts (`tinlib.js`, `art.js`, `data.js`) are not stamped: if you change one, also touch the script that imports it.

## Preview locally

    python3 -m http.server 8000

then open http://localhost:8000.
