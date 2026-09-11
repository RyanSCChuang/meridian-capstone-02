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
