# Meridian Research Wiki Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build and seed `wiki/` — a persistent, interlinked markdown knowledge base preparing the student team for the Meridian stakeholder interview, per the Karpathy LLM-wiki pattern.

**Architecture:** Three layers — immutable raw sources (`raw/`, `docs/`, cited external URLs), the wiki itself (`wiki/sources`, `wiki/entities`, `wiki/concepts`, `wiki/analysis`, plus `wiki/index.md` and `wiki/log.md`), and a schema (`wiki/CLAUDE.md`) that disciplines page templates and update workflows.

**Tech Stack:** Plain markdown files only. No scripts, no search index, no external tooling.

**Spec:** `docs/superpowers/specs/2026-09-11-meridian-research-wiki-design.md`

## Global Constraints

- **NDA boundary:** the wiki never contains the POS/loyalty/labor/store-attribute extract, raw or summarized — public-data-only (client brief, checklist, public research). No `aggregates/` category is created in this plan.
- **Wikilink syntax:** `[[page-name]]`, resolved to `<category>/<page-name>.md` by filename; a link to a not-yet-created page is a valid forward reference, not an error.
- **Frontmatter on every page:** `title`, `category`, `tags`, `created`, `updated`, `status` (`draft | current | stale`).
- **No tooling beyond markdown files** — no Obsidian config, no embeddings, no automation scripts.
- **Citations:** every claim on an entity/concept/analysis page cites the source page that supports it, via wikilink.
- Dates used below are `2026-09-11` (today); update `created`/`updated` frontmatter to the actual date if executed later.

---

### Task 1: Scaffold the wiki — schema, index, log, questions skeleton

**Files:**
- Create: `wiki/CLAUDE.md`
- Create: `wiki/index.md`
- Create: `wiki/log.md`
- Create: `wiki/questions.md`

**Interfaces:**
- Produces: the schema and skeleton files every later task edits. `wiki/questions.md` exposes five topic headers (`Business Model & Growth`, `Data & Analytics`, `Expansion Strategy`, `Customer & Loyalty`, `Operations & Labor`) that Task 3 fills with entries.

- [ ] **Step 1: Create `wiki/CLAUDE.md`**

```markdown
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
  forward link.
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
```

- [ ] **Step 2: Create `wiki/index.md`**

```markdown
# Wiki Index

Catalog of every wiki page, grouped by category, with a one-line summary.
Updated every time a page is added.

## Sources

## Entities

## Concepts

## Analysis
```

- [ ] **Step 3: Create `wiki/log.md`**

```markdown
# Wiki Change Log

One entry per ingestion action, newest at the top.

Format: `## YYYY-MM-DD — <source>` followed by a `Pages touched:` list.
```

- [ ] **Step 4: Create `wiki/questions.md`**

```markdown
# Interview Questions

Grouped by topic. Each question tracks status and provenance.

## Business Model & Growth

## Data & Analytics

## Expansion Strategy

## Customer & Loyalty

## Operations & Labor
```

- [ ] **Step 5: Verify — what done looks like**

Done = all four files exist, `wiki/CLAUDE.md` contains the NDA Boundary
paragraph verbatim and all four page templates, `index.md` has the four
category headers, `questions.md` has the five topic headers.

Run to check:
```bash
ls wiki/CLAUDE.md wiki/index.md wiki/log.md wiki/questions.md
grep -c "^## " wiki/index.md      # expect 4
grep -c "^## " wiki/questions.md  # expect 5
grep -q "NDA Boundary" wiki/CLAUDE.md && echo "NDA section present"
```
Expected output: all four files listed with no error, counts 4 and 5,
"NDA section present" printed.

- [ ] **Step 6: Commit**

```bash
git add wiki/CLAUDE.md wiki/index.md wiki/log.md wiki/questions.md
git commit -m "wiki: scaffold schema, index, log, and questions skeleton"
```

---

### Task 2: Ingest the client brief — source page + Meridian and Dana entity pages

**Files:**
- Create: `wiki/sources/client-brief.md`
- Create: `wiki/entities/meridian-markets.md`
- Create: `wiki/entities/dana-okafor.md`
- Modify: `wiki/index.md`
- Modify: `wiki/log.md`

**Interfaces:**
- Consumes: `wiki/CLAUDE.md` templates from Task 1.
- Produces: `[[meridian-markets]]` and `[[dana-okafor]]` entity pages that
  Task 3's research and Task 4's competitor/market research link against.

Note: both new pages below link to `[[data-handling-checklist]]`, which
doesn't exist until Task 3. This is an intentional forward reference per
the wikilink convention — not a bug to fix in this task.

- [ ] **Step 1: Create `wiki/sources/client-brief.md`**

```markdown
---
title: Client Brief — Meridian Markets
category: source
tags: [brief]
created: 2026-09-11
updated: 2026-09-11
status: current
---
# Client Brief — Meridian Markets

**Origin:** raw/client-brief.md (internal, from Dana Okafor, VP of
Operations, Meridian Markets, August 2026)

## Key facts
- Meridian Markets is a specialty grocery chain with 14 stores across Los
  Angeles, Orange, and Ventura counties → touches [[meridian-markets]]
- Revenue is roughly $78M/year; ~620 employees → touches [[meridian-markets]]
- Competes on prepared foods, local sourcing, and a smaller footprint
  than national chains → touches [[meridian-markets]]
- Grew from 6 to 14 stores in 5 years, mostly by taking over leases from
  chains that pulled out of neighborhoods Meridian saw as underserved →
  touches [[meridian-markets]]
- Needs a dashboard showing sales performance by store and by category,
  to inform the next store location decision → touches [[meridian-markets]]
- Pasadena is the presumed next site; leadership wants data to confirm
  before committing → touches [[meridian-markets]]
- Growth has been uneven across stores; decisions have historically been
  made "on instinct and a spreadsheet" → touches [[meridian-markets]]
- Has a loyalty program with ~40,000 members, largely unanalyzed to date
  → touches [[meridian-markets]]
- Success = increased revenue, reduced operating costs, improved
  customer experience, via better store/category visibility → touches
  [[meridian-markets]]
- Data available: ~3 years of POS transactions, loyalty membership/
  purchase history (~40k members), labor scheduling/hours, store
  attributes (sqft, opening date, lease terms) → touches
  [[meridian-markets]]
- Migrated to a new POS system in spring 2026, described as an
  improvement → touches [[meridian-markets]]
- Data extract available from Marcus (IT) once the NDA is signed
- NDA terms: customer records and employee data (loyalty data, labor
  schedules, any excerpts) may never go into any AI tool; sales totals by
  store/week and store attributes are fine for AI-tool use → touches
  [[data-handling-checklist]]
- Timeline: ~8 weeks total; a preliminary version is wanted for a board
  meeting in 3 weeks → touches [[meridian-markets]]
- Dana Okafor is VP of Operations; primary contact; travels Tuesdays/
  Wednesdays, slow to reply; her assistant can schedule but not answer
  analytics questions → touches [[dana-okafor]]

## Questions raised
- What specifically made the new POS system "an improvement," and are
  there gaps/limitations it still has? → see [[questions]]
- What's the existing informal case for Pasadena as the next site,
  beyond it being "the obvious next step"? → see [[questions]]
- What does "on instinct and a spreadsheet" mean concretely — what's the
  current decision process being replaced? → see [[questions]]
- What would Dana consider a successful outcome for the loyalty data
  specifically, given it's "never really been used"? → see [[questions]]
- What does the board expect to see in 3 weeks, and how "preliminary" is
  acceptable? → see [[questions]]
- Which named competitors/chains vacated the neighborhoods Meridian
  expanded into? → see [[questions]]

## Backlinks
- [[meridian-markets]]
- [[dana-okafor]]
```

- [ ] **Step 2: Create `wiki/entities/meridian-markets.md`**

```markdown
---
title: Meridian Markets
category: entity
tags: [organization]
created: 2026-09-11
updated: 2026-09-11
status: current
---
# Meridian Markets

## What we know
- Specialty grocery chain with 14 stores across Los Angeles, Orange, and
  Ventura counties ([[client-brief]])
- ~$78M annual revenue, ~620 employees ([[client-brief]])
- Competitive positioning: prepared foods, local sourcing, smaller
  footprint than national chains ([[client-brief]])
- Grew from 6 to 14 stores over 5 years, largely by taking over leases
  vacated by national chains in neighborhoods considered underserved
  ([[client-brief]])
- Growth has been uneven store-to-store ([[client-brief]])
- Runs a loyalty program with ~40,000 members, purchase history largely
  unanalyzed ([[client-brief]])
- Migrated to a new POS system in spring 2026 ([[client-brief]])
- Data on hand: ~3 years POS transactions, loyalty data, labor
  scheduling/hours, store attributes (sqft, opening date, lease terms)
  ([[client-brief]])
- Current goal: a dashboard for sales performance by store/category to
  guide the next location decision, with Pasadena as the presumed next
  site ([[client-brief]])
- Strategic goals: increase revenue, reduce operating costs, improve
  customer experience ([[client-brief]])
- Bound by an NDA restricting customer/employee data from AI tools;
  sales totals by store/week and store attributes are exempt
  ([[data-handling-checklist]])

## Open questions
- What specifically made the new POS system "an improvement"? → see
  [[questions]]
- What's the existing informal case for Pasadena as the next site? → see
  [[questions]]
- What decision process is the dashboard meant to replace, concretely?
  → see [[questions]]
- Which named competitors vacated the neighborhoods Meridian expanded
  into? → see [[questions]]

## Backlinks
- [[client-brief]]
- [[data-handling-checklist]]
```

- [ ] **Step 3: Create `wiki/entities/dana-okafor.md`**

```markdown
---
title: Dana Okafor
category: entity
tags: [person]
created: 2026-09-11
updated: 2026-09-11
status: current
---
# Dana Okafor

## What we know
- VP of Operations, Meridian Markets ([[client-brief]])
- Primary point of contact for this engagement; wrote the client brief
  in August 2026 ([[client-brief]])
- Travels Tuesdays and Wednesdays; describes herself as slow to reply,
  asks that silence not be read as a problem ([[client-brief]])
- Her assistant can schedule meetings but cannot answer analytics
  questions ([[client-brief]])
- Wants something to show the board at their meeting in 3 weeks, even if
  preliminary ([[client-brief]])
- Directed the team to Marcus (IT) for the data extract, contingent on
  the NDA being signed ([[client-brief]])

## Open questions
- What does the board meeting in 3 weeks expect to see, concretely? →
  see [[questions]]
- Who (besides Dana and her assistant) can approve gray-area data
  questions while she's traveling? → see [[questions]]

## Backlinks
- [[client-brief]]
```

- [ ] **Step 4: Update `wiki/index.md`**

Add under `## Sources`:
```markdown
- [[client-brief]] — Dana Okafor's engagement brief: business context, data inventory, NDA terms, timeline.
```

Add under `## Entities`:
```markdown
- [[meridian-markets]] — the client: 14-store specialty grocery chain, LA/OC/Ventura counties.
- [[dana-okafor]] — VP of Operations, primary contact for this engagement.
```

- [ ] **Step 5: Update `wiki/log.md`**

Add at the top (below the header):
```markdown
## 2026-09-11 — client-brief

Pages touched: sources/client-brief.md (new), entities/meridian-markets.md (new), entities/dana-okafor.md (new), index.md
```

- [ ] **Step 6: Verify — what done looks like**

Done = the three new pages exist with correct frontmatter and all
required template sections, `index.md` lists all three, `log.md` has one
new entry.

Run to check:
```bash
ls wiki/sources/client-brief.md wiki/entities/meridian-markets.md wiki/entities/dana-okafor.md
for f in wiki/sources/client-brief.md wiki/entities/meridian-markets.md wiki/entities/dana-okafor.md; do
  grep -q "^## Backlinks" "$f" && echo "$f: OK"
done
grep -c "meridian-markets\|dana-okafor\|client-brief" wiki/index.md   # expect >= 3
grep -q "client-brief" wiki/log.md && echo "log entry present"
```
Expected: three "OK" lines, count >= 3, "log entry present" printed.

- [ ] **Step 7: Commit**

```bash
git add wiki/sources/client-brief.md wiki/entities/meridian-markets.md wiki/entities/dana-okafor.md wiki/index.md wiki/log.md
git commit -m "wiki: ingest client brief, seed Meridian and Dana entity pages"
```

---

### Task 3: Ingest the data handling checklist + populate the questions list

**Files:**
- Create: `wiki/sources/data-handling-checklist.md`
- Modify: `wiki/questions.md`
- Modify: `wiki/index.md`
- Modify: `wiki/log.md`

**Interfaces:**
- Consumes: `[[meridian-markets]]`, `[[dana-okafor]]`, `[[client-brief]]` from Task 2 (resolves the forward references those pages made to `[[data-handling-checklist]]`).
- Produces: a fully populated `questions.md` with 13 entries across all 5 topic groups, which Task 4's research links new questions into.

- [ ] **Step 1: Create `wiki/sources/data-handling-checklist.md`**

```markdown
---
title: Data Handling Checklist
category: source
tags: [checklist]
created: 2026-09-11
updated: 2026-09-11
status: current
---
# Data Handling Checklist

**Origin:** docs/data-handling-checklist.md (internal, derived from
[[client-brief]]'s NDA terms)

## Key facts
- Non-negotiable rule: customer records and employee data (loyalty data,
  labor schedules, any excerpts) never go into any AI tool; sales totals
  by store/week and store attributes are exempt → touches
  [[meridian-markets]]
- Extract must be requested from Marcus (IT), only after the NDA is
  signed by all student team members
- Extract should be checked on receipt against exactly four data types:
  POS transactions, loyalty membership/purchase history, labor
  scheduling/hours, store attributes
- Loyalty and labor data must be stored in an access-restricted
  location, separate from AI-tool-safe data
- Gray-area AI-tool-use questions must get written confirmation from
  Dana before use, not be decided by the team
- All deliverables (including the 3-week preliminary board version) must
  be reviewed against the allowed-data list before sharing
- Loyalty/labor data must be deleted at project close (~8 weeks)
- Checklist includes 7 open questions for Dana, not yet answered (see
  [[questions]])

## Questions raised
- (See the checklist's "Open Questions for Dana" section — carried into
  [[questions]] directly rather than restated here.)

## Backlinks
- [[meridian-markets]]
```

- [ ] **Step 2: Replace `wiki/questions.md` contents**

```markdown
# Interview Questions

Grouped by topic. Each question tracks status and provenance.

## Business Model & Growth

- [ ] **Open** — What does "on instinct and a spreadsheet" mean concretely — what's the current decision process being replaced? — raised by [[client-brief]]
- [ ] **Open** — What does the board meeting in 3 weeks expect to see, and how "preliminary" is acceptable? — raised by [[client-brief]]
- [ ] **Open** — For the 3-week preliminary board deck: is there any AI-tool-safe data (e.g. store-level sales) that Dana would still consider too sensitive for board-level circulation, such as underperforming store results? — raised by [[data-handling-checklist]]
- [ ] **Open** — If a gray-area AI-tool question comes up while Dana is traveling and slow to reply, is anyone else authorized to give a quick go/no-go on data-scope questions? — raised by [[data-handling-checklist]], [[dana-okafor]]

## Data & Analytics

- [ ] **Open** — What specifically made the new POS system "an improvement," and are there gaps/limitations it still has? — raised by [[client-brief]]
- [ ] **Open** — Will the loyalty and labor extracts include direct identifiers (names, emails, employee IDs), or will they be pre-anonymized/pseudonymized by IT before handoff? — raised by [[data-handling-checklist]]
- [ ] **Open** — Beyond the four listed data types, is there anything else the team might request later (vendor contracts, supplier pricing, lease documents) that should be treated as restricted by default? — raised by [[data-handling-checklist]]
- [ ] **Open** — What are Meridian's expectations for data disposal at project end — is deletion-and-confirmation sufficient, or is there a formal retention/destruction requirement? — raised by [[data-handling-checklist]]

## Expansion Strategy

- [ ] **Open** — What's the existing informal case for Pasadena as the next site, beyond it being "the obvious next step"? — raised by [[client-brief]]
- [ ] **Open** — Which named competitors/chains vacated the neighborhoods Meridian expanded into? — raised by [[client-brief]], [[meridian-markets]]

## Customer & Loyalty

- [ ] **Open** — What would Dana consider a successful outcome for the loyalty data specifically, given it's "never really been used"? — raised by [[client-brief]]
- [ ] **Open** — Does "customer records" cover de-identified loyalty data (an anonymous ID with purchase history but no name/email), or only data with direct identifiers? — raised by [[data-handling-checklist]]

## Operations & Labor

- [ ] **Open** — Is there any condition under which aggregated labor data (e.g. store-level average scheduled hours per week) would be approved for AI-tool use, or is labor data off-limits to AI tools in all forms, no exceptions? — raised by [[data-handling-checklist]]
```

- [ ] **Step 3: Update `wiki/index.md`**

Add under `## Sources`:
```markdown
- [[data-handling-checklist]] — governs data receipt, storage, AI-tool use, and disposal for the engagement.
```

- [ ] **Step 4: Update `wiki/log.md`**

Add at the top (below the header):
```markdown
## 2026-09-11 — data-handling-checklist

Pages touched: sources/data-handling-checklist.md (new), questions.md (13 entries added across 5 topics), index.md
```

- [ ] **Step 5: Verify — what done looks like**

Done = `data-handling-checklist.md` exists with all template sections,
`questions.md` has 13 entries across the 5 existing topic headers, every
entry cites a real page (no dangling "raised by" targets other than
pages that now exist), `index.md` lists the checklist source.

Run to check:
```bash
grep -c "^- \[ \] \*\*Open\*\*" wiki/questions.md   # expect 13
grep -c "^## " wiki/questions.md                     # expect 5 (unchanged)
grep -o "\[\[[a-z-]*\]\]" wiki/questions.md | sort -u
# manually confirm every name printed above matches an existing file under wiki/sources/ or wiki/entities/
grep -q "data-handling-checklist" wiki/index.md && echo "index updated"
```
Expected: 13, 5, a short list of link targets that all resolve to
`client-brief`, `data-handling-checklist`, `dana-okafor`, or
`meridian-markets`, and "index updated" printed.

- [ ] **Step 6: Commit**

```bash
git add wiki/sources/data-handling-checklist.md wiki/questions.md wiki/index.md wiki/log.md
git commit -m "wiki: ingest data handling checklist, populate interview questions"
```

---

### Task 4: Public research round — Meridian, competitors, and the regional market

**Files:**
- Create: `wiki/sources/<slug>.md` for each research finding (exact filenames determined during execution — see Step 1 caution)
- Create/modify: `wiki/entities/<slug>.md` for each new competitor/market entity surfaced
- Modify: `wiki/questions.md`
- Modify: `wiki/index.md`
- Modify: `wiki/log.md`

**Interfaces:**
- Consumes: `[[meridian-markets]]` from Task 2 as the anchor entity competitor/market pages link back to.
- Produces: new `entities/` pages (competitors, region/market) that a later `analysis/` page (Task 5, optional) may synthesize against.

This task is intentionally open-ended in exact source list (per your
choice), with a target of 5–10 new `sources/` pages. Follow this process:

- [ ] **Step 1: Search for Meridian Markets itself, and record the outcome honestly**

Search (e.g., web search) for `"Meridian Markets" grocery California`
and close variants. **Caution:** this is very plausibly a fictional
company created for this course exercise — if search returns nothing
relevant, do not fabricate a company history. Instead, create one source
page recording that outcome as a fact in its own right:

```markdown
---
title: Public Search — Meridian Markets
category: source
tags: [research]
created: 2026-09-11
updated: 2026-09-11
status: current
---
# Public Search — Meridian Markets

**Origin:** web search, retrieved 2026-09-11

## Key facts
- No public web presence found for a specialty grocery chain named
  "Meridian Markets" operating in Los Angeles/Orange/Ventura counties as
  of this search → touches [[meridian-markets]]
- Treated as a course exercise entity for this engagement; research
  below substitutes real, comparable competitors and market context

## Questions raised
- (none)

## Backlinks
- [[meridian-markets]]
```
(If search *does* turn up a real, matching company, replace this page's
content with the actual findings and citations instead.)

- [ ] **Step 2: Research 2+ real specialty grocery chains that exited LA/Orange/Ventura neighborhoods**

The brief states Meridian grew "mostly by taking over leases from chains
that pulled out of neighborhoods we thought were underserved" — search
for real, documented cases (e.g., chains that closed Southern California
locations in the past decade — search terms like `grocery chain closed
stores Los Angeles Orange County Ventura` or `specialty grocery exit
Southern California`). For each verified finding, create a
`wiki/sources/<slug>.md` page with the external URL and retrieval date,
and create or update a matching `wiki/entities/<competitor-slug>.md`
page (entity template) with what was learned, citing the source page.
Add any new open question this raises to the matching topic in
`wiki/questions.md` (most likely "Expansion Strategy").

- [ ] **Step 3: Research the specialty grocery / prepared-foods market in LA/OC/Ventura counties**

Search for market context — competitive landscape, consumer trends
toward prepared foods and local sourcing, and any available data on
underserved grocery neighborhoods in these counties (search terms like
`specialty grocery market Los Angeles Orange Ventura county` or
`prepared foods grocery trend Southern California`). Create one or more
`wiki/sources/<slug>.md` pages for what you find, and create a single
`wiki/entities/la-oc-ventura-grocery-market.md` entity page (entity
template) summarizing the region's market conditions relevant to
Meridian's expansion decision, citing the source pages. Add any new open
questions to `wiki/questions.md` (most likely "Expansion Strategy" or
"Business Model & Growth").

- [ ] **Step 4: Stop condition and page count check**

Stop once at least 5 `wiki/sources/` pages exist from this task (Step 1's
page counts toward this) and both Step 2 and Step 3 have produced at
least one entity page each. Do not exceed 10 source pages without a
reason — if research is still turning up clearly relevant material past
10, that's fine to include, but don't pad with marginal sources to hit a
number.

- [ ] **Step 5: Update `wiki/index.md`**

Add a line under `## Sources` for every new source page, and under
`## Entities` for every new entity page, matching the one-line-summary
format already used.

- [ ] **Step 6: Update `wiki/log.md`**

Add one entry at the top per ingestion batch from this task (can be one
entry covering all of Task 4, or one per source — either is fine, just
list every page touched).

- [ ] **Step 7: Verify — what done looks like**

Done = at least 5 new `wiki/sources/` pages with real external URL
citations (or the honest "not found" page from Step 1), at least 2 new
or updated `wiki/entities/` pages beyond Meridian/Dana, every new page
has a `## Backlinks` section, `index.md` and `log.md` reflect every new
page, and no page in `wiki/` contains anything resembling extract data
(transaction-level, loyalty-member-level, or labor-schedule-level
detail) — only public research and the two internal docs already
ingested.

Run to check:
```bash
ls wiki/sources/ | wc -l              # expect >= 7 (2 from Task 2/3 + >=5 from Task 4)
ls wiki/entities/ | wc -l             # expect >= 4 (2 from Task 2 + >=2 from Task 4)
grep -rl "http" wiki/sources/ | wc -l # expect most new pages to have a URL citation
grep -q "meridian-markets\|dana-okafor" wiki/index.md && echo "index intact"
```
Expected: counts at or above the thresholds noted, "index intact"
printed. Manually skim each new source page to confirm no loyalty
member-level, labor-schedule-level, or raw transaction data appears
anywhere — this task should only ever have touched public web content.

- [ ] **Step 8: Commit**

```bash
git add wiki/sources/ wiki/entities/ wiki/questions.md wiki/index.md wiki/log.md
git commit -m "wiki: public research on Meridian, competitors, and regional market"
```

---

### Task 5: Final consistency pass

**Files:**
- Modify: `wiki/index.md` (if gaps found)
- Modify: any page with a broken link, missing backlink, or contradiction found

**Interfaces:**
- Consumes: every page produced by Tasks 1–4.
- Produces: a wiki that satisfies the spec's "Success Criteria" section in full.

- [ ] **Step 1: Run the lint checklist from `wiki/CLAUDE.md` by hand**

Check, across every file in `wiki/`:
- Every wikilink target (`[[name]]`) resolves to an existing file under
  `wiki/sources/`, `wiki/entities/`, `wiki/concepts/`, or `wiki/analysis/`,
  or to `wiki/questions.md` itself.
- Every page has a non-empty `## Backlinks` section listing at least one
  real incoming link (orphan check).
- No two pages state the same fact in contradictory ways.
- Every entry in `questions.md` cites at least one real page.

```bash
grep -roh "\[\[[a-z0-9-]*\]\]" wiki/ | sort -u | sed 's/\[\[//;s/\]\]//' > /tmp/wiki-link-targets.txt
while read -r name; do
  [ "$name" = "questions" ] && continue
  found=$(find wiki/sources wiki/entities wiki/concepts wiki/analysis -name "${name}.md" 2>/dev/null)
  [ -z "$found" ] && echo "BROKEN LINK: $name"
done < /tmp/wiki-link-targets.txt
echo "done checking"
```
Expected: no "BROKEN LINK" lines printed (or only ones you can justify as
deliberate forward references you intend to fill later — if so, note
them, don't silently leave them).

- [ ] **Step 2: Confirm `index.md` completeness**

```bash
find wiki/sources wiki/entities wiki/concepts wiki/analysis -name "*.md" | wc -l
grep -c "^\- \[\[" wiki/index.md
```
Expected: the two counts match (every page on disk has a line in
`index.md`). If they don't, add the missing lines.

- [ ] **Step 3: Confirm `log.md` has one entry per ingestion action**

Manually confirm `log.md` has a dated entry for each of: client-brief,
data-handling-checklist, and the Task 4 research batch(es). Add any
missing entry.

- [ ] **Step 4: Commit**

```bash
git add wiki/
git commit -m "wiki: final consistency pass — links, index, log"
```
