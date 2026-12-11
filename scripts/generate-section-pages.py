"""Build the English and Turkish site from the shared HTML source."""

from datetime import date
from html import escape, unescape
from html.parser import HTMLParser
from pathlib import Path
import json
import re
import sys
from urllib.parse import urlsplit

sys.dont_write_bytecode = True
from blog_posts import ARTICLES


ROOT = Path(__file__).resolve().parent.parent
SITE = "https://yaseminbuyukcolak.com/"
NAME = "Dr. Yasemin Büyükçolak"
VOID = frozenset("area base br col embed hr img input link meta param source track wbr".split())
URL_ATTRIBUTE = re.compile(r'''(?<![\w:-])(href|src)=(['"])(.*?)\2''')
TURKISH_LINK = re.compile(r'''\s+data-tr-href=(['"])(.*?)\1''')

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
    "projects": {
        "en": (
            "projects/",
            "Research Projects",
            "Current and past research projects by Dr. Yasemin Büyükçolak, including TÜBİTAK-funded work in structural and algorithmic graph theory.",
        ),
        "tr": (
            "tr/projeler/",
            "Araştırma Projeleri",
            "Dr. Yasemin Büyükçolak’ın çizge kuramı alanındaki TÜBİTAK destekli güncel ve tamamlanan araştırma projeleri.",
        ),
    },
    "blog": {
        "en": (
            "blog/",
            "Blog",
            "Graph theory research notes by Dr. Yasemin Büyükçolak on matchings, properly colored Hamiltonian paths, vertex–edge domination, and conflict-free coloring.",
        ),
        "tr": (
            "tr/blog/",
            "Blog",
            "Dr. Yasemin Büyükçolak’ın eşlemeler, düzgün renklendirilmiş Hamilton yolları, köşe–kenar baskınlığı ve çatışmasız renklendirme üzerine blog yazıları.",
        ),
    },
    "cv": {
        "en": (
            "cv/",
            "Curriculum Vitae",
            "Curriculum vitae of Dr. Yasemin Büyükçolak, mathematician at Gebze Technical University, with publications, projects and downloadable PDFs in English and Turkish.",
        ),
        "tr": (
            "tr/ozgecmis/",
            "Özgeçmiş",
            "Gebze Teknik Üniversitesi Matematik Bölümünden Dr. Yasemin Büyükçolak’ın özgeçmişi, yayınları, projeleri ve indirilebilir Türkçe ve İngilizce CV dosyaları.",
        ),
    },
}
POST_PAGES = {
    key: {"en": post.en[:3], "tr": post.tr[:3]}
    for key, post in ARTICLES.items()
}
ALL_PAGES = PAGES | POST_PAGES
SECTION_PATHS = {
    "home": {"en": "", "tr": "tr/"},
    **{name: {language: page[0] for language, page in pages.items()} for name, pages in PAGES.items()},
}
PATHS = SECTION_PATHS | {
    key: {language: page[0] for language, page in pages.items()}
    for key, pages in POST_PAGES.items()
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
.section-entry :where(h2){font-size:clamp(26px,3vw,34px);margin:28px 0 10px}
.section-entry :where(h2:first-child){margin-top:0}
.section-entry a{overflow-wrap:anywhere}
.post[id]{scroll-margin-top:70px}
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
@media print{main:has(#v-cv.on)>.section-heading{display:none}}
"""

BLOG_CSS = """
.blog-intro,.blog-card,.blog-article{max-width:48rem}
.blog-intro{font-size:19px;margin:0 0 22px}
.blog-card{border-top:1px solid var(--rule);padding:22px 0;scroll-margin-top:75px}
.blog-card:last-child{border-bottom:1px solid var(--rule)}
.blog-card h2{margin:5px 0 7px;line-height:1.1}
.blog-card h2 a{color:var(--ink);text-decoration-color:var(--rule)}
.blog-card h2 a:hover{text-decoration-color:var(--acc);color:var(--acc)}
.blog-card p,.blog-byline{margin:0;color:var(--soft)}
.blog-card .blog-period,.blog-article .blog-period{color:var(--acc);font-weight:600;font-size:15px}
.article-heading h1{font-size:clamp(38px,5.6vw,74px);line-height:1.03;max-width:940px;overflow-wrap:anywhere}
.blog-article h2{margin-top:30px}
.blog-article ul{padding-inline-start:24px}
.blog-article li+li{margin-top:12px}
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
"""

PUBLICATIONS_JS = """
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


def root_prefix(page, language):
    return "../" * PATHS[page][language].count("/")


def page_href(target, language, prefix, fragment=""):
    return (prefix + PATHS[target][language] or "./") + fragment


def local_url(value, page, language):
    prefix = root_prefix(page, language)
    url = urlsplit(value)
    if url.scheme or url.netloc:
        return value

    if value.startswith("#"):
        fragment = url.fragment
        if fragment in PATHS:
            return page_href(fragment, language, prefix)
        if fragment in {"teaching", "contact"}:
            return value if page == "home" else page_href("home", language, prefix, value)
        if fragment.startswith("project-"):
            return value if page == "projects" else page_href("projects", language, prefix, value)
        if fragment.startswith(("blog-", "post-")):
            post = "#post-" + fragment.split("-", 1)[1]
            return post if page == "blog" else page_href("blog", language, prefix, post)
        return value

    for name, paths in PATHS.items():
        if url.path in paths.values():
            suffix = ("?" + url.query if url.query else "") + ("#" + url.fragment if url.fragment else "")
            return page_href(name, language, prefix, suffix)
    return prefix + value


class LocalizedContent(HTMLParser):
    """Remove other-language elements while retaining original HTML and SVG."""

    def __init__(self, language, page):
        super().__init__(convert_charrefs=False)
        self.language = language
        self.page = page
        self.parts = []
        self.depth = 0

    def tag_html(self, attrs):
        turkish_url = dict(attrs).get("data-tr-href") if self.language == "tr" else None

        def rewrite(match):
            attribute, quote, original = match.groups()
            link = unescape(original)
            if attribute == "href" and turkish_url is not None:
                link = turkish_url
            localized = local_url(link, self.page, self.language)
            if localized == unescape(original):
                return match[0]
            return f"{attribute}={quote}{escape(localized, quote=True)}{quote}"

        return URL_ATTRIBUTE.sub(rewrite, TURKISH_LINK.sub("", self.get_starttag_text()))

    def handle_starttag(self, tag, attrs):
        lang = dict(attrs).get("lang")
        if self.depth or lang in {"en", "tr"} - {self.language}:
            if tag not in VOID:
                self.depth += 1
            return
        self.parts.append(self.tag_html(attrs))

    def handle_startendtag(self, tag, attrs):
        if not self.depth and dict(attrs).get("lang") not in {"en", "tr"} - {self.language}:
            self.parts.append(self.tag_html(attrs))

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

    def handle_comment(self, data):
        self.handle_data(f"<!--{data}-->")


def localize(markup, language, page):
    localized = LocalizedContent(language, page)
    localized.feed(markup)
    localized.close()
    if localized.depth:
        raise ValueError(f"Unclosed localised element in {page}")
    lines = "".join(localized.parts).strip().splitlines()
    return "\n".join(line.rstrip() for line in lines)


def section_html(source, name, language):
    marker = re.search(r'<section\b[^>]*\bid="v-' + name + r'"[^>]*><div class="wrap">', source)
    if marker is None:
        raise ValueError(f"Missing source section: {name}")
    section = source[marker.end():source.index("\n</div></section>", marker.end())]
    if name == "cv":
        from cv_content import populate_cv

        section = populate_cv(source, section)
    section, heading_count = re.subn(r"<h2>.*?</h2>", "", section, count=1, flags=re.S)
    if heading_count != 1:
        raise ValueError(f"Missing heading in source section: {name}")
    section = re.sub(r"<(/?)h([34])\b", lambda match: f"<{match[1]}h{int(match[2]) - 1}", section)
    return localize(section, language, name)


def blog_index(language):
    intro = {
        "en": "From the matching questions I studied during my PhD to my current projects, here’s what we asked, what we found, and where to read the papers.",
        "tr": "Doktorada çalıştığım eşleme sorularından güncel projelerime uzanan araştırma notları. Neye baktığımızı, neler bulduğumuzu ve makaleleri nerede okuyabileceğinizi burada anlatıyorum.",
    }[language]
    cards = [f'<p class="blog-intro">{escape(intro)}</p>']
    for key, post in reversed(ARTICLES.items()):
        copy = getattr(post, language)
        href = page_href(key, language, root_prefix("blog", language))
        cards.append(f"""<article class="blog-card" id="{key}">
  <p class="blog-period">{escape(copy.period)}</p>
  <h2><a href="{href}">{escape(copy.title)}</a></h2>
  <p>{escape(copy.summary)}</p>
</article>""")
    return "\n".join(cards)


def blog_article(name, language, post):
    copy = getattr(post, language)
    back_label = "All blog posts" if language == "en" else "Tüm blog yazıları"
    months = (
        "January February March April May June July August September October November December"
        if language == "en" else "Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık"
    ).split()

    day = date.fromisoformat(post.published)
    date_label = f"{day.day} {months[day.month - 1]} {day.year}"
    return localize(f"""<article class="blog-article">
  <p><a href="#blog">{back_label}</a></p>
  <p class="blog-period">{escape(copy.period)}</p>
  <p class="blog-byline">Yasemin Büyükçolak · <time datetime="{post.published}">{date_label}</time></p>
  {copy.body.strip()}
</article>""", language, name)


def navigation(name, language, prefix):
    menu_links = []
    for key, english, turkish in NAV_ITEMS:
        label = english if language == "en" else turkish
        if key in PATHS:
            href = page_href(key, language, prefix)
        else:
            href = local_url(f"#{key}", name, language)
        active = ' aria-current="page"' if key == name else ""
        menu_links.append(f'    <a href="{href}" data-tab="{key}"{active}>{label}</a>')

    language_links = []
    names = ("English", "Turkish") if language == "en" else ("İngilizce", "Türkçe")
    for code, label in zip(("en", "tr"), names):
        href = page_href(name, code, prefix)
        active = ' aria-current="page"' if code == language else ""
        language_links.append(f'    <a href="{href}" hreflang="{code}"{active} aria-label="{label}">{code.upper()}</a>')

    nav_label, switch_label, menu_label = ("Main", "Language", "Menu") if language == "en" else ("Ana menü", "Dil seçimi", "Menü")
    return f"""<nav class="nav" aria-label="{nav_label}"><div class="wrap in">
  <a class="me" href="{page_href('home', language, prefix)}">Dr. Yasemin Büyükçolak</a>
  <div class="links" id="links">
{chr(10).join(menu_links)}
  </div>
  <div class="lang section-language" role="group" aria-label="{switch_label}">
{chr(10).join(language_links)}
  </div>
  <button type="button" id="mb" aria-label="{menu_label}" aria-controls="links" aria-expanded="false"><i></i><i></i><i></i></button>
</div></nav>"""


def page_script(name, source):
    scripts = [PAGE_JS.strip()]
    if name == "publications":
        scripts.append(PUBLICATIONS_JS.strip())
    if name == "projects":
        countdown = source.split("/* Move the scheduled project at midnight in Türkiye. */", 1)[1].split("/* copy e-mail */", 1)[0].strip()
        countdown = countdown.replace(
            "$('upcoming-projects').hidden=true;",
            "$('upcoming-projects').hidden=true;\n  if(location.hash==='#'+scheduledProject.id)scheduledProject.scrollIntoView();",
        )
        scripts.append("const $ = id => document.getElementById(id);\n" + countdown)
    return "\n\n".join(scripts)


def render(source, name, language, styles):
    path, heading, description = ALL_PAGES[name][language]
    prefix = root_prefix(name, language)
    canonical = SITE + path
    title = escape(f"{heading} | {NAME}", quote=True)
    description = escape(description, quote=True)
    alternates = "\n".join(
        f'<link rel="alternate" hreflang="{code}" href="{SITE + page[0]}">'
        for code, page in ALL_PAGES[name].items()
    )
    subject = "Graph theory and combinatorics" if language == "en" else "Çizge kuramı ve kombinatorik"
    post = ARTICLES.get(name)
    markup = ""
    if post:
        data = {
            "@context": "https://schema.org",
            "@type": "BlogPosting",
            "headline": heading,
            "description": ALL_PAGES[name][language][2],
            "mainEntityOfPage": canonical,
            "inLanguage": language,
            "author": {"@type": "Person", "name": "Yasemin Büyükçolak", "url": SITE + PATHS["home"][language]},
            "datePublished": post.published,
        }
        markup = '\n<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("<", "\\u003c") + "</script>"
        content = blog_article(name, language, post)
    elif name == "blog":
        content = blog_index(language)
    else:
        content = section_html(source, name, language)
    page_type = "article" if post else "website"
    heading_class = "section-heading article-heading" if post else "section-heading"

    return f"""<!DOCTYPE html>
<!-- Generated by scripts/generate-section-pages.py from scripts/site-template.html.in. -->
<html lang="{language}" data-lang="{language}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="author" content="Yasemin Büyükçolak">
<meta name="theme-color" content="#2a1228">
<link rel="canonical" href="{canonical}">
{alternates}
<link rel="alternate" hreflang="x-default" href="{SITE + ALL_PAGES[name]["en"][0]}">
<link rel="icon" type="image/svg+xml" href="{prefix}favicon.svg">
<meta property="og:type" content="{page_type}">
<meta property="og:site_name" content="Yasemin Büyükçolak">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical}">{markup}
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
<header class="{heading_class}"><div class="wrap"><h1>{escape(heading)}</h1></div></header>
<section class="section-entry on" id="v-{name}"><div class="wrap">
{content}
</div></section>
</main>
<footer><div class="wrap"><span>© Yasemin Büyükçolak</span><span>{subject}</span></div></footer>
<script>
{page_script(name, source)}
</script>
</body>
</html>
"""


def write_page(path, content):
    target = ROOT / path / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def build_sections(source):
    styles = re.findall(r"<style>(.*?)</style>", source, flags=re.S)
    find_style = lambda token: next(style for style in styles if token in style).strip()
    common = [find_style(token) for token in (":root{color-scheme", ".nav{--nav-height")]
    publication_css = find_style(".filters{display:flex")
    sections = {
        "research": [find_style(".chips{").replace(".theme h4", ".theme h3")],
        "publications": [publication_css],
        "projects": [find_style(".pj{display:grid").replace(" h4", " h3")],
        "blog": [BLOG_CSS.strip()],
        "cv": [publication_css, find_style(".cv-header{display:flex").replace("#v-cv h3", "#v-cv h2").replace(".cv-part h3", ".cv-part h2")],
    }
    for name, languages in ALL_PAGES.items():
        stylesheet = "\n".join([*common, *sections["blog" if name in ARTICLES else name]])
        for language, (path, _, _) in languages.items():
            write_page(path, render(source, name, language, stylesheet))


def main():
    from home_page import render_home

    source = (ROOT / "scripts" / "site-template.html.in").read_text(encoding="utf-8")
    build_sections(source)
    for language, path in PATHS["home"].items():
        write_page(path, render_home(source, language, paths=SECTION_PATHS, localize=localize, navigation=navigation, page_js=PAGE_JS))


if __name__ == "__main__":
    main()
