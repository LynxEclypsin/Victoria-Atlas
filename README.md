# Victoria-Atlas

> **A living atlas for a world worth exploring.**  
> *May your heart be your guiding key to open the doors of this adventure.*

Victoria Atlas is a personal software and worldbuilding project built around **Victoria**, a fictional world with its own regions, histories, peoples, environments, and systems. The goal is to turn that worldbuilding into an interactive digital atlas: a place where people can explore the world, discover its lore, and eventually build a personal connection with the places and stories they find.

It is also a practical Computer Science learning project. New programming concepts are learned by applying them to something meaningful, then testing, questioning, and improving the result. The software should grow alongside the developer—not become so complicated that the learning and creativity get buried underneath it.

## The idea

Victoria Atlas has two sides that belong together:

- **The world:** a creative, evolving body of fictional knowledge. Its canon, open questions, experiments, and possibilities deserve to be organized without losing their imagination.
- **The atlas:** a real software project that makes that knowledge explorable through a thoughtful interface and, over time, richer interactions.

The long-term experience is envisioned as more than a collection of static pages. It may grow to include an encyclopedia, a searchable knowledge system, an interactive map, an AI assistant grounded in Victoria's established material, and a personal space where players can save notes or discoveries.

These are destinations, not features that need to be built all at once.

## Guiding principles

1. **Creativity leads; technology supports it.** Architecture should make the world easier to explore and expand, never dictate what the world can become.
2. **Build in understandable steps.** Prefer a small working improvement over a large unexplained rewrite.
3. **Keep information separate from presentation.** The long-term goal is for the application to read structured world data, rather than requiring every new region or entry to be hard-coded into interface logic.
4. **Reuse thoughtfully.** Before building a feature from scratch, investigate whether a suitable, maintained tool or library already exists.
5. **Keep the project cohesive.** The future direction is a modular application with clear areas of responsibility, not a collection of prematurely separated services.
6. **Protect the integrity of the lore.** The software may organize and present Victoria's canon; it must not silently invent it.
7. **Learn by investigating.** Ask why, make a prediction, test the behavior, observe the result, and refine the mental model.

## Current project state

**Status checked against the project context and the source archive shared on 19 November 2026.** The source archive is a working snapshot; it does not contain a formal version file or a complete history of every change.

### Confirmed milestones

- **Python prototype v0.5 — complete.** The first small terminal-based Atlas was built in Python. It uses a central `lore_db` dictionary, generates region choices dynamically, displays entries through a reusable function, and includes a basic title/key search.
- **Website milestone v0.6.0 — recorded as completed.** The project moved from a terminal prototype to a local multi-page website built with HTML and CSS.
- **Website development — ongoing.** The current learning and implementation work continues beyond the original master-context save file. HTML/CSS fundamentals have been applied in the project, and layout work including Flexbox is part of the learning path.

### Current website snapshot

```text
Victoria Atlas/
├── index.html
├── css/
│   └── style.css
├── pages/
│   ├── regions.html
│   ├── search.html
│   ├── luxottica.html
│   ├── nocturnia.html
│   ├── dawnscathe.html
│   └── valcara.html
└── Victoria_AtlasV1.py
```

This tree reflects the uploaded source snapshot. File names are shown in their current lowercase form; preserve the actual casing when linking to them, especially on case-sensitive systems.

### What exists today

- A homepage at `index.html` with introductory copy and navigation links.
- A regions overview with links to Luxottica, Nocturnia, Dawnscathe, and Valcara.
- Individual starter pages for those four regions.
- An external stylesheet at `css/style.css` with the project's early dark, purple, pink, cyan, and green visual direction.
- Initial Flexbox use in the stylesheet.
- The separate Python learning prototype `Victoria_AtlasV1.py`.

### Known work remaining in the current snapshot

- The region pages reference the stylesheet as `css/style.css`, even though they live one directory below the stylesheet. Their relative path needs to be corrected to `../css/style.css`.
- `pages/regions.html` does not yet link the shared stylesheet.
- `pages/search.html` exists but is empty; the website search feature is not implemented.
- The region pages are content scaffolds, not complete encyclopedia entries.
- Some HTML documents need consistent metadata and complete document structure, including appropriate closing tags.
- The current CSS includes broad element styling that should be reviewed as the layout becomes more sophisticated.

These are observations from the supplied snapshot, not claims that the issues remain unchanged in a later local copy. Check the actual working files before making changes.

## How to run the current project

### Website

The website is currently a local static prototype. No build process, backend, API, database, or public hosting is required to view the existing pages.

1. Open the project folder in VS Code or your file manager.
2. Open `index.html` in a browser.
3. Follow the navigation links and test the pages.

A local development-server extension may be used later if it helps the workflow, but it is not a required project dependency at this stage.

### Python prototype

From the project root, run:

```bash
python Victoria_AtlasV1.py
```

The Python file is an educational prototype, not the website's backend. It does not currently persist edits to a database or provide an API to the website.

## Architectural direction

The present implementation should remain small and easy to understand. As the project grows, the preferred direction is a **modular monolith**: one cohesive application with clear internal modules and shared foundations.

The future areas of responsibility are:

| Area | Responsibility | Status |
|---|---|---|
| Encyclopedia | Regions, peoples, history, environments, culture, and other lore entries | Starter pages exist |
| Search | Find relevant information across structured Atlas content | Planned; web page is empty |
| Interactive Map | Explore Victoria geographically and connect places to entries | Future |
| AI Assistant | Answer questions using established, organized Victoria material | Future |
| Player Space | Personal notes, saved entries, and discoveries | Future |
| Shared foundations | Navigation, data access, reusable UI, and common utilities | Introduce only as real needs emerge |

These are logical modules, not separate deployed services. Do not introduce microservices or multiple applications without a concrete need.

### Data direction

The long-term principle is:

> **The data knows Victoria. The application reads the data. The interface presents it.**

The Python prototype already explored centralized data and reusable display logic. The website has not yet adopted a shared data layer. A structured file format such as JSON may be a useful intermediate step, but the final format and any database are not yet decided. Make that decision when the content model and feature requirements are clearer.

### Technology decisions

No production backend, database, API, map library, or AI framework has been selected. Flask, SQLite, map libraries, and retrieval-based AI approaches are candidates to investigate—not commitments. Evaluate fit, maintenance, security, compatibility, documentation, accessibility where relevant, licensing, and the complexity they add. Record meaningful decisions in lightweight Architecture Decision Records (ADRs).

## Documentation

- [`ROADMAP.md`](./ROADMAP.md) — current status, priorities, dependencies, and future milestones.
- [`AGENTS.md`](./AGENTS.md) — collaboration, coding, learning, architecture, and lore-handling instructions for contributors and AI assistants.

As technical decisions become consequential, record them in `docs/decisions/` using a short ADR. Do not create documentation folders or process for their own sake; add them when they solve a real coordination problem.

## The spirit of the project

Victoria Atlas should feel like an invitation to explore: atmospheric, imaginative, and polished, with a visual identity that can draw from deep purple, blue, cyan, and other luminous accents while keeping text readable and navigation clear.

The world is allowed to be ambitious. The implementation is allowed to be incremental. A small, well-understood step is still progress toward the larger vision.
