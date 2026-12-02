#!/usr/bin/env python3
"""Build the GitHub Pages research index from README.md."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from html import escape, unescape
from pathlib import Path
import re
from shutil import copy2
from string import Template

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\[((?:\\.|[^\\\]])+)\]\((https?://(?:[^()\s]+|\([^()\s]*\))+)\)")
MARKDOWN_ESCAPE = re.compile(r"\\([\\\[\]|`*_~])")


@dataclass(frozen=True)
class Resource:
    date: str
    category: str
    title: str
    paper: str
    institute: str
    authors: str
    publication: str
    links: list[tuple[str, str]]


def plain_text(markdown: str) -> str:
    return unescape(MARKDOWN_ESCAPE.sub(r"\1", markdown)).strip()


def section(readme: str, heading: str) -> str:
    match = re.search(r"^##\s+[^\n]*" + re.escape(heading) + r"[^\n]*\n(.*?)(?=^##\s|\Z)", readme, re.M | re.S)
    if match is None:
        raise ValueError(f"Missing README section for {heading}.")
    return match[1]


def read_resources(readme: str, heading: str, category: str) -> list[Resource]:
    resources = []
    for line in section(readme, heading).splitlines():
        if not line.startswith("|"):
            continue
        cells = re.split(r"(?<!\\)\|", line.strip().removeprefix("|").removesuffix("|"))
        cells = [cell.strip() for cell in cells]
        if cells[0] == "Date" or re.fullmatch(r":?-+:?", cells[0]):
            continue
        if len(cells) != 5 or not re.fullmatch(r"\d{4}/(?:0[1-9]|1[0-2])", cells[0]):
            raise ValueError(f"Invalid {category} row in README: {line}")
        date, institute, paper_cell, publication, links = cells
        paper = LINK.search(paper_cell)
        if paper is None:
            raise ValueError(f"Missing paper link for {date} {category}: {paper_cell}")
        authors = paper_cell.partition("<br>Authors:")[2].strip()
        resources.append(
            Resource(
                date=date,
                category=category,
                title=plain_text(paper[1]),
                paper=unescape(paper[2]),
                institute=plain_text(institute),
                authors=plain_text(authors),
                publication=plain_text(publication),
                links=[(plain_text(label), unescape(url)) for label, url in LINK.findall(links)],
            )
        )
    if not resources:
        raise ValueError(f"No {category} rows found in README.")
    return resources


def link(label: str, url: str, class_name: str) -> str:
    return f'<a class="{escape(class_name)}" href="{escape(url)}">{escape(label)}</a>'


def render_resource(resource: Resource) -> str:
    institution_or_authors = resource.institute if resource.institute != "-" else resource.authors
    authorship = f'<span>{escape(institution_or_authors)}</span>' if institution_or_authors else ""
    links = "".join(link(label, url, "resource-link") for label, url in resource.links)
    if links:
        links = f'<div class="resource-links">{links}</div>'
    category = "Dataset" if resource.category == "datasets" else "Method"
    return f"""<li class="resource-card" data-category="{resource.category}" data-year="{resource.date[:4]}">
  <div class="resource-date"><time datetime="{resource.date.replace('/', '-')}">{resource.date}</time>
    <span class="resource-type">{category}</span></div>
  <div class="resource-body">
    <h3>{link(resource.title, resource.paper, "resource-title")}</h3>
    <div class="resource-meta"><span>{escape(resource.publication)}</span>{authorship}</div>
  </div>
  {links}
</li>"""


def render_challenges(readme: str) -> list[str]:
    cards = []
    for line in section(readme, "Challenges").splitlines():
        match = re.match(r"- \*\*(.+?)\*\* (.+)", line)
        if match is None:
            continue
        title, body = match.groups()
        first_link = LINK.search(body)
        summary = body[:first_link.start()].strip() if first_link else body.strip()
        lead = summary.removeprefix("covers ")
        description = lead[:1].upper() + lead[1:]
        links = "".join(link(label, url, "resource-link") for label, url in LINK.findall(body))
        cards.append(f"""<article class="challenge-card">
  <h3>{escape(title)}</h3><p>{escape(description)}</p>
  <div class="resource-links">{links}</div>
</article>""")
    if not cards:
        raise ValueError("No challenge entries found in README.")
    return cards


def citation_fields(readme: str) -> dict[str, str]:
    match = re.search(r"^```bibtex\s*\n(.+?)^```", readme, re.M | re.S)
    if match is None:
        raise ValueError("Missing survey BibTeX in README.")
    bibtex = match[1].strip()
    fields = dict(re.findall(r"^\s*(\w+)\s*=\s*\{(.*)\},?\s*$", bibtex, re.M))
    authors = []
    for author in fields["author"].split(" and "):
        family, separator, given = author.partition(", ")
        authors.append(f"{given} {family}" if separator else family)
    date = f'{fields["journal"]}, {fields["volume"]}({fields["number"]}), {fields["pages"].replace("--", "–")} ({fields["year"]})'
    publisher = next(url for label, url in LINK.findall(readme) if label == "Publisher PDF")
    return {
        "survey_title": escape(fields["title"]),
        "survey_authors": escape(", ".join(authors)),
        "survey_reference": escape(date),
        "survey_url": escape(fields["url"]),
        "survey_pdf": escape(unescape(publisher)),
        "bibtex": escape(bibtex),
    }


def render_correction(readme: str) -> str:
    match = re.search(r"The correct MA-52 sample count is \*\*([0-9,]+)\*\*\.", readme)
    if match is None:
        return ""
    url = next(url for label, url in LINK.findall(readme) if label == "official MA-52 dataset")
    return (
        '<p class="survey-correction"><strong>Table 1 correction</strong> '
        f'MA-52 contains {escape(match[1])} samples. {link("Official MA-52 dataset", url, "text-link")}</p>'
    )


def build_site(output: Path) -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    datasets = read_resources(readme, "Datasets constructed for MGR", "datasets")
    methods = read_resources(readme, "Methods", "methods")
    resources = sorted(datasets + methods, key=lambda resource: resource.date, reverse=True)
    challenges = render_challenges(readme)
    years = sorted({resource.date[:4] for resource in resources}, reverse=True)
    fields = {
        **citation_fields(readme),
        "dataset_count": str(len(datasets)),
        "method_count": str(len(methods)),
        "challenge_count": str(len(challenges)),
        "resource_count": str(len(resources)),
        "survey_correction": render_correction(readme),
        "year_options": "\n".join(f'<option value="{year}">{year}</option>' for year in years),
        "resource_cards": "\n".join(render_resource(resource) for resource in resources),
        "challenge_cards": "\n".join(challenges),
    }
    template = Template((ROOT / "site" / "index.html").read_text(encoding="utf-8"))
    assets = output / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    for name in ("styles.css", "index.js"):
        copy2(ROOT / "site" / name, assets / name)
    for name in ("comparison.png", "MGs_trend.png"):
        copy2(ROOT / "image" / name, assets / name)
    (output / "index.html").write_text(template.substitute(fields), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", nargs="?", type=Path, default=ROOT / "_site")
    build_site(parser.parse_args().output)
