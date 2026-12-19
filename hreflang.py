"""Runs after `quarto render`. Adds hreflang links to the pages that exist in
German, French and English, so search engines treat them as one page in three
languages. German (the root) is the default (x-default)."""
import os

SITE = "https://noamschank.com/"
OUT = os.environ.get("QUARTO_PROJECT_OUTPUT_DIR", "_site")
PAGES = ["index.html", "cv.html", "publications.html", "teaching.html",
         "legaltech.html", "impressum.html"]
LANGS = {"de": "", "fr": "fr/", "en": "en/"}


def url(prefix, page):
    return SITE + prefix + ("" if page == "index.html" else page)


for page in PAGES:
    tags = "".join(
        f'<link rel="alternate" hreflang="{l}" href="{url(p, page)}">\n'
        for l, p in LANGS.items())
    tags += f'<link rel="alternate" hreflang="x-default" href="{url("", page)}">\n'
    for prefix in LANGS.values():
        path = os.path.join(OUT, prefix, page)
        if not os.path.exists(path):
            continue
        html = open(path, encoding="utf-8").read()
        if 'hreflang="x-default"' in html:
            continue
        html = html.replace("</head>", tags + "</head>", 1)
        open(path, "w", encoding="utf-8").write(html)
