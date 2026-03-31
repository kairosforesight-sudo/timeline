# Contributing to Kairos

Thank you for contributing to Kairos. This document governs what qualifies as an entry, how entries are evaluated, how to submit, and how the project handles disputes and revisions. Please read it in full before submitting your first entry. These guidelines are not suggestions — they are the structural rules that keep the dataset trustworthy.

---

## Section 1 — What Qualifies as an Entry

Every entry in Kairos must meet **all five** of the following criteria. An entry that fails any single criterion is not eligible, regardless of how significant or interesting the underlying commitment may be.

### Criterion 1: Named Institution

The entry must name a specific, identifiable institution — a company, government body, regulatory agency, supranational organization, public health authority, standards body, or similar entity — that is making the commitment **about itself**. The institution is the actor, not the subject of someone else's analysis.

**Passes:** "The European Commission has committed to..." / "Microsoft announced it will..."
**Fails:** "Analysts expect that the automotive sector will..." / "The Biden administration is reportedly planning..."

Third-party forecasts, journalistic projections, industry association estimates, and analyst reports do not qualify, even if they describe an institutional commitment in credible terms. If the institution has made the commitment, link to the institution. If you cannot link to the institution, the entry does not qualify.

### Criterion 2: Primary Source Document

The entry must include a direct link to a document published by the institution itself. Acceptable primary sources include:

- Legislative text or regulatory filings
- Securities Exchange Commission (SEC) filings or equivalent investor relations disclosures
- Official press releases published on the institution's own domain
- Official product roadmap pages published by the institution
- Official strategy documents, annual reports, or government policy documents

**Journalist articles, blog posts, and news coverage are not primary sources.** If a journalist article is what brought the commitment to your attention, follow the link back to the institution's own document and cite that. If no primary source document exists at the time of your search, the entry does not qualify.

### Criterion 3: Specific Timeframe

The commitment must include a date or date range that **the institution itself** attached to it. Vague temporal language — "over the coming years," "this decade," "in the near future," "eventually" — does not qualify. The institution must have stated a specific deadline, target year, quarter, or defined date range.

**Passes:** "By Q3 2027" / "Before the end of fiscal year 2026" / "By August 2, 2026" / "Between 2025 and 2028"
**Fails:** "Sometime this decade" / "In the near term" / "As soon as practicable"

If the timeframe is a range rather than a single date, set `date_range` to `true` in the schema and populate both `date_announced` and `date_target` accordingly.

### Criterion 4: Forward-Facing

The target date must fall within the **five-year forward window** from today's date. Commitments whose deadlines have already passed are not eligible as new entries. Historical commitments may be added only as `completed` or `slipped` entries if they have clear relevance to active entries (e.g., as parent entries for child entries that remain forward-facing). When in doubt, open a PR discussion before submitting a historical entry.

### Criterion 5: Consequential Scope

The commitment must be meaningful at the institutional or systemic level. Not every announced timeline from every institution qualifies. Apply this proxy test before submitting:

> **Would a well-informed journalist covering this domain consider this commitment worth noting in a trend piece about the direction of the sector?**

Minor operational announcements, routine product updates, and commitments with negligible systemic implications do not qualify. The bar is not perfection — it is meaningful signal. If you are uncertain whether an entry meets this criterion, note your reasoning in the PR description and let the review process resolve it.

---

## Section 2 — Quality Scoring Rubric

Every entry that passes the five mandatory criteria should be self-assessed against the quality scoring rubric before submission. The rubric has four dimensions, each scored 1–3. Maximum total score is 12.

This rubric does not gate acceptance — entries are not rejected on score alone — but it determines editorial prioritization. Scores should be included in the PR checklist.

### Dimension 1: Source Authority

| Score | Criteria |
|---|---|
| 3 | Legislative text, regulatory ruling, SEC or equivalent regulatory filing, official government gazette |
| 2 | Official press release, investor relations page, official program documentation, published annual report |
| 1 | Executive speech, earnings call statement, interview quote, conference remarks |

### Dimension 2: Confidence Level

| Score | Language in Source |
|---|---|
| 3 | "will," "shall," "requires," "mandates," "must" — obligatory or unconditional language |
| 2 | "plans to," "intends to," "is targeting," "has committed to" — intentional, directional language |
| 1 | "hopes to," "aims to," "is exploring," "is considering" — aspirational or conditional language |

The `confidence_level` field in the schema maps to this dimension as follows: `confirmed` corresponds to score 3; `announced` to score 2; `speculative` to score 1. `expected` is used for commitments where the institution has not directly used the language but the obligation is structurally imposed (e.g., a regulatory deadline that applies to the institution).

### Dimension 3: Cross-Sphere Relevance

| Score | Criteria |
|---|---|
| 3 | The commitment creates enabling or constraining conditions for two or more other spheres |
| 2 | The commitment has meaningful implications for one other sphere |
| 1 | The commitment is substantially self-contained within its primary sphere |

This dimension rewards entries that illuminate how commitments in one domain shape possibilities in others. High scores on this dimension are a strong signal of candidacy for a convergence annotation.

### Dimension 4: Audience Legibility

| Score | Criteria |
|---|---|
| 3 | The commitment and its significance are inherently legible to a reasonably informed non-specialist |
| 2 | The commitment is clear with a two-sentence explanatory summary |
| 1 | Specialist domain knowledge is required to understand the significance |

Legibility affects the summary field. A score of 1 or 2 should prompt more careful attention to the `summary` and `implications` fields.

### Score Interpretation

| Total Score | Editorial Priority |
|---|---|
| 10–12 | High priority — fast-tracked for review |
| 7–9 | Standard — enters normal review queue |
| 4–6 | Deferred — held unless the relevant sphere is thin or the entry is uniquely consequential |
| Below 4 | Not eligible — reconsider the entry against the five mandatory criteria |

---

## Section 3 — Entry Schema

All entries are stored as individual JSON files. Each field is documented here. See [SCHEMA.md](./SCHEMA.md) for the complete technical reference, worked examples, and folder structure.

### Required Fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Unique identifier. Format: `{sphere_id}-{YYYYMMDD}-{slug}`. Example: `regulation-20260802-eu-ai-act-compliance` |
| `title` | string | Short descriptive title of the commitment. Plain language, no jargon. 10 words or fewer preferred. |
| `institution` | string | Full legal or official name of the institution making the commitment. |
| `source_url` | string | Direct URL to the primary source document. Must resolve to an institution-published document. |
| `source_type` | enum | Must be one of: `corporate_roadmap`, `regulatory_text`, `government_commitment`, `research_milestone`, `investment_announcement`, `standards_body` |
| `sphere` | enum | Must be one of: `tech`, `regulation`, `economic`, `health`, `climate`, `infrastructure`, `workforce`, `space` |
| `sector` | string | Sub-domain within the sphere. Free text, but should be consistent with existing entries. Examples: `financial_services`, `health_ai`, `autonomous_vehicles`, `grid_infrastructure` |
| `date_announced` | string | ISO 8601 date the commitment was publicly announced. Format: `YYYY-MM-DD` |
| `date_target` | string | ISO 8601 date or end of date range the institution has attached to the commitment. Format: `YYYY-MM-DD` |
| `confidence_level` | enum | Must be one of: `confirmed`, `expected`, `announced`, `speculative` |
| `status` | enum | Must be one of: `active`, `slipped`, `revised`, `abandoned`, `completed` |
| `summary` | string | One to three sentence plain-language description of what the institution committed to and why it is consequential. Written for a non-specialist. |
| `tags` | array of strings | Freeform descriptive tags. Minimum 2, maximum 8. Use lowercase with underscores. |

### Optional Fields

| Field | Type | Description |
|---|---|---|
| `implications` | string | One to three sentences describing downstream consequences for other spheres or actors. Required if cross-sphere relevance score is 2 or 3. |
| `date_range` | boolean | Set to `true` if the commitment specifies a range rather than a single target date. When `true`, `date_announced` holds the range start and `date_target` holds the range end. |
| `revision_history` | array of objects | Log of all status changes and material updates. See Section 7. Do not populate manually on initial submission — this field is maintained by maintainers. |
| `child_entry_ids` | array of strings | IDs of entries that are downstream consequences or sub-components of this entry. |
| `parent_entry_id` | string | ID of the entry this entry is a downstream consequence or sub-component of. |

---

## Section 4 — How to Submit via GitHub Pull Request

Follow these steps exactly. Incomplete submissions will be closed with a request to complete the checklist.

**Step 1: Fork the repository.**
Click "Fork" at the top right of the Kairos GitHub repository. This creates your own copy of the repository under your GitHub account.

**Step 2: Clone your fork locally.**
```
git clone https://github.com/YOUR-USERNAME/kairos.git
cd kairos
```

**Step 3: Create a new branch for your entry.**
Name your branch descriptively.
```
git checkout -b add-entry-{sphere}-{short-slug}
```
Example: `git checkout -b add-entry-regulation-eu-ai-act`

**Step 4: Create a new JSON file in the correct sphere folder.**
Navigate to `/data/{sphere_id}/` and create a new file named `{entry_id}.json`. The entry ID must follow the format `{sphere_id}-{YYYYMMDD}-{slug}` where the date is the `date_announced` value.

Example path: `/data/regulation/regulation-20240513-eu-ai-act-compliance.json`

**Step 5: Complete all required fields.**
Open the new file and populate every required field. Refer to the worked example in [SCHEMA.md](./SCHEMA.md). Optional fields should be included where applicable. Leave optional fields absent (not null) if they do not apply.

**Step 6: Validate your JSON.**
Ensure your file is valid JSON before submitting. A linting error will cause the automated check to fail.
```
python3 -m json.tool data/{sphere_id}/{entry_id}.json
```

**Step 7: Commit and push your branch.**
```
git add data/{sphere_id}/{entry_id}.json
git commit -m "Add entry: {title} ({sphere})"
git push origin add-entry-{sphere}-{short-slug}
```

**Step 8: Open a Pull Request.**
Go to your fork on GitHub and click "Compare & pull request." In the PR description, paste and complete the checklist from Section 5 below. PRs submitted without the checklist will be returned.

---

## Section 5 — The PR Checklist

Copy this checklist in full into your PR description. All five hard gate items must be answered "Yes" before the PR will be reviewed. Quality scores must be provided.

```
## Hard Gate Checklist

- [ ] **Named institution**: The entry names a specific institution that is making this commitment about itself (not a third-party describing what they expect an institution to do).
- [ ] **Primary source**: The `source_url` links directly to a document published by the named institution (not a journalist article, not a secondary account).
- [ ] **Specific timeframe**: The `date_target` reflects a date or date range the institution itself stated, not an inferred or extrapolated timeline.
- [ ] **Forward-facing**: The `date_target` falls within five years of today's date.
- [ ] **Consequential scope**: A well-informed journalist covering this domain would consider this commitment worth noting in a trend piece.

## Quality Score Self-Assessment

| Dimension | Score (1–3) | Brief Justification |
|---|---|---|
| Source authority | | |
| Confidence level | | |
| Cross-sphere relevance | | |
| Audience legibility | | |
| **Total** | **/12** | |

## Source Confirmation

- [ ] I have verified that the `source_url` resolves to a live, institution-published document.
- [ ] If the source URL links to a journalist article, I have followed the link to the primary source and updated `source_url` accordingly.

## Additional Notes (optional)

*Any context that would help reviewers assess this entry — editorial ambiguities, borderline criteria, related entries already in the dataset.*
```

---

## Section 6 — Convergence Annotations

### What They Are

Convergence annotations are a distinct layer of the Kairos dataset. Where base entries record individual institutional commitments, convergence annotations map **the relationships between entries** — specifically, moments in time when two or more commitments from different institutions or spheres create compounding, conflicting, or enabling conditions.

A convergence annotation is not an editorial opinion about what will happen. It is a structured argument that two or more documented commitments are in meaningful interaction during a defined time window, with an explicit mechanism stated and attributed.

### How They Differ from Base Entries

Base entries are editorially approved. They are accepted or rejected against objective criteria by maintainers. Convergence annotations are **community-voted** and **relational**. They do not require a primary source in the same way — they require clear attribution to existing entries and a coherent, stated mechanism. They are not authoritative claims; they are community-surfaced observations.

### Required Structure for a Convergence Annotation

A convergence annotation must include:

- **`entry_ids`**: An array of at least two valid Kairos entry IDs that the annotation connects. Both entries must already exist in the dataset.
- **`time_window`**: A specific date or date range during which the convergence is relevant. Must overlap with at least one of the referenced entries' `date_target` values.
- **`mechanism`**: A plain-language explanation, in two to five sentences, of how the referenced commitments interact. The mechanism must be specific and falsifiable — "these two things are both happening" is not a mechanism. "Institution A's compliance deadline creates a procurement constraint that intersects with Institution B's announced product withdrawal date, creating a potential supply gap in sector X" is a mechanism.
- **`contributor`**: GitHub username or pseudonym of the contributor submitting the annotation. Convergence annotations are attributed, not anonymous.
- **`status`**: One of `proposed`, `community_endorsed`, `disputed`, `archived`.

### How Voting Works

Convergence annotations are submitted as PRs like base entries but enter a separate review pathway. Once merged as `proposed`, community members can register support or dispute via emoji reaction on the PR (👍 for support, 👎 for dispute). An annotation moves to `community_endorsed` when it reaches a ratio of 5:1 support-to-dispute with a minimum of 10 reactions. Annotations with sustained dispute are marked `disputed` and kept in the dataset with a note. Maintainers do not editorially evaluate convergence annotations — they only check structural validity.

---

## Section 7 — Revision and Accountability Policy

### The Core Principle

Original entries are **never silently updated**. This is a structural feature of Kairos, not an editorial stance. The value of the dataset rests on its fidelity as a public record of what was said, when it was said. When a commitment slips, is revised, or is abandoned, that fact is logged — not corrected over.

### How Status Changes Are Logged

When an entry's status changes — a deadline slips, a commitment is revised upward, an initiative is abandoned — the change is recorded in the `revision_history` field as a new object appended to the array. Each revision history object must include:

- `date`: ISO 8601 date of the revision log entry
- `source_url`: URL to the document or announcement that triggered the status change
- `previous_status`: The status value before this change
- `new_status`: The status value after this change
- `note`: A plain-language sentence describing what changed and what the new source says

The original `date_target`, `summary`, and `confidence_level` fields are preserved. Only `status` is updated in the root object. The original values are thus always recoverable from the revision history.

### Who Can Log Revisions

Any contributor can submit a PR to update an entry's status and log a revision, following the same submission process as a new entry. The PR must include a source URL demonstrating the change and a plain-language note. Revision PRs are prioritized in the review queue.

### What Revision History Is Not

Revision history is not a blame log. It is not a record of editorial mistakes. It is a structured timeline of how a commitment evolved in the public record. Entries in revision history should be written in neutral, factual language — "The institution announced a twelve-month delay, citing supply chain constraints" — not in language that editorializes about institutional performance.

---

## Section 8 — Code of Conduct Summary

All contributors to Kairos agree to the following standards. The full Code of Conduct is in [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md).

**Neutral editorial voice.** All entry summaries, implications, and revision notes are written in neutral, descriptive language. No advocacy. No promotion. No dismissal. The summary field describes what the institution committed to — it does not assess whether the commitment is wise, ambitious, credible, or worthy of praise.

**No advocacy for or against institutional commitments.** Kairos is a record, not a platform. An entry that advocates for an institution's stated goals, or that frames a commitment as dangerous or regrettable, will be rejected regardless of its sourcing quality.

**Disputed entries are resolved through sourcing, not deletion.** If you believe an entry is inaccurate, the correct response is to open a PR or issue with a source that contradicts or qualifies the original. Disputed entries are discussed in the open. Entries are not deleted because a contributor disagrees with the institution's commitment.

**Respectful PR review.** Code review comments should be specific, sourceable where possible, and directed at the entry — not at the contributor. Dismissive, sarcastic, or ad hominem review comments are grounds for removal from the contributor list.

**The founding editor is an architect, not an arbiter.** The founding editor maintains the structural integrity of the project — the schema, the criteria, the guidelines — but does not have editorial authority over what is or is not interesting, important, or worth tracking. Those judgments are distributed across the community and encoded in the criteria.

For the process for raising concerns about an entry's accuracy, see [CODE_OF_CONDUCT.md § Accuracy Disputes](./CODE_OF_CONDUCT.md#accuracy-disputes).
