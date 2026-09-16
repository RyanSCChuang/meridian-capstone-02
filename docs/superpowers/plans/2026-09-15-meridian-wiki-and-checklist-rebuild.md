# Meridian Wiki & Checklist Rebuild Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Delete the existing `wiki/` directory and `docs/data-handling-checklist.md`, then rebuild both from scratch — a data handling checklist derived from `raw/client-brief.md`, and a research wiki (schema + seeded content) following the Karpathy LLM-wiki pattern.

**Architecture:** Three-layer wiki (raw sources → generated wiki pages → schema doc) per `wiki/CLAUDE.md`, plus one standalone governance doc (`docs/data-handling-checklist.md`) mirrored into the wiki as a source page. No app code, no automation scripts — every deliverable is a markdown file.

**Tech Stack:** Plain markdown files, git. `WebSearch`/`WebFetch` tools for the public-research tasks.

**Spec:** `docs/superpowers/specs/2026-09-15-meridian-wiki-and-checklist-redesign.md`

## Global Constraints

- Never include POS/loyalty/labor/store-attribute extract content, raw or summarized, anywhere in `wiki/` or the checklist.
- No tooling beyond markdown files — no scripts, no search index, no Obsidian config.
- Wikilinks: `[[page-name]]`, resolved to `<category>/<page-name>.md` by filename.
- Every wiki page frontmatter: `title`, `category`, `tags`, `created`, `updated`, `status` (exact keys, in that order).
- Every claim on an entity/concept/analysis page cites the source page that supports it, in wikilink form.
- The NDA boundary statement must appear prominently in `wiki/CLAUDE.md`.
- Deletion happens via `git rm`, not filesystem delete, so the prior content stays recoverable from git history.

---

### Task 1: Delete existing wiki and checklist content

**Files:**
- Delete: `wiki/` (entire directory, all files)
- Delete: `docs/data-handling-checklist.md`

**Interfaces:**
- Produces: a clean slate — no file under `wiki/` or at `docs/data-handling-checklist.md` exists after this task. Every later task creates new files only; none of them modify a file this task touches.

- [x] **Step 1: Remove the files via git**

```bash
git rm -r wiki
git rm docs/data-handling-checklist.md
```

- [x] **Step 2: Commit**

```bash
git commit -m "wiki: remove prior wiki and checklist for redesign rebuild

Per docs/superpowers/specs/2026-09-15-meridian-wiki-and-checklist-redesign.md.
Prior content remains recoverable at the parent commit."
```

**Done looks like:** no `wiki/` directory and no `docs/data-handling-checklist.md` in the working tree; the deletion is its own commit.

**How to check:**
```bash
git status                          # clean
ls wiki 2>&1                        # "No such file or directory"
ls docs/data-handling-checklist.md 2>&1   # "No such file or directory"
git log --oneline -1                # shows the removal commit
git show HEAD~1:wiki/CLAUDE.md | head -5  # prior content still recoverable
```

---

### Task 2: Scaffold the wiki schema

**Files:**
- Create: `wiki/CLAUDE.md`
- Create: `wiki/index.md`
- Create: `wiki/log.md`

**Interfaces:**
- Consumes: nothing (first content-creating task).
- Produces: the schema every later task must follow — page templates for `source`/`entity`/`concept`/`analysis`, the `questions.md` line format, and the ingestion/query/lint workflows. Later tasks reference `wiki/CLAUDE.md` by name but don't need to quote it.

- [x] **Step 1: Write `wiki/CLAUDE.md`**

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

- [x] **Step 2: Write `wiki/index.md`**

```markdown
# Wiki Index

Catalog of every wiki page, grouped by category, with a one-line summary.
Updated every time a page is added.

## Sources

## Entities

## Concepts

## Analysis
```

- [x] **Step 3: Write `wiki/log.md`**

```markdown
# Wiki Change Log

One entry per ingestion action, newest at the top.

Format: `## YYYY-MM-DD — <source>` followed by a `Pages touched:` list.
```

- [x] **Step 4: Commit**

```bash
git add wiki/CLAUDE.md wiki/index.md wiki/log.md
git commit -m "wiki: scaffold schema, index, and log"
```

**Done looks like:** `wiki/CLAUDE.md` contains the NDA boundary statement, all four page templates, the `questions.md` format, and the three workflows; `wiki/index.md` has the four category headers with no entries; `wiki/log.md` has the header with no entries.

**How to check:**
```bash
grep -c "^### " wiki/CLAUDE.md          # 5 (source/entity/concept/analysis page templates, plus questions.md)
grep -c "^## " wiki/index.md            # 4 (Sources/Entities/Concepts/Analysis)
grep "NDA Boundary" wiki/CLAUDE.md      # present
grep -c "^\[\[" wiki/index.md wiki/log.md  # 0 in each — no entries yet
```

---

### Task 3: Write the data handling checklist

**Files:**
- Create: `docs/data-handling-checklist.md`

**Interfaces:**
- Consumes: `raw/client-brief.md` (facts and NDA terms).
- Produces: the document Task 4's `wiki/sources/data-handling-checklist.md` summarizes, and the "Open Questions for Dana" list Task 4's `questions.md` seed draws from.

- [x] **Step 1: Write `docs/data-handling-checklist.md`**

```markdown
# Data Handling Checklist — Meridian Markets Capstone

Derived from the [client brief](../raw/client-brief.md) (Dana Okafor, August 2026)
and the NDA it references. This checklist governs how project data is
received, stored, analyzed, and disposed of across the engagement.

**Non-negotiable rule (per counsel, brief §"Terms of engagement"):**
Customer records and employee data — including the loyalty program data,
labor schedules, and any excerpts of either — never go into ChatGPT, Claude,
Copilot, or any other AI tool. Sales totals by store and week, and store
attributes, are fine to use with those tools.

---

## Student Team

### 1. Intake & NDA

- [ ] Confirm the NDA is signed by all student team members before
      requesting any data extract.
      *Why: the brief states the NDA "covers everything below" and IT will
      not release data without it.*
- [ ] Request the extract from Marcus (IT), not from Dana directly.
      *Why: Dana names Marcus as the data contact; she is traveling and slow
      to reply, so routing through the right person avoids delay.*
- [ ] On receipt, verify the extract contains only the four data types
      listed in the brief: POS transactions, loyalty membership/purchase
      history, labor scheduling/hours, and store attributes.
      *Why: catches over-collection early, before anything restricted is
      copied into a shared or less-controlled location.*
      Example: if the extract includes anything like employee names tied to
      payroll figures, that's outside scope — flag it, don't file it.

### 2. Storage & Access

- [ ] Store loyalty and labor data only in the location the team designates
      as restricted (e.g., a private, access-controlled folder or drive) —
      never in a general-purpose shared folder, email, or chat tool.
      *Why: these are the two categories under the strictest NDA
      restriction; limiting where they live limits accidental exposure.*
- [ ] Limit access to the restricted location to student team members only.
      *Why: the NDA's obligations are on the team, not on anyone they might
      casually share a link with (classmates, instructors not on the
      engagement, etc.).*
- [ ] Keep sales-total/store-attribute extracts (the AI-tool-safe data) in a
      separate, clearly labeled location from the restricted data.
      *Why: makes it obvious at a glance what's safe to paste into an AI
      tool and what isn't — reduces the chance of a mix-up.*

### 3. Analysis & AI-Tool Use

- [ ] Before pasting or uploading anything into Claude, ChatGPT, Copilot, or
      any other AI tool, confirm it falls only into the "allowed" category:
      aggregated sales totals by store/week, or store attributes.
      *Why: this is the brief's explicit, non-negotiable line.*
      Example: "Store 4 sold $212K in produce the week of 6/1" — OK.
      "Loyalty member #4821 bought produce 3x last week" — not OK, even
      as a one-off example in a prompt.
- [ ] Treat screenshots, copy-pasted excerpts, and summarized/paraphrased
      versions of loyalty or labor data as still restricted — not just raw
      exports.
      *Why: the brief says "any excerpts of them" are covered, not just
      full files.*
      Example: a screenshot of a loyalty purchase-history table, or a
      sentence like "our top 50 loyalty customers by spend are mostly from
      three stores," both count as customer data.
- [ ] Do not aggregate or transform labor scheduling data as a workaround to
      make it "anonymous enough" for an AI tool without asking first.
      *Why: labor data can indirectly identify individuals (e.g., a single
      scheduled shift) even after aggregation; this is a judgment call the
      team shouldn't make unilaterally.*
- [ ] If a case seems like a gray area (e.g., "is a store-level average
      hours-per-week figure OK?"), get written confirmation from Dana before
      using it in an AI tool — do not decide as a team.
      *Why: counsel's position is described as firm and non-negotiable; the
      cost of asking is low compared to the cost of a violation.*

### 4. Sharing & Board Prep

- [ ] Before every deliverable or deck (including the 3-week preliminary
      board version), review all included data/visuals against the allowed
      categories above.
      *Why: the board preview is described as "even if it's preliminary,"
      which makes it easy to rush and skip this check.*
- [ ] Confirm no loyalty- or labor-derived figures appear in anything meant
      for external or board-level circulation unless Dana has explicitly
      approved that specific figure for that audience.
      *Why: NDA obligations don't lapse for "preliminary" or internal-facing
      materials.*

### 5. Disposal

- [ ] At project close (end of the ~8-week engagement), delete all local and
      shared copies of loyalty and labor data, and confirm deletion with the
      team.
      *Why: standard NDA practice and good hygiene once the analysis this
      data supported is complete.*
- [ ] Retain only the AI-tool-safe data (sales totals, store attributes) or
      derived/aggregated outputs explicitly cleared for the final
      deliverable, if needed for the capstone writeup.

---

## Dana's Team / Meridian

- [ ] Execute the NDA and confirm its scope with the student team before any
      data request is made.
- [ ] Designate Marcus as the extract contact and confirm what the extract
      will and won't include (matching the four categories in the brief).
- [ ] Confirm in writing which data is authorized for AI-tool use (sales
      totals by store/week, store attributes) so the student team has a
      documented reference, not just the brief's prose.
- [ ] Be available to answer gray-area data questions from the student team
      in a timely way, given the 3-week board-preview deadline — even brief
      email confirmations are enough.
- [ ] Confirm expectations for data disposal at project end (e.g., any
      retention requirements beyond simple deletion).

---

## Open Questions for Dana

These aren't blockers to starting, but should go to Dana by email early
(given her limited availability) so answers are in hand before they become
urgent.

- [ ] Will the loyalty and labor extracts include direct identifiers (names,
      emails, employee IDs), or will they be pre-anonymized/pseudonymized
      by IT before handoff?
- [ ] Is there any condition under which aggregated labor data (e.g.,
      store-level average scheduled hours per week) would be approved for
      use in AI tools, or should the team treat labor data as fully
      off-limits to AI tools in all forms, no exceptions?
- [ ] Does "customer records" cover de-identified loyalty data (e.g., an
      anonymous loyalty ID with purchase history but no name/email), or only
      data that includes direct identifiers?
- [ ] Beyond the four listed data types, is there anything else the team
      might request later (vendor contracts, supplier pricing, lease
      documents) that should be treated as restricted by default?
- [ ] What are Meridian's expectations for data disposal at project
      end — is deletion-and-confirmation sufficient, or is there a formal
      retention/destruction requirement (e.g., a certificate of deletion)?
- [ ] For the 3-week preliminary board deck: is there any data that's
      technically AI-tool-safe (e.g., store-level sales) but that Dana would
      still consider too sensitive for board-level or external circulation
      at this stage (e.g., underperforming store results)?
- [ ] If a gray-area AI-tool question comes up while Dana is traveling and
      slow to reply, is there anyone else authorized to give a quick
      go/no-go (her assistant can schedule time but said they can't answer
      analytics questions — is that also true for data-scope questions)?

---

## Sign-Off

**Student team acknowledgment** — each member confirms they have read and
agree to follow the AI-tool and data handling rules above.

| Name | Initials | Date |
|------|----------|------|
|      |          |      |
|      |          |      |
|      |          |      |
|      |          |      |

**Meridian confirmation** — confirms the NDA is executed and the extract
scope matches the categories listed in this checklist.

| Name | Role | Signature | Date |
|------|------|-----------|------|
|      |      |           |      |
```

- [x] **Step 2: Commit**

```bash
git add docs/data-handling-checklist.md
git commit -m "docs: derive data handling checklist from client brief"
```

**Done looks like:** the checklist has all 5 phase sections under "Student Team," the "Dana's Team / Meridian" section, "Open Questions for Dana" (7 items), and both sign-off tables; every checklist item under phases 1–5 has an italicized `Why:` line.

**How to check:**
```bash
grep -c "^### [0-9]\." docs/data-handling-checklist.md   # 5 (the five phase sections)
grep -c "^      \*Why:" docs/data-handling-checklist.md  # 13 (12 of the 14 Student Team items have a Why line; the final Disposal item doesn't)
grep -c "^- \[ \]" docs/data-handling-checklist.md       # 26 (14 Student Team + 5 Dana's Team/Meridian + 7 Open Questions for Dana)
grep "Sign-Off" docs/data-handling-checklist.md          # present
```

---

### Task 4: Seed the wiki from the client brief and checklist

**Files:**
- Create: `wiki/sources/client-brief.md`
- Create: `wiki/sources/data-handling-checklist.md`
- Create: `wiki/entities/meridian-markets.md`
- Create: `wiki/entities/dana-okafor.md`
- Create: `wiki/questions.md`
- Modify: `wiki/index.md`
- Modify: `wiki/log.md`

**Interfaces:**
- Consumes: `raw/client-brief.md`, `docs/data-handling-checklist.md` (Task 3), the templates and `questions.md` format from `wiki/CLAUDE.md` (Task 2).
- Produces: `[[client-brief]]`, `[[data-handling-checklist]]`, `[[meridian-markets]]`, `[[dana-okafor]]` — wikilink targets Tasks 5 and 6 will link to and extend.

- [x] **Step 1: Write `wiki/sources/client-brief.md`**

```markdown
---
title: Client Brief — Meridian Markets
category: source
tags: [brief]
created: 2026-09-15
updated: 2026-09-15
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
- [[data-handling-checklist]]
```

- [x] **Step 2: Write `wiki/sources/data-handling-checklist.md`**

```markdown
---
title: Data Handling Checklist
category: source
tags: [checklist]
created: 2026-09-15
updated: 2026-09-15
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
- [[client-brief]]
```

- [x] **Step 3: Write `wiki/entities/meridian-markets.md`**

```markdown
---
title: Meridian Markets
category: entity
tags: [organization]
created: 2026-09-15
updated: 2026-09-15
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

- [x] **Step 4: Write `wiki/entities/dana-okafor.md`**

```markdown
---
title: Dana Okafor
category: entity
tags: [person]
created: 2026-09-15
updated: 2026-09-15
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

- [x] **Step 5: Write `wiki/questions.md`**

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

- [x] **Step 6: Update `wiki/index.md`**

Add under the relevant headers:

```markdown
## Sources

- [[client-brief]] — Dana Okafor's engagement brief: business context, data inventory, NDA terms, timeline.
- [[data-handling-checklist]] — governs data receipt, storage, AI-tool use, and disposal for the engagement.

## Entities

- [[meridian-markets]] — the client: 14-store specialty grocery chain, LA/OC/Ventura counties.
- [[dana-okafor]] — VP of Operations, primary contact for this engagement.
```

- [x] **Step 7: Update `wiki/log.md`**

Add at the top (below the header/format lines):

```markdown
## 2026-09-15 — client-brief

Pages touched: sources/client-brief.md (new), entities/meridian-markets.md (new), entities/dana-okafor.md (new), index.md

## 2026-09-15 — data-handling-checklist

Pages touched: sources/data-handling-checklist.md (new), questions.md (13 entries added across 5 topics), index.md
```

- [x] **Step 8: Commit**

```bash
git add wiki/sources/client-brief.md wiki/sources/data-handling-checklist.md \
        wiki/entities/meridian-markets.md wiki/entities/dana-okafor.md \
        wiki/questions.md wiki/index.md wiki/log.md
git commit -m "wiki: seed from client brief and data handling checklist"
```

**Done looks like:** 4 new pages under `sources/`/`entities/`, a fresh `questions.md` with 13 open questions across 5 topic groups, `index.md` listing all 4 pages, `log.md` with 2 new entries.

**How to check:**
```bash
grep -c "^\- \[ \] \*\*Open\*\*" wiki/questions.md   # 13
grep -c "^title:" wiki/sources/client-brief.md wiki/sources/data-handling-checklist.md \
  wiki/entities/meridian-markets.md wiki/entities/dana-okafor.md   # 1 each
grep "client-brief\|data-handling-checklist" wiki/index.md   # both present under Sources
grep "meridian-markets\|dana-okafor" wiki/index.md            # both present under Entities
```
For every `[[wikilink]]` in the 4 new pages, confirm the target file exists (skip `[[questions]]`, which resolves to `wiki/questions.md` itself):
```bash
grep -oh '\[\[[a-z-]*\]\]' wiki/sources/client-brief.md wiki/sources/data-handling-checklist.md \
  wiki/entities/meridian-markets.md wiki/entities/dana-okafor.md | sort -u
```
Every name printed should match a file under `wiki/sources/`, `wiki/entities/`, or be `[[questions]]`.

---

### Task 5: Public research — Meridian, Fresh & Easy, Haggen

**Files:**
- Create: `wiki/sources/public-search-meridian-markets.md`
- Create: `wiki/sources/fresh-and-easy-closure.md`
- Create: `wiki/sources/haggen-closure.md`
- Create: `wiki/entities/fresh-and-easy.md`
- Create: `wiki/entities/haggen.md`
- Create: `wiki/entities/la-oc-ventura-grocery-market.md`
- Modify: `wiki/entities/meridian-markets.md`
- Modify: `wiki/questions.md`
- Modify: `wiki/index.md`
- Modify: `wiki/log.md`

**Interfaces:**
- Consumes: `[[meridian-markets]]`, `[[client-brief]]` (Task 4).
- Produces: `[[fresh-and-easy]]`, `[[haggen]]`, `[[la-oc-ventura-grocery-market]]` — Task 6 extends `[[la-oc-ventura-grocery-market]]` and `[[meridian-markets]]` further.

This task requires live research — do not fabricate citations. Use `WebSearch` then `WebFetch` for each topic below, extract only facts the fetched page actually states, and cite the real URL in each source page's `**Origin:**` line.

- [x] **Step 1: Research and write `wiki/sources/public-search-meridian-markets.md`**

Search: `"Meridian Markets" specialty grocery Los Angeles Orange Ventura`. Goal: confirm whether a real, public specialty grocery chain matching this name/footprint (14 stores, LA/OC/Ventura) exists. Write a source page (using the source template from `wiki/CLAUDE.md`) whose `## Key facts` states what the search did and did not turn up, with the searched query and date in `**Origin:**`.

- [x] **Step 2: Research and write `wiki/sources/fresh-and-easy-closure.md`**

Search: `Fresh & Easy 2015 closure Southern California grocery stores`. Extract: how many stores closed, when, and geographic scope. Write the source page per template, citing the real article URL(s) found.

- [x] **Step 3: Research and write `wiki/sources/haggen-closure.md`**

Search: `Haggen Southern California 2015 bankruptcy rapid expansion Albertsons stores`. Extract: the scale and speed of Haggen's Southern California expansion, and what caused its 2015 collapse. Write the source page per template, citing the real article URL(s) found.

- [x] **Step 4: Write `wiki/entities/fresh-and-easy.md`**

Entity page per template, `## What we know` populated only from facts captured in Step 2's source page, each citing `([[fresh-and-easy-closure]])`.

- [x] **Step 5: Write `wiki/entities/haggen.md`**

Entity page per template, `## What we know` populated only from facts captured in Step 3's source page, each citing `([[haggen-closure]])`.

- [x] **Step 6: Write `wiki/entities/la-oc-ventura-grocery-market.md`**

Entity page per template, `category: entity`, `tags: [market]`. `## What we know` should note this is the regional market Meridian competes in, and any geographic-overlap facts surfaced by Steps 2–3 (e.g. whether Fresh & Easy or Haggen locations overlapped LA/OC/Ventura), citing the relevant source pages.

- [x] **Step 7: Update `wiki/entities/meridian-markets.md`**

Append to `## What we know`:
```markdown
- No public web presence found for a chain matching this name/footprint
  — likely a course-exercise entity rather than a real, searchable
  company ([[public-search-meridian-markets]])
- Its growth pattern (rapidly absorbing vacated leases) parallels
  Haggen's real 2015 Southern California expansion and collapse — a
  cautionary comparison, not a confirmed link
  ([[haggen-closure]])
```
(Adjust wording only if Steps 1–3's actual findings differ from this — the citations and the entities they point to must still resolve.) Update `updated:` in the frontmatter to `2026-09-15`. Add `[[public-search-meridian-markets]]`, `[[haggen-closure]]`, `[[fresh-and-easy-closure]]` to `## Backlinks` if the new facts cite them.

- [x] **Step 8: Update `wiki/questions.md`**

Add under `## Expansion Strategy` (create the header if it isn't there — it should already exist from Task 4 with 2 entries):
```markdown
- [ ] **Open** — Were any specific Fresh & Easy locations in the LA/Orange/Ventura area later reoccupied by Meridian or another specialty/prepared-foods grocer? — raised by [[fresh-and-easy-closure]]
- [ ] **Open** — Did Haggen's Southern California footprint overlap geographically with the LA/Orange/Ventura counties Meridian operates in? — raised by [[haggen-closure]]
```

- [x] **Step 9: Update `wiki/index.md`**

Add the 3 new source pages and 3 new entity pages under their headers, one-line summaries reflecting what Steps 1–6 actually found.

- [x] **Step 10: Update `wiki/log.md`**

Add at the top:
```markdown
## 2026-09-15 — public research (Meridian, competitors, market)

Pages touched: sources/public-search-meridian-markets.md (new), sources/fresh-and-easy-closure.md (new), sources/haggen-closure.md (new), entities/fresh-and-easy.md (new), entities/haggen.md (new), entities/la-oc-ventura-grocery-market.md (new), entities/meridian-markets.md (updated), questions.md (2 entries added), index.md
```

- [x] **Step 11: Commit**

```bash
git add wiki/sources/public-search-meridian-markets.md wiki/sources/fresh-and-easy-closure.md \
        wiki/sources/haggen-closure.md wiki/entities/fresh-and-easy.md wiki/entities/haggen.md \
        wiki/entities/la-oc-ventura-grocery-market.md wiki/entities/meridian-markets.md \
        wiki/questions.md wiki/index.md wiki/log.md
git commit -m "wiki: public research on Meridian, Fresh & Easy, Haggen"
```

**Done looks like:** 3 new source pages each citing a real URL, 3 new entity pages, `meridian-markets.md` extended with 2 new cited facts, `questions.md` up to 15 open questions, `index.md`/`log.md` reflect all of it.

**How to check:**
```bash
grep "^\*\*Origin:\*\* http" wiki/sources/public-search-meridian-markets.md \
  wiki/sources/fresh-and-easy-closure.md wiki/sources/haggen-closure.md
# each must print a real https:// URL, not a placeholder
grep -c "^\- \[ \] \*\*Open\*\*" wiki/questions.md   # 15
```
For every `[[wikilink]]` in the 7 new/modified pages, confirm the target file exists (same method as Task 4).

---

### Task 6: Public research — prepared foods, CA specialty grocery, format trends

**Files:**
- Create: `wiki/sources/prepared-foods-national-trend.md`
- Create: `wiki/sources/california-specialty-grocery-landscape.md`
- Create: `wiki/sources/grocery-format-investment-trends.md`
- Create: `wiki/entities/gelsons.md`
- Create: `wiki/concepts/prepared-foods.md`
- Modify: `wiki/entities/meridian-markets.md`
- Modify: `wiki/entities/la-oc-ventura-grocery-market.md`
- Modify: `wiki/questions.md`
- Modify: `wiki/index.md`
- Modify: `wiki/log.md`

**Interfaces:**
- Consumes: `[[meridian-markets]]`, `[[la-oc-ventura-grocery-market]]` (Task 5).
- Produces: `[[prepared-foods]]`, `[[gelsons]]` — no later task depends on these, but they must resolve for any earlier forward-references and for the Task 7 lint pass.

Same research discipline as Task 5: real search, real citations, no fabricated facts.

- [x] **Step 1: Research and write `wiki/sources/prepared-foods-national-trend.md`**

Search: `prepared foods grocery category growth national trend market size`. Extract: market size, growth rate, and how prepared foods compare to restaurant-meal substitution, with real figures cited to the source found.

- [x] **Step 2: Research and write `wiki/sources/california-specialty-grocery-landscape.md`**

Search: `California specialty grocery market share competitors Mother's Market Tokyo Central Vallarta Supermarkets`. Extract: specialty grocery's share of the overall market and named regional competitors actually surfaced by the search.

- [x] **Step 3: Research and write `wiki/sources/grocery-format-investment-trends.md`**

Search: `ICSC grocery-anchored real estate investment trends 2025 small-format micromarket Gelson's`. Extract: investment trend figures, named format shifts, and Gelson's micromarket format specifically if the search surfaces it.

- [x] **Step 4: Write `wiki/entities/gelsons.md`**

Entity page per template, `## What we know` populated from Step 3's findings about Gelson's, citing `([[grocery-format-investment-trends]])`.

- [x] **Step 5: Write `wiki/concepts/prepared-foods.md`**

Concept page per template. `## Definition` states what "prepared foods" means as a grocery category. `## Why it matters here` ties it to Meridian's stated competitive positioning, citing `[[prepared-foods-national-trend]]` and linking `[[meridian-markets]]`.

- [x] **Step 6: Update `wiki/entities/meridian-markets.md`**

Append to `## What we know` (adjust wording to match Steps 1–3's actual findings, keep the citations resolvable):
```markdown
- Its "prepared foods" positioning aligns with a genuine, fast-growing
  national category trend ([[prepared-foods-national-trend]])
- Competes in a California specialty grocery segment alongside real
  regional players surfaced by research
  ([[california-specialty-grocery-landscape]])
- Operates in a national climate where specialty grocers are
  outperforming traditional supermarkets and grocery-anchored real
  estate investment has grown — a favorable backdrop for Meridian's own
  expansion plans ([[grocery-format-investment-trends]])
```
Add `[[prepared-foods-national-trend]]`, `[[california-specialty-grocery-landscape]]`, `[[prepared-foods]]`, `[[grocery-format-investment-trends]]` to `## Backlinks`.

- [x] **Step 7: Update `wiki/entities/la-oc-ventura-grocery-market.md`**

Append any regional-competitor or market-share facts from Steps 2–3 that weren't already captured in Task 5, each citing the relevant source page.

- [x] **Step 8: Update `wiki/questions.md`**

Add under `## Business Model & Growth`:
```markdown
- [ ] **Open** — Does Meridian track what share of its own revenue comes from prepared foods specifically, and how has that trended as it's grown from 6 to 14 stores? — raised by [[prepared-foods-national-trend]]
```
Add under `## Expansion Strategy`:
```markdown
- [ ] **Open** — Has Meridian considered a smaller-format "micromarket" store type, similar to Gelson's, as an alternative or complement to a full-footprint Pasadena location? — raised by [[grocery-format-investment-trends]], [[gelsons]]
- [ ] **Open** — Is Meridian's own square-footage-per-store trending toward or away from the smaller-format direction the broader market is moving in? — raised by [[grocery-format-investment-trends]]
- [ ] **Open** — How does Meridian view [the named regional competitors surfaced by Step 2] — as direct competitors, adjacent players, or not on their radar at all? — raised by [[california-specialty-grocery-landscape]]
```
(Replace the bracketed phrase with the actual competitor names Step 2 finds.)

- [x] **Step 9: Update `wiki/index.md`**

Add the 3 new source pages, `gelsons` under Entities, `prepared-foods` under Concepts, one-line summaries reflecting actual findings.

- [x] **Step 10: Update `wiki/log.md`**

Add at the top:
```markdown
## 2026-09-15 — grocery format, prepared foods, and CA specialty landscape research

Pages touched: sources/prepared-foods-national-trend.md (new), sources/california-specialty-grocery-landscape.md (new), sources/grocery-format-investment-trends.md (new), entities/gelsons.md (new), concepts/prepared-foods.md (new), entities/meridian-markets.md (updated), entities/la-oc-ventura-grocery-market.md (updated), questions.md (4 entries added), index.md
```

- [x] **Step 11: Commit**

```bash
git add wiki/sources/prepared-foods-national-trend.md wiki/sources/california-specialty-grocery-landscape.md \
        wiki/sources/grocery-format-investment-trends.md wiki/entities/gelsons.md wiki/concepts/prepared-foods.md \
        wiki/entities/meridian-markets.md wiki/entities/la-oc-ventura-grocery-market.md \
        wiki/questions.md wiki/index.md wiki/log.md
git commit -m "wiki: research prepared foods trend, CA specialty landscape, format investment trends"
```

**Done looks like:** 3 more source pages with real citations, `gelsons.md` and `prepared-foods.md` created, `meridian-markets.md` and `la-oc-ventura-grocery-market.md` extended, `questions.md` at 19 open questions total.

**How to check:**
```bash
grep "^\*\*Origin:\*\* http" wiki/sources/prepared-foods-national-trend.md \
  wiki/sources/california-specialty-grocery-landscape.md wiki/sources/grocery-format-investment-trends.md
grep -c "^\- \[ \] \*\*Open\*\*" wiki/questions.md   # 19
ls wiki/concepts/prepared-foods.md wiki/entities/gelsons.md   # both exist
```

---

### Task 7: Final consistency pass

**Files:**
- Modify: any wiki page found to have an issue below (backlinks, broken links, orphans)

**Interfaces:**
- Consumes: the entire wiki as built by Tasks 1–6.
- Produces: a wiki that passes every check in `wiki/CLAUDE.md`'s Linting workflow.

- [x] **Step 1: Check for broken wikilinks**

```bash
grep -roh '\[\[[a-z0-9-]*\]\]' wiki --include='*.md' | sed 's/\[\[//;s/\]\]//' | sort -u > /tmp/wiki-link-targets.txt
find wiki/sources wiki/entities wiki/concepts wiki/analysis -name '*.md' 2>/dev/null | xargs -n1 basename | sed 's/\.md$//' | sort -u > /tmp/wiki-existing-pages.txt
echo "questions" >> /tmp/wiki-existing-pages.txt
comm -23 /tmp/wiki-link-targets.txt /tmp/wiki-existing-pages.txt
```
Anything printed by the last command is a broken link — either create the missing page or fix the link. Expected output: empty.

- [x] **Step 2: Check for orphan pages**

For each file under `wiki/sources/`, `wiki/entities/`, `wiki/concepts/`, confirm its slug appears as a `[[wikilink]]` somewhere else in the wiki:
```bash
for f in wiki/sources/*.md wiki/entities/*.md wiki/concepts/*.md; do
  slug=$(basename "$f" .md)
  count=$(grep -rl "\[\[$slug\]\]" wiki --include='*.md' | grep -v "^$f$" | wc -l)
  [ "$count" -eq 0 ] && echo "ORPHAN: $f"
done
```
Expected output: empty. If any page prints, add a link to it from the page that should reference it (usually its own `## Backlinks` target already links back, but check the *forward* link exists too).

- [x] **Step 3: Check every page ends with a populated `## Backlinks` section**

```bash
for f in wiki/sources/*.md wiki/entities/*.md wiki/concepts/*.md; do
  awk '/^## Backlinks/{found=1} END{if(!found) print "MISSING: " FILENAME}' "$f"
done
```
Expected output: empty. For each page, confirm `## Backlinks` lists every other page that links to it (cross-check against Step 2's grep).

- [x] **Step 4: Check `index.md` completeness**

```bash
find wiki/sources wiki/entities wiki/concepts wiki/analysis -name '*.md' 2>/dev/null | xargs -n1 basename | sed 's/\.md$//' | sort > /tmp/all-pages.txt
grep -oh '\[\[[a-z0-9-]*\]\]' wiki/index.md | sed 's/\[\[//;s/\]\]//' | sort > /tmp/indexed-pages.txt
comm -23 /tmp/all-pages.txt /tmp/indexed-pages.txt
```
Expected output: empty (every page is listed in `index.md`). Add any missing entries.

- [x] **Step 5: Check `questions.md` count and NDA boundary**

```bash
grep -c "raised by" wiki/questions.md   # every question has provenance — should equal the total open-question count (19)
grep -rl "loyalty member\|employee name\|payroll" wiki/ --include='*.md'   # expected: empty — no extract-derived content anywhere
```

- [x] **Step 6: Fix any issues found, then commit if anything changed**

```bash
git add -A wiki/
git status --short   # review what's staged before committing
git commit -m "wiki: final consistency pass — backlink completeness"
```
If Steps 1–5 found nothing to fix, skip the commit — there's nothing to record.

**Done looks like:** all five checks in Steps 1–5 print empty (or, for Step 5's first check, print a number equal to the count of `[ ] **Open**` lines).

**How to check:** re-run Steps 1–5's commands after any fix; each must come back clean before this task is considered done.

---

## Summary of Deliverables

| File | Task |
|---|---|
| `wiki/CLAUDE.md`, `wiki/index.md`, `wiki/log.md` | 2 |
| `docs/data-handling-checklist.md` | 3 |
| `wiki/sources/client-brief.md`, `wiki/sources/data-handling-checklist.md`, `wiki/entities/meridian-markets.md`, `wiki/entities/dana-okafor.md`, `wiki/questions.md` | 4 |
| `wiki/sources/public-search-meridian-markets.md`, `wiki/sources/fresh-and-easy-closure.md`, `wiki/sources/haggen-closure.md`, `wiki/entities/fresh-and-easy.md`, `wiki/entities/haggen.md`, `wiki/entities/la-oc-ventura-grocery-market.md` | 5 |
| `wiki/sources/prepared-foods-national-trend.md`, `wiki/sources/california-specialty-grocery-landscape.md`, `wiki/sources/grocery-format-investment-trends.md`, `wiki/entities/gelsons.md`, `wiki/concepts/prepared-foods.md` | 6 |
| Consistency fixes across all of the above | 7 |
