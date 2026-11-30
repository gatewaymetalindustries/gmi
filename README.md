# gatewaymetalindustries.com

Static site for Gateway Metal Industries, hosted on GitHub Pages (`CNAME`).

| Path | What it is |
| --- | --- |
| `index.html` | Home: the exploded-view gold tin (3D, assembles on scroll), a strip of tins, the six stages, 1975, FAQ, quote strip. |
| `catalogue.html` | All 19 standard tins: filter sidebar, photo lightbox, each card links to the tin's own page. |
| `<tin-name>.html` | One page per tin (19), **generated** from `js/data.js` by the build. |
| `spice-tins.html`, `paint-tins.html`, `chemical-tins.html`, `tin-boxes.html` | One landing page per kind of tin, **generated**. |
| `process.html` | How a tin is made (cards slide sideways, `js/process.js`), and how orders work. |
| `about.html`, `contact.html`, `404.html` | The rest. |
| `sitemap.xml` | **Generated**: every page plus the tin photos for Google Images. |
| `site.css` | All styles. |
| `js/data.js` | **The catalogue.** Add or edit a tin here, then run the build: its page, the catalogue and the sitemap update. |
| `_build/parts/_faq.json` | The home page FAQ (shown on the page and given to Google). |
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
