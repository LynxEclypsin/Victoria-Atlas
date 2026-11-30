# Victoria Atlas — Version History & Development Roadmap

**Document type:** Project version plan and learning-to-release map  
**Version:** 1.0  
**Last updated:** 27 November 2026  
**Planning basis:** Older Victoria Atlas version notes, reconciled with the more recent learning record and the 15-phase learning roadmap.

> **Current project position: v0.7.0 — CSS Layout & Visual Foundations (in progress).** The first website prototype, v0.6.0, is complete. Flexbox and most of the core visual styling work for v0.7.0 have been studied. The remaining work is spacing refinement, a few visual properties, and an integrated styling exercise. The encyclopedia structure, JavaScript functionality, and first public deployment are still ahead.

---

## 1. Purpose and versioning model

This document organizes Victoria Atlas by **project versions**, from the original Python prototype through the first website deployment and the longer-term dynamic, interactive, AI-assisted, and personal systems.

It complements—not replaces—the separate learning inventory. The distinction is:

- **Version roadmap:** what the product becomes at each release and what capabilities belong in that release.
- **Learning roadmap:** the concepts and skills studied to build those capabilities.

The version labels are planning milestones. A version is not complete merely because its topics have been mentioned in a lesson. A release is complete when its stated result works in the project and its acceptance checks are satisfied.

### Version families

| Version family | Product stage | Main outcome |
|---|---|---|
| v0.1–v0.6 | Prototype and first website foundation | Python prototype followed by a static HTML/CSS website skeleton |
| v0.7–v0.9 | Pre-release website development | Styled layout, complete static encyclopedia, then frontend functionality |
| v1.0 | First website release | A usable, responsive, publicly accessible Victoria Atlas website |
| v1.1–v1.9 | Dynamic website | External data, Python backend, database, advanced search, content tools, quality, and reliability |
| v2.x | Interactive Atlas | Interactive map and world exploration |
| v3.x | AI integration | Victoria Atlas AI Assistant with lore retrieval and context-aware answers |
| v4.x | Advanced personal systems | Accounts, personal notes, annotations, and private or collaborative layers |

**Numbering convention:** The `.0` at the end denotes the planned release checkpoint (for example, `v1.5.0`). Intermediate patch numbers can be used for bug fixes or small corrections if useful. The roadmap does not require every possible patch release to be created.

---

# 2. Completed development history

These versions are historical milestones. Their status is based on the version notes supplied for this document and the later learning history.

## v0.1.0 — Foundation
**Status: COMPLETED**

**Goal:** Create the first Victoria Atlas Python program and establish the programming foundations.

**Work recorded:**

- Created the first Victoria Atlas Python program.
- Learned basic Python syntax and program structure.
- Used `print()` to display output.
- Worked with variables, values, strings, integers, assignment, and basic expressions.
- Introduced conditions and Boolean reasoning as the prototype's logic developed.

**Release result:** The first runnable terminal-based Victoria Atlas foundation.

## v0.2.0 — Lore Database
**Status: COMPLETED**

**Goal:** Represent Victoria's lore as structured information rather than scattering it through program logic.

**Work recorded:**

- Introduced dictionaries, keys, and values.
- Organized structured region information.
- Began separating data from program logic.
- Worked with nested dictionaries and collections as the lore structure grew, including lists and tuples.

**Release result:** The prototype had a structured lore collection that the program could read.

## v0.3.0 — Search & Logic
**Status: COMPLETED**

**Goal:** Search the lore collection and make matching behavior useful.

**Work recorded:**

- Implemented search behavior.
- Added exact and partial matching.
- Used string normalization and methods such as `.strip()`, `.lower()`, `.replace()`, and `.title()`.
- Practiced Boolean logic (`and`, `or`, `not`) and membership checks (`in`, `not in`).
- Used a query variable and a results collection to gather matches.
- Collected matching entries in a results list for display.

**Release result:** Users could search the prototype's stored lore and receive matching results.

## v0.4.0 — Functional Navigation
**Status: COMPLETED**

**Goal:** Connect separate program features into a navigable terminal experience.

**Work recorded:**

- Connected menus and region selection.
- Connected search to the navigation flow.
- Added return navigation.
- Used `while`, `while True`, and `for` loops to keep the program running through menu choices.
- Practiced `input()`, `int()`, `.isdigit()`, and menu validation.
- Used list indexing and menu choices to navigate to the intended item.

**Release result:** The terminal prototype became navigable rather than a collection of disconnected demonstrations.

## v0.5.0 — Python Prototype & Refactoring
**Status: COMPLETED**

**Goal:** Consolidate the Python prototype and improve code reuse and maintainability.

**Work recorded:**

- Created the first broader Victoria Atlas sketch in Python.
- Studied dynamic menus and reusable functions.
- Practiced list comprehensions.
- Used `setdefault()` and `enumerate()`.
- Applied the DRY principle (Don't Repeat Yourself).
- Also studied related dictionary and list operations such as `.items()`, `.get()`, and `.append()`.
- Used `def` to define functions and worked with reusable logic; `len()` was also used in the prototype.

**Release result:** Victoria Atlas Python prototype v0.5, with more reusable logic and structured data.

## v0.6.0 — First Website Prototype
**Status: COMPLETED**

**Goal:** Move Victoria Atlas from a terminal program into its first browser-based structure.

**Work recorded:**

- Transitioned into HTML and CSS.
- Created a homepage and regions page.
- Created individual region pages.
- Added hyperlinks and navigation between pages.
- Organized files into folders and used relative paths.
- Added initial CSS styling.
- Learned core HTML structure and elements including `<h1>`, `<h2>`, `<p>`, `<ul>`, `<li>`, `<a>`, and `<footer>`, along with attributes such as `href`.
- Practiced semantic elements, nesting, external CSS linking, element/class/ID/universal selectors, specificity, and inheritance.
- Used CSS properties and values, named colors, and `rgb(...)` color notation.

**Release result:** A multi-page static website skeleton for Victoria Atlas.

---

# 3. Current development version

## v0.7.0 — CSS Layout & Visual Foundations
**Status: IN PROGRESS — CURRENT VERSION**

**Goal:** Control the layout and visual presentation of Victoria Atlas so its pages and components feel coherent, readable, and consistent.

### Completed learning within v0.7.0

**Display and Flexbox**

- `display: block`, `display: inline`, and `display: inline-block` (covered in the earlier display lessons).
- `display: flex`, flex containers, and flex items.
- `flex-direction`, `row`, and `column`.
- Main axis and cross axis.
- `justify-content` and `align-items`.
- Centering and distributing items.
- `gap` and basic Flexbox navigation.

**Dimensions and box behavior**

- `width` and `height` (learned earlier and applied here).
- `box-sizing` and `border-box` (learned in the earlier Box Model lesson).
- `min-width` and `max-width`, including how their constraints interact.

**Borders**

- `border`, border width, color, and style.
- `solid`, `dashed`, `dotted`, `double`, and `none`.
- Individual sides: `border-top`, `border-right`, `border-bottom`, and `border-left`.
- Border shorthand and side-specific overrides.
- `border-radius`, percentage rounding, individual corners, and one-to-four-value shorthand.

**Backgrounds**

- `background-color` and `background-image`.
- Difference between a CSS background image and an HTML `<img>` element.
- `background-size: cover` and `contain`.
- `background-position` and `background-repeat`, including `repeat-x`, `repeat-y`, and `no-repeat`.

**Typography**

- `font-size`, `font-weight`, and numeric font weights.
- `font-family` and fallback families such as `serif`, `sans-serif`, and `monospace`.
- `text-align`, `line-height`, and `letter-spacing`.

### Remaining work for v0.7.0

- Reinforce the previously learned distinction between margin and padding.
- Practise individual margin sides: `margin-top`, `margin-right`, `margin-bottom`, and `margin-left`.
- Practise individual padding sides: `padding-top`, `padding-right`, `padding-bottom`, and `padding-left`.
- Learn and practise one-, two-, three-, and four-value margin and padding shorthand.
- Learn `word-spacing`.
- Learn `box-shadow` and `opacity`.
- Combine layout, dimensions, borders, backgrounds, typography, and spacing in a Victoria Atlas styling exercise.
- Review the homepage's visual hierarchy and apply the styling consistently.

**Important learning-history note:** Margin, padding, and their difference were already covered in the older Box Model lesson (recorded as Lesson 7 COMPLETE). They are not new concepts. The current work deepens recall and covers individual sides and shorthand, which are not yet confirmed as learned. Flexbox is also already completed; it should not be retaught from the beginning.

**Release result:** A properly structured and styled website layout, with consistent visual foundations that can be reused in the encyclopedia pages.

**Exit criteria:** The learner can explain and apply the core layout and styling properties, and the actual website has a consistent baseline style. Do not mark v0.7.0 complete until the remaining work and practical exercise are done.

---

# 4. Pre-release website versions

## v0.8.0 — Complete Static Encyclopedia Structure
**Status: UPCOMING**

**Goal:** Turn the website skeleton into a browsable static encyclopedia with a consistent structure for Victoria's lore.

**Planned work:**

- Establish a consistent template-like structure for static region pages (the pages are still manually authored at this stage).
- Implement the region-page skeleton supplied by Sol.
- Standardize sections such as overview, history, culture, geography, notable locations, and other canon-appropriate categories.
- Connect region pages to their locations and related entries using ordinary page links.
- Establish navigation between related entries.
- Improve the Search page's interface, while keeping full data-backed search for a later version.
- Check that navigation, headings, and page layouts remain consistent across the site.

**Scope boundary:** v0.8 is a static encyclopedia. It does not require a backend, database, dynamic template engine, or interactive map.

**Release result:** A browsable static Victoria encyclopedia with consistent region pages and connected navigation.

**Exit criteria:** The planned core pages exist, follow an agreed structure, link to relevant static pages, and can be browsed without broken navigation.

## v0.9.0 — Frontend Functionality & Release Readiness
**Status: UPCOMING**

**Goal:** Add real browser-side behavior and prepare the website for its first public release.

**Planned JavaScript learning:**

- JavaScript fundamentals: variables, values, data types, operators, conditions, loops, and functions.
- Arrays and objects.
- DOM fundamentals and selecting elements.
- Reading and changing page content through the DOM.
- Event listeners and click interactions.
- Handling search input and button events.
- Updating the page dynamically with JavaScript.
- Basic frontend form/input validation.
- Debugging in browser developer tools.

**Planned frontend features:**

- Functional frontend search over the initial website content or a small controlled in-memory dataset.
- Dynamic search results and clear empty-result behavior.
- Useful click interactions beyond ordinary page navigation.
- Basic validation and interaction feedback.

**Release-readiness work:**

- Introduce the responsive essentials needed for a usable first release: flexible sizing, viewport testing, and introductory media queries where needed.
- Check navigation and core pages at desktop and mobile widths.
- Check keyboard access, readable contrast, image alternative text, and visible focus indicators for core interactions.

**Scope boundary:** This is still primarily a frontend website. It does not require Flask, a SQL database, AI, or the full interactive map. The search is a first frontend implementation, not yet the advanced cross-entry search planned for v1.4.0.

**Release result:** A front-end interactive website with working search and enough responsive and usability preparation for v1.0.0.

## v1.0.0 — Victoria Atlas: First Website Release
**Status: UPCOMING — FIRST PUBLIC RELEASE**

**Goal:** Publish the first genuinely usable version of Victoria Atlas so Sol can access it through a public URL.

**Expected features:**

- Homepage.
- Regions overview.
- Individual region pages.
- Readable, consistently structured lore sections.
- Clickable navigation and working internal links.
- Functional frontend search.
- Consistent visual layout.
- Basic responsive behavior on desktop and mobile.
- Basic accessibility and usability checks for core navigation and content.
- Public deployment and a shareable URL.

**Explicitly out of scope for v1.0.0:** Elaborate animations, advanced graphics, interactive map systems, AI integration, user accounts, and a full database-backed content platform.

**Release result:** A real, shareable Victoria Atlas website. This is the first public product release, not the final architecture.

**Exit criteria:** The deployed site loads publicly, the core pages and links work, search works within its defined frontend scope, and the main pages remain usable on desktop and mobile.

---

# 5. Dynamic website versions — v1.x

These versions begin **after** the v1.0.0 website release. They evolve the static/front-end website into a data-driven application with persistent content and more mature features.

## v1.1.0 — Data Management & Dynamic Content
**Status: PLANNED**

**Goal:** Separate Victoria's content from page markup and make the site data-driven.

**Study and implementation:**

- JSON syntax, objects, arrays, strings, numbers, booleans, and null.
- Read and write JSON files using Python.
- Organize lore into consistent external data files.
- Define predictable fields and record structures for regions, characters, locations, items, and events.
- Introduce basic data validation and error handling.
- Create reusable page templates.
- Generate or populate pages from structured data rather than manually repeating the same HTML structure.
- Keep content, presentation, and program logic separate.

**Release result:** Victoria content is stored separately and can be rendered through reusable structures.

## v1.2.0 — Python Backend with Flask
**Status: PLANNED**

**Goal:** Introduce a server-side application and connect the website to Python backend logic.

**Study and implementation:**

- Client/server model and the role of a web server.
- HTTP request and response basics.
- Routes and URL parameters.
- Flask fundamentals and application structure.
- Server-side rendering and templates.
- Connect Python application logic to website pages.
- Send data from backend routes to templates.
- Basic error handling and configuration.
- Keep secret values and API keys on the server, not in browser code.

**Release result:** Victoria Atlas is served by a Python backend and can generate pages using server-side routes and templates.

## v1.3.0 — Database Integration
**Status: PLANNED**

**Goal:** Move persistent lore storage from separate files into a relational database where appropriate.

**Study and implementation:**

- Relational database concepts.
- SQLite fundamentals.
- SQL syntax and queries.
- Tables, records, columns, and data types.
- Primary keys and foreign keys.
- Relationships between regions, characters, locations, items, and events.
- CRUD operations: create, read, update, delete.
- Connect Flask/Python to SQLite.
- Database constraints and basic schema changes.

**Release result:** Victoria's structured content can be stored, queried, and updated in a persistent database.

## v1.4.0 — Advanced Search
**Status: PLANNED**

**Goal:** Build a comprehensive search experience across the growing Atlas data model.

**Study and implementation:**

- Search across different entry types.
- Exact, partial, and normalized matching over structured records.
- Filtering by entry type, region, category, or other useful metadata.
- Sorting and relevance ranking.
- Fuzzy matching and typo tolerance, introduced only after simpler search is reliable.
- Pagination or grouped results if result volume requires it.
- Search empty states, no-result handling, and clear result presentation.

**Release result:** Users can find lore across multiple connected categories with stronger filtering and matching.

## v1.5.0 — Content Management & Authoring Workflow
**Status: PLANNED — PROPOSED ADDITION**

**Goal:** Make it easier to maintain and correct Atlas content without editing every record manually in code.

**Study and implementation:**

- Forms and structured input.
- Create and edit workflows for lore records.
- Validation of required fields and allowed values.
- Draft versus published content states, if useful.
- Safe content updates and confirmation before destructive actions.
- A private owner/editor workflow; public user accounts remain a later v4 feature.

**Release result:** A controlled way to maintain the encyclopedia's content as it grows.

## v1.6.0 — Lore Relationships & Cross-References
**Status: PLANNED — PROPOSED ADDITION**

**Goal:** Make connections between Atlas entries explicit, reusable, and navigable.

**Study and implementation:**

- Model typed relationships between entities.
- Link characters to locations, regions, factions, events, and items.
- Related-entry sections and backlinks.
- Detect missing or broken references.
- Explore graph concepts if the relationships become too complex for simple relational links.

**Release result:** Atlas entries become meaningfully interconnected rather than relying only on manually written links.

## v1.7.0 — Media & Asset Management
**Status: PLANNED — PROPOSED ADDITION**

**Goal:** Organize the visual assets used throughout the encyclopedia.

**Study and implementation:**

- Image and file organization.
- Asset metadata and descriptive naming.
- Image dimensions, formats, and optimization.
- Alternative text and captions.
- Safe upload and storage practices if user-facing uploads are introduced.
- Reusable image display patterns for entries and galleries.

**Release result:** Victoria Atlas can use a consistent, maintainable library of visual assets.

## v1.8.0 — Testing, Accessibility & Security
**Status: PLANNED — PROPOSED ADDITION**

**Goal:** Improve reliability, inclusive usability, and protection of the growing application.

**Study and implementation:**

- Unit tests for important data and search logic.
- Integration tests for routes and database operations.
- Browser-level checks for core user journeys.
- Input validation and safe output handling.
- Common web security fundamentals, including protection against unsafe input and exposed secrets.
- Accessibility review: semantic structure, keyboard operation, focus, contrast, labels, and alternative text.
- Error states and useful diagnostic logging.

**Release result:** More reliable and safer Atlas features, with core journeys tested and accessible.

## v1.9.0 — Performance, Reliability & v2 Preparation
**Status: PLANNED — PROPOSED ADDITION**

**Goal:** Prepare the application and data model for the larger interactive-map expansion.

**Study and implementation:**

- Pagination and efficient data retrieval where needed.
- Query optimization and indexes when justified by measured use.
- Caching fundamentals where useful.
- Backups and recovery practices.
- Production logging and basic monitoring.
- Database migration practices.
- Repeatable deployment workflow and environment configuration.
- Review data relationships and geographic fields needed by the future map.

**Release result:** A stable, maintainable dynamic Atlas that is ready for the interactive world-exploration phase.

---

# 6. v2.x — Interactive Atlas & World Exploration

**Major goal:** Turn Victoria Atlas into an explorable geographic experience connected to its encyclopedia data.

## v2.0.0 — Interactive Map Foundation
**Status: FUTURE**

- Define what the map must represent and how users should explore it.
- Decide on the map representation and rendering approach based on Victoria's geography and art assets.
- Define map data structures and the relationship between map features and encyclopedia records.
- Establish a first map view and navigation model.

**Result:** A working technical foundation for the interactive map.

## v2.1.0 — Geographic Data & Region Boundaries
- Represent regions, kingdoms, territories, and relevant geographic features.
- Store coordinates, shapes, boundaries, and hierarchy in a consistent way.
- Display the region layout accurately against the chosen map artwork or geographic model.

## v2.2.0 — Clickable Regions & Location Markers
- Clickable region areas.
- Location markers and points of interest.
- Region and location detail panels or popovers.
- Navigation from a map feature to its encyclopedia entry.

## v2.3.0 — Map Filters & World Navigation
- Filter locations by type, region, category, or other useful properties.
- Navigate between regions and kingdoms.
- Show and hide map layers where needed.
- Improve marker grouping and map usability when many locations exist.

## v2.4.0 — Lore Relationships on the Map
- Connect map locations to characters, events, items, and lore entries.
- Show related records from a selected place.
- Support navigation between the map and the encyclopedia.

## v2.5.0 — Timeline Integration
- Connect places and events to historical periods.
- Filter or explore locations through time.
- Relate map exploration to the Atlas timeline.

## v2.6.0 — Exploration Experience & Refinement
- Improve exploration flow and map feedback.
- Responsive map behavior and accessibility.
- Performance for larger maps and more markers.
- Final usability review of the integrated world exploration system.

**v2.x result:** An interactive Victoria Atlas map with clickable regions, location markers, filters, connected lore, and timeline-aware exploration.

---

# 7. v3.x — AI Integration: Victoria Atlas AI Assistant

**Major goal:** Add an AI assistant that can answer questions using the Atlas's own organized lore, rather than relying on unsupported guesses.

## v3.0.0 — AI Assistant Foundation
- Define assistant use cases and boundaries.
- Learn API integration from the backend.
- Keep API credentials server-side.
- Design how the assistant receives a question and returns an answer.
- Establish response handling, errors, privacy, and usage limits.

## v3.1.0 — Lore Ingestion & Preparation
- Prepare lore records for retrieval.
- Chunk longer documents where appropriate.
- Preserve metadata such as entry type, title, region, and source location.
- Refresh the assistant's knowledge when Atlas content changes.

## v3.2.0 — Embeddings & Retrieval
- Understand embeddings and semantic similarity.
- Choose an appropriate vector storage/retrieval approach based on scale and architecture.
- Retrieve relevant lore passages for a user's question.
- Combine semantic retrieval with ordinary filters and keyword search where helpful.

## v3.3.0 — Retrieval-Augmented Generation (RAG)
- Assemble relevant retrieved context for the model.
- Generate answers grounded in retrieved Atlas material.
- Provide source references or links to the entries used.
- Handle missing evidence by acknowledging uncertainty rather than inventing canon.

## v3.4.0 — Cross-Entry Questions & Context-Aware Answers
- Answer questions that require information from multiple entries.
- Handle questions such as where a character appears, which events involve a location, or how two lore entries connect.
- Preserve relevant conversational context without confusing it with canonical Atlas data.

## v3.5.0 — Navigation Assistance & Assistant Refinement
- Suggest relevant Atlas entries and places to explore.
- Link answers to map locations and encyclopedia pages.
- Evaluate answer quality, source accuracy, and failure cases.
- Add safeguards against unsupported claims and prompt injection from stored lore.
- Monitor reliability, latency, privacy, and API cost.

**v3.x result:** A Victoria Atlas AI Assistant that can retrieve and explain the world's lore, answer cross-entry questions, cite relevant Atlas material, and help users navigate the encyclopedia.

---

# 8. v4.x — Advanced Personal Systems

**Major goal:** Add personal and potentially collaborative layers without confusing user-created information with official Victoria canon.

## v4.0.0 — Accounts, Identity & Permissions
- User registration and sign-in.
- Account identity and profile basics.
- Authentication and authorization concepts.
- Permissions separating public, private, and owner/editor actions.
- Secure account and session handling.

## v4.1.0 — Personal Notes & Bookmarks
- Private notes attached to lore entries.
- Bookmarks and saved entries.
- Personal organization of research and references.

## v4.2.0 — Map Annotations
- Personal map markers and drawings.
- Notes attached to geographic locations.
- Toggle personal annotations independently from official map layers.

## v4.3.0 — Personal Character Entries
- User-created character records.
- Clearly distinguish personal entries from official canon.
- Private or shareable visibility settings.

## v4.4.0 — Personal & Collaborative Information Layers
- Private and shared information layers.
- Sharing permissions and collaboration controls.
- Change history and conflict handling where multiple people edit shared material.

**v4.x result:** A personalized Atlas experience where users can maintain their own notes, annotations, and entries alongside the official encyclopedia.

**Scope note:** These are long-term possibilities, not finalized specifications. Their value and privacy model should be reviewed before implementation.

---

\newpage

# 9. Version-to-learning-roadmap crosswalk

The older 15-phase learning roadmap tracks what you study. This version roadmap tracks the product releases those skills support. The two structures overlap, but they are not interchangeable.

| Learning roadmap phase | Main subject | Version roadmap alignment |
|---|---|---|
| Phase 1 | Python foundations | v0.1–v0.5 (completed) |
| Phase 2 | HTML foundations | v0.6–v0.8 |
| Phase 3 | CSS foundations | v0.6–v0.7 |
| Phase 4 | CSS Box Model | v0.7 (with historical learning in the earlier Box Model lesson) |
| Phase 5 | Display & Flexbox | v0.7 (Flexbox completed) |
| Phase 6 | Website Styling | v0.7 (current) |
| Phase 7 | Interactive UI | v0.9 |
| Phase 8 | Responsive Web Design | v0.9 release readiness, then refinement in v1.x |
| Phase 9 | Python development — return to Python | v1.1–v1.2 |
| Phase 10 | Data layer and databases | v1.1 and v1.3 |
| Phase 11 | Backend development | v1.2 |
| Phase 12 | Real and advanced search | v0.9 basic frontend search; v1.4 advanced data-backed search |
| Phase 13 | Interactive Atlas | v2.x |
| Phase 14 | Advanced Victoria systems | Distributed across v2.x, v3.x, and v4.x |
| Phase 15 | Deployment | v1.0 first public release; v1.9 production maturity and later maintenance |

# 10. What changed from the previous roadmap document

This version document is intentionally different from the **Master Learning Inventory & Updated Roadmap**. It reorganizes the project around releases and product capabilities.

1. **Version history is now the primary structure.** The previous document was organized around 15 learning phases. This one records v0.1.0 through v4.x as product-development stages.
2. **The historical v0.1–v0.6 sequence is restored.** Your Python prototype milestones and first website prototype are recorded as completed releases, rather than being compressed into broad learning phases.
3. **Your current position is identified as v0.7.0.** This is in progress, not complete. The record includes the later Flexbox, dimensions, borders, backgrounds, and typography lessons.
4. **Earlier learning is preserved.** The older Box Model lesson already covered margin and padding. The current work is reinforcement plus individual sides and shorthand—not first exposure.
5. **v0.8 and v0.9 are separated clearly.** v0.8 builds the static encyclopedia structure; v0.9 adds JavaScript-driven frontend behavior and release readiness.
6. **v1.0 is treated as a real first public release.** A working URL, core pages, frontend search, consistent layout, and basic responsive behavior are release requirements. A backend or AI system is not required for this first release.
7. **The blank v1.5–v1.9 versions now have proposed plans.** They cover content management, lore relationships, media assets, testing/accessibility/security, and performance/reliability. These are planning recommendations and can be revised as the project evolves.
8. **v2, v3, and v4 have more explicit sub-version paths.** Interactive mapping, AI/RAG, and personal systems are separated into incremental releases rather than one enormous feature milestone each.
9. **A crosswalk connects the old 15 learning phases to the new version system.** This keeps the learning plan and project plan synchronized without mixing their numbering.
10. **Release completion now has acceptance criteria.** A topic being taught is not enough to mark a project version complete; the feature must work in the Atlas.

---

# 11. Current status and next actions

## Current version

**v0.7.0 — CSS Layout & Visual Foundations**  
**Status:** In progress.  
**Previous completed version:** v0.6.0 — First Website Prototype.

### Completed in the current version
- Flexbox fundamentals and navigation layout concepts.
- Width, height, `box-sizing`, `min-width`, and `max-width`.
- Borders and rounded corners.
- Background colors, images, sizing, positioning, and repeat behavior.
- Typography fundamentals through `letter-spacing`.

### Remaining before v0.7.0 can close
1. Reinforce margin versus padding.
2. Learn individual margin and padding sides.
3. Learn margin and padding shorthand.
4. Learn `word-spacing`.
5. Learn `box-shadow` and `opacity`.
6. Complete a practical styling exercise on a Victoria Atlas page.
7. Review the visual consistency of the homepage and navigation.

### Immediate next lesson
Continue the spacing section. Margin and padding are historical learned topics; use a short diagnostic first, then teach the unconfirmed individual-side and shorthand details. Do not restart Flexbox or the completed border/background lessons.

### Next versions after v0.7.0
- **v0.8.0:** Complete the static encyclopedia structure.
- **v0.9.0:** Add JavaScript frontend functionality and release readiness.
- **v1.0.0:** Publish the first usable website so Sol can access it through a URL.

---

# 12. Planning principles

- Preserve Victoria's established canon and use the region-page structure supplied by Sol where applicable.
- Keep product versions and learning phases as separate, cross-referenced systems.
- Build the simplest working release that meets each version's goal; avoid adding AI, databases, or elaborate map systems before their prerequisites exist.
- Choose libraries, frameworks, database technologies, and map tools when the requirements are clear—not simply because they are popular.
- Keep content separate from presentation and application logic as the project grows.
- Prefer incremental, testable releases over a single large rewrite.
- Mark a version complete only when its release result and acceptance criteria are satisfied.
- Treat proposed versions v1.5–v1.9 and all v2.x–v4.x plans as adjustable plans, not immutable promises.

**Authoritative status at the time of this document:** Victoria Atlas is at **v0.7.0 — CSS Layout & Visual Foundations, in progress**. The next product milestone is v0.8.0, but first finish the remaining v0.7.0 styling work.
