# Wiki Schema — Meridian Research Wiki

This file governs how this wiki is built and maintained. Read it before
adding or editing any page.

## Purpose

Give the student team shared, grounded understanding of Meridian Markets
and a running, organized set of interview questions — both derived from
the same underlying, cited knowledge base.

## NDA Boundary

This wiki contains only public-data-derived content: the client brief,
the data handling checklist, and public research. It never contains the
POS/loyalty/labor/store-attribute extract, in raw or summarized form, per
the brief's NDA terms (see [[client-brief]] and [[data-handling-checklist]]).

A future `aggregates/` category is reserved for numbers a human has
explicitly pre-cleared as AI-tool-safe (e.g. store-level weekly sales
totals, per the checklist). It does not exist yet and must not be created
by inferring what "should" be safe — only by a human designating a
specific cleared figure.

## Conventions

- **Wikilinks:** `[[page-name]]`, resolved to `<category>/<page-name>.md`
  by filename. A link to a page that doesn't exist yet is written the
  same way — it marks a page to be filled in later, not an error.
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
  pages that link to it. Add the backlink at the same time as the
  forward link. `## Backlinks` sections list only incoming links from
  other `sources/`, `entities/`, `concepts/`, and `analysis/` content
  pages — they never include `index.md`, `questions.md`, `log.md`, or
  `CLAUDE.md` itself, even when a page links out to `[[questions]]` or
  similar.
- **Citations:** claims on entity/concept/analysis pages cite the source
  page that supports them, using the wikilink form, e.g. "Meridian
  operates 14 stores ([[client-brief]])."

## Page Templates

### Source page (`sources/<slug>.md`)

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

### Entity page (`entities/<slug>.md`)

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

### Concept page (`concepts/<slug>.md`)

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

### Analysis page (`analysis/<slug>.md`)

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

### `questions.md` (single file, not a folder)

```
- [ ] **Open** — <question text> — raised by [[source-or-entity-page]]
- [x] **Answered** (YYYY-MM-DD) — <question text> — Answer: <text>
```

## Workflows

**Ingestion** (adding or updating a source):
1. Read the source.
2. Create or update its page under `sources/`.
3. Update every `entities/` or `concepts/` page the source touches — add
   facts with citations, create the page if it doesn't exist yet.
4. Add or update relevant entries in `questions.md`.
5. Append an entry to `log.md`: date, source, pages touched.
6. Refresh `index.md` if any page was added.

**Query** (answering a question using the wiki):
1. Search `index.md` and relevant category pages before doing new
   research.
2. Synthesize an answer with citations to wiki pages.
3. If the synthesis produces a durable insight, optionally file it as a
   new `analysis/` page (and log it).

**Linting** (run before the interview and before each subsequent
workshop):
- Orphan pages (no incoming links).
- Broken wikilinks (target doesn't exist and isn't a clear forward
  reference to planned content).
- Contradictions between pages.
- Stale entity pages (untouched across a full workshop cycle) — flag for
  review, don't auto-delete.
- Questions marked answered without a linked resolution note.
