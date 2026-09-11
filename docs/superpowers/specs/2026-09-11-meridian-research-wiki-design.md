# Design: Meridian Research Wiki

**Date:** 2026-09-11
**Status:** Approved (design) — pending implementation plan

## Purpose

Prepare the student team for the Meridian Markets stakeholder interview by
building a persistent, interlinked knowledge base ("wiki") that does two
things equally:

1. Gives every team member the same grounded understanding of Meridian —
   its business, its data, its constraints — before the interview.
2. Surfaces a running, organized set of interview questions, derived from
   what the knowledge base shows is known versus unclear or missing.

The wiki is meant to persist and grow across the full capstone (not just
the interview), following the pattern described in
[Karpathy's LLM wiki gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f):
raw sources stay immutable, an LLM incrementally builds and maintains
interlinked markdown pages from them, and a schema document disciplines
how that maintenance happens.

## Background

Two documents already exist in this repo and anchor the wiki's first
content:

- `raw/client-brief.md` — Dana Okafor's engagement brief: business
  context, data inventory, NDA terms, timeline.
- `docs/data-handling-checklist.md` — derived from the brief, governs how
  project data (including the not-yet-received extract) is handled, with
  an "Open Questions for Dana" section that should seed part of the
  interview-question list.

The brief's NDA terms are a hard constraint on this wiki, not just on the
data extract: **customer records and employee data — including any
excerpts — never go into an AI tool.** Since this wiki is built and
maintained by an AI (Claude), that constraint applies directly to what the
wiki is allowed to contain.

## Non-Goals

- **No extract content.** This wiki does not ingest the POS/loyalty/labor/
  store-attribute extract once received, raw or summarized. See "NDA
  Boundary" below.
- **No tooling beyond markdown files.** No Obsidian vault config, no
  embeddings/search index, no automation scripts. The gist mentions these
  as optional at scale; this project is small enough that plain markdown
  + wikilinks is sufficient.
- **No second research round baked into this spec.** Initial build
  includes one round of public research (see "Initial Build Scope"). Later
  rounds (after the interview, after each workshop) are follow-up
  ingestion work using the same workflow, not part of this build.

## Architecture

Maps to the gist's three layers:

| Layer | This project |
|---|---|
| 1. Raw sources | `raw/client-brief.md`, `docs/data-handling-checklist.md`, plus cited public web sources (linked by URL, not copied wholesale) |
| 2. The wiki | `wiki/` — markdown pages across sources/entities/concepts/analysis/questions, plus `index.md` and `log.md` |
| 3. The schema | `wiki/CLAUDE.md` — conventions, templates, workflows |

## Directory Structure

```
wiki/
  CLAUDE.md        # schema: conventions, page templates, workflows
  index.md         # catalog of all pages, one-line summaries, by category
  log.md           # chronological change log
  questions.md     # single running interview-question list, grouped by topic
  sources/
    client-brief.md
    data-handling-checklist.md
    <one page per public research finding>
  entities/
    meridian-markets.md
    dana-okafor.md
    <competitor pages as research surfaces them>
    <market/region page for LA-OC-Ventura specialty grocery>
  concepts/
    <retail/analytics framework pages as they become relevant>
  analysis/
    <synthesis pages, created as gaps/contradictions are found>
```

Not every subfolder needs content at initial build time (e.g. `concepts/`
and `analysis/` may start empty or near-empty) — the schema and structure
exist so pages have an obvious home as they're written.

## Schema (`wiki/CLAUDE.md`)

The schema file is the wiki's own instructions for whoever (human or AI)
maintains it. It must specify:

### Conventions
- **Wikilinks:** `[[page-name]]`, resolved to `<category>/<page-name>.md`
  by filename (extension omitted in the link, category inferred from
  where the target file lives). A link to a page that doesn't exist yet
  is written the same way — it marks a page to be filled in later, not an
  error.
- **Frontmatter:** every page opens with:
  ```yaml
  ---
  title: <display title>
  category: source | entity | concept | analysis
  tags: [<free-form tags>]
  created: YYYY-MM-DD
  updated: YYYY-MM-DD
  status: draft | current | stale
  ---
  ```
- **Backlinks:** each page ends with a `## Backlinks` section listing
  pages that link to it. Maintained by whoever edits the linking page
  (add the backlink at the same time as the forward link).
- **Citations:** claims in entity/concept/analysis pages cite the source
  page that supports them, using the wikilink form, e.g. "Meridian
  operates 14 stores ([[client-brief]])."

### Page templates

**Source page** (`sources/<slug>.md`):
```
---
title:
category: source
tags: [brief | checklist | research, ...]
created:
updated:
status:
---
# <Source title>

**Origin:** <internal doc path, or external URL + retrieval date>

## Key facts
- <extracted fact> → touches [[entity-or-concept]]

## Questions raised
- <question> → see [[questions]]

## Backlinks
```

**Entity page** (`entities/<slug>.md`):
```
---
title:
category: entity
tags: [organization | person | market, ...]
created:
updated:
status:
---
# <Entity name>

## What we know
- <fact> ([[source-page]])

## Open questions
- <question> → see [[questions]]

## Backlinks
```

**Concept page** (`concepts/<slug>.md`):
```
---
title:
category: concept
tags: []
created:
updated:
status:
---
# <Concept name>

## Definition

## Why it matters here
<relevance to Meridian's situation, linking entities>

## Backlinks
```

**Analysis page** (`analysis/<slug>.md`):
```
---
title:
category: analysis
tags: []
created:
updated:
status:
---
# <Synthesis question this page answers>

## Evidence
- <point, citing source/entity pages>

## Conclusion / gap identified

## Backlinks
```

**`questions.md`** (single file, not a category folder):
```
# Interview Questions

Grouped by topic. Each question tracks status and provenance.

## <Topic, e.g. Expansion Strategy>

- [ ] **Open** — <question text> — raised by [[source-or-entity-page]]
- [x] **Answered** (2026-MM-DD) — <question text> — Answer: <text>
```

Topic groups anticipated at initial build: Business Model & Growth, Data
& Analytics, Expansion Strategy, Customer & Loyalty, Operations & Labor.
Groups can be added as new topics emerge.

### Workflows

**Ingestion** (adding or updating a source):
1. Read the source.
2. Create or update its page under `sources/`.
3. Update every `entities/` or `concepts/` page the source touches —
   add facts with citations, create the page if it doesn't exist yet.
4. Add or update relevant entries in `questions.md`.
5. Append an entry to `log.md`: date, source, pages touched.
6. Refresh `index.md` if any page was added.

**Query** (answering a question using the wiki):
1. Search `index.md` and relevant category pages before doing new
   research.
2. Synthesize an answer with citations to wiki pages.
3. If the synthesis produces a durable insight, optionally file it as a
   new `analysis/` page (and log it).

**Linting** (periodic health check — run before the interview and before
each subsequent workshop):
- Orphan pages (no incoming links).
- Broken wikilinks (link target doesn't exist and isn't clearly a
  placeholder for planned future content).
- Contradictions between pages (same fact stated two different ways).
- Stale entity pages (not touched by any source across a full workshop
  cycle) — flag for review, not automatic deletion.
- Questions marked answered without a linked resolution note.

### NDA Boundary

Stated explicitly and prominently in `wiki/CLAUDE.md`:

> This wiki contains only public-data-derived content: the client brief,
> the data handling checklist, and public research. It never contains
> the POS/loyalty/labor/store-attribute extract, in raw or summarized
> form, per the brief's NDA terms (see
> [[client-brief]] and [[data-handling-checklist]]).
>
> A future `aggregates/` category is reserved for numbers a human has
> explicitly pre-cleared as AI-tool-safe (e.g. store-level weekly sales
> totals, per the checklist). It does not exist yet and must not be
> created by inferring what "should" be safe — only by a human
> designating a specific cleared figure.

## Initial Build Scope

This spec covers building and seeding the wiki once, as follows:

1. **Scaffolding:** create `wiki/CLAUDE.md`, `wiki/index.md` (empty
   catalog with headers per category), `wiki/log.md` (empty log with
   header).
2. **Seed from existing repo docs:**
   - `sources/client-brief.md` and `sources/data-handling-checklist.md`,
     summarizing each per the source template.
   - `entities/meridian-markets.md` and `entities/dana-okafor.md`, built
     from facts in the brief.
   - `questions.md` seeded from two places: the checklist's "Open
     Questions for Dana" section (carried over, not duplicated — link
     back rather than re-deriving), and any additional gaps the brief
     itself raises (e.g. specifics of the POS migration, what "improved"
     means, Pasadena site details).
3. **One round of public research:** Meridian Markets, the named/implied
   competitors (national chains that vacated LA/OC/Ventura
   neighborhoods), and the specialty grocery/prepared-foods market in
   that region. Each finding becomes a `sources/` page with an external
   URL citation; relevant facts flow into `entities/` (new competitor or
   market pages) and `questions.md`.
4. **`index.md` and `log.md`** populated to reflect everything created
   in steps 2–3.

`concepts/` and `analysis/` pages are created opportunistically during
this build if the research naturally surfaces something worth a page
(e.g. a market concept, or a synthesis contradiction) — not force-filled
if nothing arises yet.

## Success Criteria

- Every page in `wiki/` follows its category's template (frontmatter +
  required sections present).
- Every wikilink in a completed page either resolves to an existing page
  or is clearly a forward-reference to a page the schema anticipates
  (e.g. a competitor not yet researched).
- `index.md` lists every page that exists, with a one-line summary.
- `questions.md` contains no unsourced questions — every entry links back
  to the source/entity page that raised it.
- No extract content appears anywhere in `wiki/`.
- `log.md` has one entry per ingestion action taken during the initial
  build.

## Follow-Ups (explicitly out of scope for the initial build)

- Populating `aggregates/` once a human clears specific figures.
- Additional research rounds after the interview or before later
  workshops (same ingestion workflow, run again).
- Any tooling beyond plain markdown (Obsidian, search indexing) — revisit
  only if the wiki's size makes plain-file navigation impractical.
