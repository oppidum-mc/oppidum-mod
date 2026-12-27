"""MkDocs hooks for the wiki website.

- Each page's title is the `name` of its data block, shown with the page's icon, and its `summary` is shown under it.
- wiki/README.md, the page format, becomes the page "Page format".
- The menu has one tab per page type; Buildings and Jobs fold their pages by category, and each tab opens on a
  generated landing page that lists its pages by category.
- The home page shows the Discord button (extra.discord in mkdocs.yml) with the server's member count, and lists
  every page, grouped by type, from their data blocks.
- A link to a page that does not exist yet leads to a generated "Coming soon" page instead of an error.
- site/style.css is added to the site.
- The pages of site/legal/ (the Discord bot's terms and privacy policy) are added under legal/. They are not wiki
  pages: they stay out of the menu and of wiki-index.json, and the footer links to them
  (site/overrides/partials/copyright.html).
- The Items page (every item, its recipes, who makes it) is made from site/items/, whose data comes from
  tools/items_page.py. It is not a wiki page: it stays out of wiki-index.json.
- wiki-index.json lists every page with its data and the Markdown of its sections, links made absolute, for programs
  such as the Discord bot. The build fails if two pages
  share an id, a name or an alias, since a search could not tell them apart.
"""

import json
import posixpath
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

import yaml
from mkdocs.exceptions import PluginError
from mkdocs.structure.files import File
from PIL import Image

SITE = Path(__file__).resolve().parent
SECTIONS = [("building", "Buildings", "buildings"), ("job", "Jobs", "jobs"), ("guide", "Guides", "guides")]
# Order of the categories (the `category` of each page's data block) in the menu and on the landing pages.
CATEGORIES = ["Building", "Agriculture", "Industry", "Military", "Miscellaneous"]
# A category's name in the menu and on the landing pages, where it differs: "Buildings > Building" would read oddly.
CATEGORY_LABELS = {"Building": "Village"}
ITEMS = ["items.json", "icons.webp", "items.js", "items.css"]
INDEX = "wiki-index.json"
INDEX_VERSION = 1
LINK = re.compile(r"\[([^\]]+)\]\(([^)#\s]+\.md)(?:#[^)]*)?\)")
# The target of a Markdown link or image, with its optional title: [text](target "title").
TARGET = re.compile(r"(\]\()([^)\s]+)((?:\s+\"[^\"]*\")?\))")
FENCE = re.compile(r"^\s*(```|~~~)")
# Data block fields copied to the index, per page type.
KEY_FIELDS = {"building": {"unlock": None, "max_level": None, "jobs": []}, "job": {"building": None}, "guide": {}}

# The building of each job that has no page yet, for its icon.
JOB_BUILDINGS = {"builder": "builders-hut", "courier": "couriers-relay", "miner": "mine", "copyist": "library",
                 "archer": "watchtower", "swordsman": "watchtower"}


def _members_badge(invite):
    """Address of a badge with the Discord server's member count, read by shields.io from the invite (no names)."""
    code = invite.rstrip("/").rsplit("/", 1)[-1]
    source = quote(f"https://discord.com/api/v10/invites/{code}?with_counts=true", safe="")
    return ("https://img.shields.io/badge/dynamic/json?label=members&query=%24.approximate_member_count"
            f"&color=e0b654&labelColor=14213d&logo=discord&logoColor=white&cacheSeconds=3600&url={source}")


def _front_matter(text):
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    return (yaml.safe_load(text[3:end]) or {}) if end > 0 else {}


def _icon(files, meta, uri):
    """Path in the site of the page's icon, or None: a building's block, or the block of a job's building."""
    folder = posixpath.dirname(uri)
    page = posixpath.splitext(posixpath.basename(uri))[0]
    building = {"buildings": page, "jobs": meta.get("building") or JOB_BUILDINGS.get(page)}.get(folder)
    path = f"assets/buildings/{building}.png"
    return path if building and files.get_file_from_path(path) else None


def _missing_pages(files):
    """Pages that links lead to but that do not exist: {path: link texts}."""
    missing = {}
    for file in files.documentation_pages():
        for text, target in LINK.findall(file.content_string):
            if "://" in target:
                continue
            path = posixpath.normpath(posixpath.join(posixpath.dirname(file.src_uri), target))
            if not files.get_file_from_path(path):
                missing.setdefault(path, set()).add(text)
    return missing


def on_files(files, config):
    discord = config["extra"]["discord"]
    readme = files.get_file_from_path("README.md")
    if readme is not None:
        files.remove(readme)
        files.append(File.generated(config, "page-format.md", content=readme.content_string))
    files.append(File.generated(config, "assets/style.css", content=(SITE / "style.css").read_text()))
    for page in sorted((SITE / "legal").glob("*.md")):
        files.append(File.generated(config, f"legal/{page.name}", content=page.read_text(encoding="utf-8")))

    real = {kind: [] for kind, _, _ in SECTIONS}
    index = []
    for file in files.documentation_pages():
        meta = _front_matter(file.content_string)
        if meta.get("type") in real:
            real[meta["type"]].append((meta.get("name", file.name), file.src_uri, meta))
            index.append((file, {**meta, "written": True}))

    soon = {kind: [] for kind, _, _ in SECTIONS}
    for path, texts in sorted(_missing_pages(files).items()):
        kind = next((kind for kind, _, folder in SECTIONS if path.startswith(folder + "/")), None)
        if kind is None:
            continue
        name = min(texts, key=len)  # "Courier" rather than "Couriers".
        name = name[0].upper() + name[1:]
        meta = {"type": kind, "name": name, "status": "coming-soon",
                "summary": "This page is not written yet."}
        content = (f"---\n{yaml.safe_dump(meta, sort_keys=False)}---\n\n"
                   "Its wiki page is not written yet.\n\n"
                   f"Questions about it? Ask on the [Discord server]({discord}).\n")
        generated = File.generated(config, path, content=content)
        files.append(generated)
        soon[kind].append((name, path, meta))
        index.append((generated, {**meta, "summary": None, "written": False}))

    lines = [
        "# Oppidum Wiki",
        "",
        "The documentation of **Oppidum**, a Minecraft mod (Fabric 1.21.1) where villages live on their own.",
        "",
        "The wiki is being written. News, questions and help are on the Discord server.",
        "",
        f"[Join our Discord]({discord}){{ .md-button .discord-button }} "
        f"[![Discord members]({_members_badge(discord)})]({discord}){{ .discord-badge }}",
        "",
        "Looking for a recipe? [Items](items.md) lists every item, and who makes it in the village.",
        "",
    ]
    for kind, title, _ in SECTIONS:
        if not real[kind]:
            continue
        lines += [f"## {title}", ""]
        for name, uri, meta in sorted(real[kind]):
            icon = _icon(files, meta, uri)
            image = f"![]({icon}){{ .list-icon }} " if icon else ""
            lines.append(f"- {image}[{name}]({uri}): {meta.get('summary', '')}")
        lines.append("")
    if any(soon.values()):
        lines += ["## Coming soon", ""]
        for kind, title, _ in SECTIONS:
            if soon[kind]:
                links = []
                for name, uri, meta in sorted(soon[kind]):
                    icon = _icon(files, meta, uri)
                    links.append((f"![]({icon}){{ .list-icon }} " if icon else "") + f"[{name}]({uri})")
                lines.append(f"- **{title}**: " + ", ".join(links))
        lines.append("")
    lines += ["## About this wiki", "", "- [Page format](page-format.md): how the pages are written.", ""]
    files.append(File.generated(config, "index.md", content="\n".join(lines)))

    # The menu shows the written pages only: one tab per type, and in Buildings and Jobs one folding group per
    # category. Each tab opens on a landing page that lists its pages with their icons.
    nav = [{"Home": ["index.md", {"Page format": "page-format.md"}]}]
    for kind, title, folder in SECTIONS:
        if not real[kind]:
            continue
        landing = f"{folder}/index.md"
        groups = _by_category(real[kind])
        files.append(File.generated(config, landing, content=_landing(files, title, groups, folder)))
        if len(groups) > 1:
            nav.append({title: [landing] + [{category: [uri for _, uri, _ in pages]} for category, pages in groups]})
        else:
            nav.append({title: [landing] + [uri for _, uri, _ in sorted(real[kind])]})
    files.append(File.generated(config, "items.md", content=(SITE / "items" / "page.md").read_text(encoding="utf-8")))
    for name in ITEMS:
        files.append(File.generated(config, f"assets/wiki-items/{name}", content=(SITE / "items" / name).read_bytes()))
    nav.append({"Items": "items.md"})
    config["nav"] = nav
    config["_wiki_icons"] = {}
    index = [_index_entry(config, files, file, meta) for file, meta in index]
    _check_unique(index)
    config["_wiki_index"] = index
    return files


def _by_category(pages):
    """The pages grouped by category, in the order of CATEGORIES, then any other category by name."""
    groups = {}
    for page in sorted(pages):
        groups.setdefault(page[2].get("category") or "Miscellaneous", []).append(page)
    order = {category: i for i, category in enumerate(CATEGORIES)}
    ordered = sorted(groups.items(), key=lambda group: (order.get(group[0], len(order)), group[0]))
    return [(CATEGORY_LABELS.get(category, category), pages) for category, pages in ordered]


def _landing(files, title, groups, folder):
    """The landing page of a tab: its pages under one heading per category, with their icons and summaries."""
    lines = [f"# {title}", ""]
    for category, pages in groups:
        if len(groups) > 1:
            lines += [f"## {category}", ""]
        for name, uri, meta in pages:
            icon = _icon(files, meta, uri)
            link = posixpath.relpath(uri, folder)
            image = f"![]({posixpath.relpath(icon, folder)}){{ .list-icon }} " if icon else ""
            lines.append(f"- {image}[{name}]({link}): {meta.get('summary', '')}")
        lines.append("")
    return "\n".join(lines)


def _index_entry(config, files, file, meta):
    """A page as the index shows it. `written` is false for the generated "Coming soon" pages, which have no text."""
    site = config["site_url"]
    icon = _icon(files, meta, file.src_uri)
    return {
        "id": meta.get("id") or posixpath.splitext(posixpath.basename(file.src_uri))[0],
        "type": meta["type"],
        "name": meta.get("name", file.name),
        "aliases": [str(alias) for alias in meta.get("aliases") or []],
        "category": meta.get("category"),
        "status": meta.get("status", "available"),
        "written": meta["written"],
        "summary": meta.get("summary"),
        "url": site + file.url,
        "icon": site + icon if icon else None,
        **{field: meta.get(field, default) for field, default in KEY_FIELDS.get(meta["type"], {}).items()},
        "sections": _sections(config, files, file) if meta["written"] else [],
    }


def _sections(config, files, file):
    """The page's level-2 sections, in order: their title and their Markdown without the heading line."""
    text = file.content_string
    if text.startswith("---"):
        text = text[text.find("\n---", 3) + 4:]
    sections = []
    fenced = False
    for line in text.split("\n"):
        if FENCE.match(line):
            fenced = not fenced
        elif not fenced and line.startswith("## "):
            sections.append({"title": line[3:].strip(), "lines": []})
            continue
        if sections:
            sections[-1]["lines"].append(line if fenced else _absolute_links(config, files, file, line))
    return [{"title": section["title"], "text": "\n".join(section["lines"]).strip("\n")} for section in sections]


def _absolute_links(config, files, file, line):
    """The line with each relative link or image turned into a full address of the website."""
    def absolute(match):
        target = match.group(2)
        if "://" in target or target.startswith(("#", "mailto:")):
            return match.group(0)
        path, _, anchor = target.partition("#")
        path = posixpath.normpath(posixpath.join(posixpath.dirname(file.src_uri), path))
        page = files.get_file_from_path(path) if path.endswith(".md") else None
        url = page.url if page else ("" if path == "." else path + ("/" if target.split("#")[0].endswith("/") else ""))
        return f"{match.group(1)}{config['site_url']}{url}{'#' + anchor if anchor else ''}{match.group(3)}"
    return TARGET.sub(absolute, line)


def _normal(text):
    """A search term as a program compares it: lowercase, letters and digits only."""
    return re.sub(r"[^0-9a-z]+", "", text.lower())


def _check_unique(index):
    """Fails the build if an id, a name or an alias leads to two pages."""
    owners = {}
    clashes = set()
    for page in index:
        for term in {page["id"], page["name"], *page["aliases"]}:
            key = _normal(term)
            if key in owners and owners[key] != page["id"]:
                clashes.add(f"'{term}' ({owners[key]}, {page['id']})")
            owners.setdefault(key, page["id"])
    if clashes:
        raise PluginError("The same search term leads to several pages: " + ", ".join(sorted(clashes)))


def on_post_build(config):
    index = {
        "version": INDEX_VERSION,
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "site_url": config["site_url"],
        "pages": sorted(config["_wiki_index"], key=lambda page: (page["type"], page["name"].lower())),
    }
    target = Path(config["site_dir"]) / INDEX
    target.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def on_page_markdown(markdown, page, config, files):
    uri = page.file.src_uri
    if uri == "page-format.md":
        page.meta["title"] = "Page format"
    status = page.meta.pop("status", None)  # The theme reads `status` as a badge of its own.
    name = page.meta.get("name")
    if not name:
        return markdown
    page.meta["title"] = name
    summary = page.meta.get("summary")
    if summary:
        page.meta["description"] = summary

    icon = _icon(files, page.meta, uri)
    heading = f"# {name}"
    if icon:
        relative = posixpath.relpath(icon, posixpath.dirname(uri) or ".")
        heading = f"# ![]({relative}){{ .title-icon }} {name}"
        page.meta["social"] = {"cards_layout_options": {"logo": _card_icon(config, icon)}}
    lead = "**Coming soon.** " if status == "coming-soon" else ""
    lead += f"*{summary}*" if summary and status != "coming-soon" else ""
    return f"{heading}\n\n{lead}\n\n{markdown}"


def _card_icon(config, icon):
    """The icon enlarged without blurring its pixels, for the page's preview card."""
    target = Path(".cache/wiki-icons") / icon
    if not target.exists():
        target.parent.mkdir(parents=True, exist_ok=True)
        image = Image.open(Path(config["docs_dir"]) / icon)
        image.resize((image.width * 3, image.height * 3), Image.Resampling.NEAREST).save(target)
    return str(target)
