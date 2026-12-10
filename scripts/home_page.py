"""Render each home page with its original animated header and contact and teaching views."""

from html import escape
import json
from posixpath import relpath
import re


HOME_CSS = """
.section-language a{display:grid;place-items:center;min-width:42px;min-height:36px;font:600 13px Figtree,sans-serif;text-decoration:none;color:#cdb5c0}
.section-language a[aria-current=page]{background:var(--cream);color:var(--plum)}
.section-language a:focus-visible{outline-offset:-3px}
main>.view{scroll-margin-top:70px}
@media(max-width:1100px){
  html:not(.js) .nav{position:static}
  html:not(.js) #mb{display:none}
  html:not(.js) .links{display:flex;max-height:none}
  .section-language a{min-width:44px;min-height:44px}
}
"""

HOME_JS = """
const $ = id => document.getElementById(id);
const hero = $('hero');
const homeLinks = [...document.querySelectorAll('.nav [data-tab]')];
const languageLinks = [...document.querySelectorAll('.section-language a')].map(link => [link, link.getAttribute('href')]);
const homeViews = [...document.querySelectorAll('main > .view')];

function showHomeView() {
  const hash = location.hash.slice(1);
  const isProject = hash.startsWith('project-');
  const isPost = hash.startsWith('blog-');
  const legacyPath = legacyPaths[isProject ? 'projects' : isPost ? 'blog' : hash];
  if (typeof legacyPath === 'string') {
    const destination = new URL(legacyPath, location.href);
    destination.search = location.search;
    if (isProject) destination.hash = hash;
    if (isPost) destination.hash = 'post-' + hash.slice(5);
    location.replace(destination);
    return;
  }
  if (hash === 'home') history.replaceState(history.state, '', location.pathname + location.search);

  const tab = hash === 'teaching' || hash === 'contact' ? hash : 'home';
  homeViews.forEach(view => view.classList.toggle('on', view.id === tab));
  homeLinks.forEach(link => {
    if (link.dataset.tab === tab) link.setAttribute('aria-current', 'page');
    else link.removeAttribute('aria-current');
  });
  for (const [link, path] of languageLinks) link.href = path + (tab === 'home' ? '' : '#' + tab);
  hero.classList.toggle('small', tab !== 'home');
  window.scrollTo(0, 0);
}

showHomeView();
window.addEventListener('hashchange', showHomeView);
"""


def home_head(source, language, paths):
    head = source.split("<head>", 1)[1].split("<style>", 1)[0].strip()
    base = re.search(r'<link rel="canonical" href="([^"]+)">', head)[1]
    canonical = base + paths["home"][language]
    alternate_links = "\n".join(
        f'<link rel="alternate" hreflang="{code}" href="{escape(base + path, quote=True)}">'
        for code, path in {**paths["home"], "x-default": paths["home"]["en"]}.items()
    )
    head = head.replace(f'<link rel="canonical" href="{base}">',
                        f'<link rel="canonical" href="{canonical}">\n{alternate_links}')
    head = head.replace(f'<meta property="og:url" content="{base}">',
                        f'<meta property="og:url" content="{canonical}">')
    if language == "tr":
        description = "Dr. Yasemin Büyükçolak, çizge kuramı ve kombinatorik çalışan matematikçi. Araştırmaları, yayınları, projeleri, dersleri ve özgeçmişi."
        head = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]+',
                      lambda match: match[1] + escape(description, quote=True), head)
        head = head.replace("Dr. Yasemin Büyükçolak · Researcher (PhD), Graph Theory",
                            "Dr. Yasemin Büyükçolak · Araştırmacı, Çizge Kuramı")
        head = head.replace('"jobTitle":"Researcher (PhD)"', '"jobTitle":"Araştırmacı"')
        head = head.replace("https://www.gtu.edu.tr/en/personel/573/14219019/display.aspx",
                            "https://www.gtu.edu.tr/personel/573/14219019/display.aspx")
    return head


def home_section(source, name):
    section = re.search(rf'^<section [^>]*\bid="v-{name}"[^>]*>.*?^</div></section>', source, re.S | re.M)[0]
    return section.replace(f'id="v-{name}"', f'id="{name}"', 1)


def render_home(source, language, *, paths, localize, navigation, page_js):
    directory = paths["home"][language]
    prefix = "../" * directory.count("/")
    redirects = {
        key: relpath(versions[language], directory or ".") + "/"
        for key, versions in paths.items() if key != "home"
    }

    source_styles = re.findall(r"<style>(.*?)</style>", source, re.S)
    styles = "\n".join(next(style for style in source_styles if token in style).strip() for token in (
        ":root{color-scheme", ".nav{--nav-height", ".hero{position", ".homeintro>", ".courses{", ".mail{",
    ))
    open_style = "\n".join(re.findall(r"^\.open[^\n]+", source, re.M))
    hero = re.search(r'<header class="hero" id="hero">.*?</header>', source, re.S)[0]
    sections = "\n".join(home_section(source, name) for name in ("home", "teaching", "contact"))
    footer = re.search(r"<footer>.*?</footer>", source, re.S)[0]
    copy_email = source.split("/* copy e-mail */", 1)[1].split("/* living graph */", 1)[0].strip()
    animation = source.split("/* living graph */", 1)[1].split("</script>", 1)[0].rsplit("\n}", 1)[0].strip()
    animation = animation.replace("show();size();", "size();")

    return f"""<!DOCTYPE html>
<!-- Generated by scripts/generate-section-pages.py from scripts/site-template.html.in. -->
<html lang="{language}" data-lang="{language}">
<head>
{localize(home_head(source, language, paths), language, "home")}
<script>document.documentElement.classList.add('js');</script>
<style>
{styles}
{open_style}
{HOME_CSS.strip()}
</style>
</head>
<body>
{navigation("home", language, prefix)}
{localize(hero, language, "home")}
<main>
{localize(sections, language, "home")}
</main>
{localize(footer, language, "home")}
<script>
{page_js.strip()}
const legacyPaths = {json.dumps(redirects)};
{HOME_JS.strip()}
$('yr').textContent = new Date().getFullYear();
{copy_email}
{animation}
</script>
</body>
</html>
"""
