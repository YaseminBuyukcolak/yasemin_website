"""Build CV lists from the site's bilingual publication, project and course sections."""

import re


def extract(pattern, text, description):
    match = re.search(pattern, text, flags=re.S)
    if not match:
        raise ValueError(f"Missing {description} in the site template")
    return match.group(1)


def section(source, name):
    return extract(rf'<section\b[^>]*\bid="v-{name}"[^>]*>(.*?)</section>', source, name)


def publication_list(publications, kind):
    records = extract(
        rf'<div\b[^>]*\bdata-k="{kind}"[^>]*>\s*<h3>.*?</h3>\s*(<ol\b[^>]*>.*?</ol>)',
        publications,
        f"{kind} publication list",
    )
    # Keep the funding acknowledgement but remove its project link from the CV.
    return re.sub(
        r'(<span class="funding">(?:[^<]|<span\b[^>]*>[^<]*</span>)*?)<a\b[^>]*>(.*?)</a>',
        r"\1\2",
        records,
        flags=re.S,
    )


def project_entries(projects):
    cards = re.split(r'<div class="card(?: [^"]+)?" id="(project-[\w-]+)">', projects)
    entries = []
    for project_id, card in zip(cards[1::2], cards[2::2]):
        if project_id == "project-114E731":
            continue

        metadata = extract(r'<div class="k">(.*?)</div>', card, f"{project_id} funding and dates")
        funding = extract(r"<b>(.*?)</b>", metadata, f"{project_id} funding")
        funding = re.sub(r"<[^>]+>", "", funding)
        year = extract(r"<span>(.*?)</span>", metadata, f"{project_id} dates")
        title = extract(r"<h4>(.*?)</h4>", card, f"{project_id} title")
        role = extract(r"<p>(.*?)</p>", card, f"{project_id} role")
        entries.append(
            f'<li><span class="y">{year}</span><div>'
            f'<b><a href="#{project_id}">{title}</a></b>'
            f'<span class="v">{funding}</span><span class="v">{role}</span>'
            '</div></li>'
        )
    return "\n".join(entries)


def fill_placeholder(cv_html, element_id, records):
    pattern = rf'(<(?P<tag>\w+)\b[^>]*\bid="{element_id}"[^>]*>)\s*(</(?P=tag)>)'
    filled, count = re.subn(pattern, lambda match: f"{match[1]}\n{records}\n{match[3]}", cv_html)
    if count != 1:
        raise ValueError(f"Expected one empty {element_id} element in the CV template")
    return filled


def populate_cv(source: str, cv_html: str) -> str:
    publications = section(source, "publications")
    courses = re.findall(r"<summary>\s*<b>(.*?)</b>", section(source, "teaching"), flags=re.S)
    lists = {
        "cv-courses": "\n".join(f"<li>{course}</li>" for course in courses),
        "cv-projects": project_entries(section(source, "projects")),
        "cv-publications": publication_list(publications, "art"),
        "cv-talks": publication_list(publications, "talk"),
    }
    for element_id, records in lists.items():
        cv_html = fill_placeholder(cv_html, element_id, records)
    return cv_html
