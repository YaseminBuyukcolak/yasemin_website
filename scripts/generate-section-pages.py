"""Publish static views of the research and publication sections in index.html."""

from html import escape
from html.parser import HTMLParser
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parent.parent
SITE = "https://yaseminbuyukcolak.com/"
NAME = "Dr. Yasemin Büyükçolak"
VOID = frozenset("area base br col embed hr img input link meta param source track wbr".split())

PAGES = {
    "research": {
        "en": (
            "research/",
            "Graph Theory Research",
            "Research in graph theory and combinatorics by Dr. Yasemin Büyükçolak, including Hamiltonian paths, matchings, vertex-edge domination and isolation.",
        ),
        "tr": (
            "tr/arastirma/",
            "Çizge Kuramı Araştırmaları",
            "Dr. Yasemin Büyükçolak’ın çizge kuramı ve kombinatorik çalışmaları. Hamilton yolları, eşlemeler, köşe–kenar baskınlık ve yalıtım.",
        ),
    },
    "publications": {
        "en": (
            "publications/",
            "Publications and Talks",
            "Journal articles, preprints and conference talks by Dr. Yasemin Büyükçolak, with DOI, arXiv and conference programme links.",
        ),
        "tr": (
            "tr/yayinlar/",
            "Yayınlar ve Bildiriler",
            "Dr. Yasemin Büyükçolak’ın çizge kuramı ve kombinatorik alanındaki makaleleri, ön baskıları ve bildirileri.",
        ),
    },
}

NAV_ITEMS = (
    ("home", "Home", "Ana sayfa"),
    ("research", "Research", "Araştırma"),
    ("publications", "Publications", "Yayınlar"),
    ("projects", "Projects", "Projeler"),
    ("teaching", "Teaching", "Dersler"),
    ("blog", "Blog", "Blog"),
    ("cv", "CV", "Özgeçmiş"),
    ("contact", "Contact", "İletişim"),
)

PAGE_CSS = """
.section-heading{background:radial-gradient(120% 130% at 90% 100%,#7a2440 0%,#4a1a3a 40%,var(--plum) 78%);color:var(--cream);padding:clamp(32px,7vw,76px) 0}
.section-heading h1{font-size:clamp(41px,7vw,84px);line-height:1}
.section-entry{padding-block:clamp(27px,4vw,52px)}
.section-entry h2{font-size:clamp(26px,3vw,34px);margin:28px 0 10px}
.section-entry h2:first-child{margin-top:0}
.section-entry a{overflow-wrap:anywhere}
.lead{font-size:clamp(19px,2vw,22px);line-height:1.5;max-width:60ch;margin:0 0 8px}
.sub{color:var(--soft);max-width:62ch;margin:0 0 28px}
.filters{display:none}
.js .filters{display:flex}
.section-language a{display:grid;place-items:center;min-width:42px;min-height:36px;font:600 13px Figtree,sans-serif;text-decoration:none;color:#cdb5c0}
.section-language a[aria-current=page]{background:var(--cream);color:var(--plum)}
.section-language a:focus-visible{outline-offset:-3px}
footer{background:var(--plum);color:#b89aa8;font-size:14px;padding:22px 0;margin-top:24px}
footer .wrap{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px}
@media(max-width:1100px){
  html:not(.js) .nav{position:static}
  html:not(.js) #mb{display:none}
  html:not(.js) .links{display:flex;max-height:none}
  .section-language a{min-width:44px;min-height:44px}
}
@media(max-width:520px){.list .tag{display:inline-block;white-space:normal}}
"""

PAGE_JS = """
const menu = document.getElementById('mb');
const links = document.getElementById('links');
function toggleMenu(open) {
  links.classList.toggle('is-open', open);
  menu.setAttribute('aria-expanded', open);
}
menu.addEventListener('click', event => {
  const open = !links.classList.contains('is-open');
  toggleMenu(open);
  if (open && event.detail === 0) links.querySelector('a').focus();
});
menu.closest('nav').addEventListener('keydown', event => {
  if (event.key !== 'Escape' || !links.classList.contains('is-open')) return;
  toggleMenu(false);
  menu.focus();
});
links.addEventListener('click', event => {
  const link = event.target.closest('a');
  if (link && links.classList.contains('is-open')) {
    if (link.getAttribute('aria-current') === 'page') event.preventDefault();
    toggleMenu(false);
  }
});
function rememberLanguage() {
  try { localStorage.setItem('lang', document.documentElement.lang); } catch {}
}
rememberLanguage();
window.addEventListener('pageshow', rememberLanguage);

const filter = document.getElementById('pf');
if (filter) {
  filter.addEventListener('click', event => {
    const button = event.target.closest('button[data-f]');
    if (!button) return;
    filter.querySelectorAll('button').forEach(item => item.setAttribute('aria-pressed', item === button));
    document.querySelectorAll('main [data-k]').forEach(group => {
      group.hidden = button.dataset.f !== 'all' && group.dataset.k !== button.dataset.f;
    });
  });
}
"""


class LocalizedContent(HTMLParser):
    """Remove other-language elements while retaining original HTML and SVG."""

    def __init__(self, language):
        super().__init__(convert_charrefs=False)
        self.language = language
        self.parts = []
        self.depth = 0

    def handle_starttag(self, tag, attrs):
        lang = dict(attrs).get("lang")
        if self.depth or lang in {"en", "tr"} - {self.language}:
            if tag not in VOID:
                self.depth += 1
            return
        self.parts.append(self.get_starttag_text())

    def handle_startendtag(self, tag, attrs):
        if not self.depth and dict(attrs).get("lang") not in {"en", "tr"} - {self.language}:
            self.parts.append(self.get_starttag_text())

    def handle_endtag(self, tag):
        if self.depth:
            self.depth -= 1
        else:
            self.parts.append(f"</{tag}>")

    def handle_data(self, data):
        if not self.depth:
            self.parts.append(data)

    def handle_entityref(self, name):
        self.handle_data(f"&{name};")

    def handle_charref(self, name):
        self.handle_data(f"&#{name};")


def section_html(source, name, language, prefix):
    marker = re.search(r'<section\b[^>]*\bid="v-' + name + r'"[^>]*><div class="wrap">', source)
    if marker is None:
        raise ValueError(f"Missing source section: {name}")
    section = source[marker.end():source.index("</div></section>", marker.end())]
    section, heading_count = re.subn(r"<h2>.*?</h2>", "", section, count=1, flags=re.S)
    if heading_count != 1:
        raise ValueError(f"Missing heading in source section: {name}")
    section = re.sub(r'\bhref="#', f'href="{prefix}#', section)
    section = re.sub(r"<(/?)h([34])\b", lambda match: f"<{match[1]}h{int(match[2]) - 1}", section)
    localized = LocalizedContent(language)
    localized.feed(section)
    localized.close()
    if localized.depth:
        raise ValueError(f"Unclosed localised element in {name}")
    lines = "".join(localized.parts).strip().splitlines()
    return "\n".join(line.rstrip() for line in lines)


def navigation(name, language, prefix):
    menu_links = []
    for key, english, turkish in NAV_ITEMS:
        label = english if language == "en" else turkish
        path = PAGES[key][language][0] if key in PAGES else f"#{key}"
        active = ' aria-current="page"' if key == name else ""
        menu_links.append(f'    <a href="{prefix}{path}"{active}>{label}</a>')

    language_links = []
    for code, label in (("en", "English"), ("tr", "Türkçe")):
        path = PAGES[name][code][0]
        active = ' aria-current="page"' if code == language else ""
        language_links.append(f'    <a href="{prefix}{path}" hreflang="{code}"{active} aria-label="{label}">{code.upper()}</a>')

    nav_label, switch_label, menu_label = ("Main", "Language", "Menu") if language == "en" else ("Ana menü", "Dil seçimi", "Menü")
    return f"""<nav class="nav" aria-label="{nav_label}"><div class="wrap in">
  <a class="me" href="{prefix}#home">Dr. Yasemin Büyükçolak</a>
  <div class="links" id="links">
{chr(10).join(menu_links)}
  </div>
  <div class="lang section-language" role="group" aria-label="{switch_label}">
{chr(10).join(language_links)}
  </div>
  <button type="button" id="mb" aria-label="{menu_label}" aria-controls="links" aria-expanded="false"><i></i><i></i><i></i></button>
</div></nav>"""


def render(source, name, language, styles):
    path, heading, description = PAGES[name][language]
    prefix = "../" * path.count("/")
    canonical = SITE + path
    title = escape(f"{heading} | {NAME}", quote=True)
    description = escape(description, quote=True)
    alternates = "\n".join(
        f'<link rel="alternate" hreflang="{code}" href="{SITE + page[0]}">'
        for code, page in PAGES[name].items()
    )
    subject = "Graph theory and combinatorics" if language == "en" else "Çizge kuramı ve kombinatorik"

    return f"""<!DOCTYPE html>
<!-- Generated by scripts/generate-section-pages.py from index.html. -->
<html lang="{language}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="author" content="Yasemin Büyükçolak">
<meta name="theme-color" content="#2a1228">
<link rel="canonical" href="{canonical}">
{alternates}
<link rel="alternate" hreflang="x-default" href="{SITE + PAGES[name]["en"][0]}">
<link rel="icon" type="image/svg+xml" href="{prefix}favicon.svg">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Yasemin Büyükçolak">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600&amp;family=Instrument+Serif:ital@0;1&amp;display=swap" rel="stylesheet">
<script>document.documentElement.classList.add('js');</script>
<style>
{styles}
{PAGE_CSS.strip()}
</style>
</head>
<body>
{navigation(name, language, prefix)}
<main>
<header class="section-heading"><div class="wrap"><h1>{heading}</h1></div></header>
<div class="wrap section-entry">
{section_html(source, name, language, prefix)}
</div>
</main>
<footer><div class="wrap"><span>© Yasemin Büyükçolak</span><span>{subject}</span></div></footer>
<script>
{PAGE_JS.strip()}
</script>
</body>
</html>
"""


def main():
    source = (ROOT / "index.html").read_text(encoding="utf-8")
    styles = re.findall(r"<style>(.*?)</style>", source, flags=re.S)
    common = [next(style for style in styles if token in style).strip() for token in (":root{color-scheme", ".nav{--nav-height")]
    for name, languages in PAGES.items():
        token = ".chips{" if name == "research" else ".filters{display:flex"
        section_style = next(style for style in styles if token in style).strip()
        section_style = section_style.replace(".theme h4", ".theme h3")
        stylesheet = "\n".join([*common, section_style])
        for language, (path, _, _) in languages.items():
            target = ROOT / path / "index.html"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(render(source, name, language, stylesheet), encoding="utf-8")


if __name__ == "__main__":
    main()
