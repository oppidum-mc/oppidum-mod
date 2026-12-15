"""MkDocs hooks for the wiki website.

- Each page's title is the `name` of its data block, and its `summary` is shown under it.
- wiki/README.md, the page format, becomes the page "Page format"; the home page lists
  every page, grouped by type, from their data blocks.
"""

import yaml
from mkdocs.structure.files import File

SECTIONS = [("building", "Buildings"), ("job", "Jobs"), ("guide", "Guides")]


def _front_matter(text):
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end < 0:
        return {}
    return yaml.safe_load(text[3:end]) or {}


def on_files(files, config):
    readme = files.get_file_from_path("README.md")
    if readme is not None:
        files.remove(readme)
        files.append(File.generated(config, "page-format.md", content=readme.content_string))

    pages = {kind: [] for kind, _ in SECTIONS}
    for file in files.documentation_pages():
        meta = _front_matter(file.content_string)
        if meta.get("type") in pages:
            pages[meta["type"]].append((meta.get("name", file.name), file.src_uri, meta))

    lines = [
        "# Oppidum Wiki",
        "",
        "The documentation of **Oppidum**, a Minecraft mod (Fabric 1.21.1) about realistic medieval villages.",
        "",
        "The wiki is being written: some links lead to pages that do not exist yet.",
        "",
    ]
    for kind, title in SECTIONS:
        if not pages[kind]:
            continue
        lines += [f"## {title}", ""]
        for name, uri, meta in sorted(pages[kind]):
            soon = " *(coming soon)*" if meta.get("status") == "coming-soon" else ""
            lines.append(f"- [{name}]({uri}){soon}: {meta.get('summary', '')}")
        lines.append("")
    lines += ["## About this wiki", "", "- [Page format](page-format.md): how the pages are written.", ""]
    files.append(File.generated(config, "index.md", content="\n".join(lines)))
    return files


def on_page_markdown(markdown, page, config, files):
    if page.file.src_uri == "page-format.md":
        page.meta["title"] = "Page format"
    # The theme reads `status` as a page badge of its own; the wiki's status is shown in the text.
    if page.meta.pop("status", None) == "coming-soon":
        markdown = "**Coming soon** in the game.\n\n" + markdown
    name = page.meta.get("name")
    if name:
        page.meta["title"] = name
    summary = page.meta.get("summary")
    if summary:
        page.meta["description"] = summary
    if summary and page.meta.get("type"):
        markdown = f"*{summary}*\n\n{markdown}"
    return markdown
