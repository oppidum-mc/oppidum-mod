# Oppidum wiki

The mod's documentation, one Markdown file per page. These files are the single source of the wiki: the same pages
are shown on Discord and, later, in the game and on a website.

Pages are added as the mod gets ready for release. They describe what is in the game, not what is planned.

## Layout

| Folder | Content | Example |
|---|---|---|
| [`buildings/`](buildings/) | One page per building | `buildings/sawmill.md` |
| [`jobs/`](jobs/) | One page per job | `jobs/sawyer.md` |
| [`guides/`](guides/) | One page per general topic (jobs, village ranks, construction…) | `guides/jobs-and-mastery.md` |
| [`assets/items/`](assets/items/) | Item icons | `assets/items/leather_cap.png` |
| [`assets/recipes/`](assets/recipes/) | Crafting recipe images | `assets/recipes/leather_cap.png` |
| [`assets/buildings/`](assets/buildings/) | Building icons: the building's block | `assets/buildings/sawmill.png` |

A page's file name is its `id` followed by `.md`.

## Page format

Every page starts with a data block (YAML front matter) and continues with the text, in fixed sections. Programs read
the data block and the section headings, so both follow the rules below and do not change from one page to the next.

### Data block

Only single values and one-line lists (`[a, b]`). No nested values.

Fields of every page:

| Field | Value |
|---|---|
| `type` | `building`, `job` or `guide` |
| `id` | The page's identifier, unique in the whole wiki: its `name` in lowercase, without apostrophes, with `-` for spaces (`Builder's Hut` gives `builders-hut`). Never changes once published |
| `name` | The English name, exactly as the game shows it. For a guide, its title. If a job has the same name as its building, the job's page adds `(job)`: `Enchanter (job)`, with the id `enchanter-job` |
| `aliases` | Other words players may search for, in lowercase. An alias belongs to one page only, and is never the `id` or the `name` of another page |
| `category` | For a building, its category in the game's building catalog: `Building`, `Agriculture`, `Industry`, `Military` or `Miscellaneous`. For a job, the category of its building. For a guide, `General` |
| `status` | `available`, or `coming-soon` for what the game shows as "coming soon" |
| `summary` | One sentence of plain text, at most 200 characters |
| `source_commit` | Short identifier of the mod version the page was last checked against |

More fields for a `building`:

| Field | Value |
|---|---|
| `max_level` | Its highest level |
| `jobs` | The `id` of each job that works there; `[]` if none |
| `unlock` | What the village needs before the building can be ordered, in one short sentence |

More fields for a `job`:

| Field | Value |
|---|---|
| `building` | The `id` of the building where the job works |

### Sections

Level-2 headings (`##`), with these exact titles, in this order. A section with nothing to say is left out. Level-3
headings (`###`) are free inside a section.

| Page type | Sections |
|---|---|
| `building` | `Overview`, `How to get it`, `Workers`, `Levels`, `Production`, `Good to know` |
| `job` | `Overview`, `What they do`, `Tools and supplies`, `Equipment`, `Good to know` |
| `guide` | Free, but always starts with `Overview` |

`Levels` holds one table with one row per level; its first column is `Level`.

`Equipment` holds one list: one line per piece the worker wears, then one line for the full set. A piece's line gives,
in this order, its icon, its name in bold and its bonus. Its crafting recipe follows, inside the same list item.

### Text

- Plain Markdown: paragraphs, lists, tables, code blocks, **bold**. No HTML.
- Names of buildings, jobs, items and windows are written as the game shows them in English.
- Commands, file names and options are written as `code`.
- **Tables**: only to compare the same values from one row to the next, such as levels. Otherwise, use a list. Discord
  does not show tables, so programs turn each row into text: every column has a title, and no cell is empty (`-` for
  nothing).
- **Shared rules**: a rule that holds for several buildings or jobs is written once, in a guide. The other pages give
  what is special to them and link to the guide.
- **Crafting recipes**: an image, then the same recipe as text, in a `text` code block of three rows, with `|` between
  the slots and `-` for an empty slot. The text is for screen readers, for search, and for programs that do not show
  images.
- **Links**: in the text, the name of a building or a job that has its own page is always a link to it, for example
  `[Sawyer](../jobs/sawyer.md)`. Not in headings, tables or code blocks, nor on the page itself. While the wiki is
  being written, a link may lead to a page that does not exist yet.

### Images

- `assets/items/` holds the mod's own item icons, as they are in the game, named after the item's id
  (`leather_cap.png`). Pages show them with a relative path: `![Leather Cap](../assets/items/leather_cap.png)`.
- `assets/recipes/` holds one image per crafting recipe, named after the id of the crafted item:
  `![Leather Cap recipe](../assets/recipes/leather_cap.png)`. These images and the text under them are made by
  `tools/recipe_images.py` from the mod's `.jar` file: never edit them by hand.
- `assets/buildings/` holds one icon per building, its block as the game shows it, named after the building's `id`
  (`sawmill.png`). They are made by `tools/building_icons.py` from the mod's `.jar` file: never edit them by hand.
- `oppidum-seal.png` is the Oppidum seal, and `favicon.png` the same seal, small, for the website.
- In the recipes, Minecraft's items are drawn from the game's own models and textures (Minecraft 1.21.1). The website
  says so at the bottom of every page: "Minecraft textures © Mojang Studios. Not an official Minecraft product."

## Index for programs

Each build of the website also publishes
[`wiki-index.json`](https://oppidum-mc.github.io/oppidum-mod/wiki-index.json): every page with its data block, for
programs such as the Discord bot's `/wiki` command. It is made by `site/hooks.py`.

```json
{
  "version": 1,
  "generated_at": "2026-12-15T17:00:00Z",
  "site_url": "https://oppidum-mc.github.io/oppidum-mod/",
  "pages": [
    {
      "id": "sawmill",
      "type": "building",
      "name": "Sawmill",
      "aliases": ["saw mill", "wood workshop", "woodworking"],
      "category": "Industry",
      "status": "available",
      "written": true,
      "summary": "The village's wood workshop. ...",
      "url": "https://oppidum-mc.github.io/oppidum-mod/buildings/sawmill/",
      "icon": "https://oppidum-mc.github.io/oppidum-mod/assets/buildings/sawmill.png",
      "unlock": "A finished Builder's Hut in the village.",
      "max_level": 5,
      "jobs": ["sawyer"],
      "sections": [
        {
          "title": "Overview",
          "text": "The Sawmill is the workshop for wood. Its worker, the [Sawyer](https://oppidum-mc.github.io/oppidum-mod/jobs/sawyer/), makes ..."
        }
      ]
    }
  ]
}
```

- `written` is `false` for a page that links lead to but that is not written yet. Such a page has `status:
  coming-soon`, no `summary`, no `category` and no `aliases` (`null` or `[]`).
- `icon` is `null` for a page without an icon (guides, and buildings without a block).
- A `building` also has `unlock`, `max_level` and `jobs`, and a `job` has `building`, copied from the data block.
- `sections` holds the page's level-2 sections in order: the heading's `title`, and the section's `text`, the page's
  own Markdown without the heading line. Relative links and images in it are turned into full addresses of the
  website; code blocks are left as they are. A page that is not written has `"sections": []`.
- `version` changes only if a field is removed or changes meaning. New fields keep the version.
- The build fails if an `id`, a `name` or an alias leads to two pages, compared in lowercase with letters and digits
  only (`Builder's Hut` and `builders hut` are the same term).
