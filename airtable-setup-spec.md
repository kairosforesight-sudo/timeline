# Airtable Setup Specification — Kairos Primary Database

**Document version:** 1.0
**Purpose:** Step-by-step configuration reference for the Kairos Airtable base. Follow this document sequentially before entering any data. Do not enter data into any table until its field specification is fully configured.

---

## Section 1 — Base Structure

### 1.1 Create the Base

1. Log into Airtable at airtable.com.
2. From your workspace homepage, click **+ Add a base**.
3. Select **Start from scratch**.
4. Name the base exactly: **Kairos — Primary Database**
5. Choose a workspace appropriate for the project (personal or team workspace depending on your setup).

### 1.2 Tables to Create

The base contains five tables. Create them in the order listed. Airtable creates a default "Table 1" when you start — rename it to the first table below rather than deleting it.

---

#### Table 1: Entries

**Purpose:** The primary table. One record per roadmap commitment. This is the authoritative dataset from which the public-facing timeline is built. Every field in this table corresponds directly to a field in the Kairos JSON schema. Records in this table are either founder-entered, promoted from Pending Submissions after review, or added via GitHub PR (manually entered by the founding editor). Only records with `Published = true` are exported to the timeline.

---

#### Table 2: Pending Submissions

**Purpose:** Intake table for entries submitted via the public web form. New submissions land here automatically when the Airtable Form is submitted. No record in this table is visible on the public site. Records are reviewed by the founding editor, and approved records are manually promoted to the Entries table. This table acts as a queue and audit trail — do not delete records from it even after promotion.

---

#### Table 3: Convergence Annotations

**Purpose:** Stores community-submitted convergence annotations — structured arguments that two or more Entries are in meaningful interaction during a defined time window. Convergence annotations are not editorially approved in the same way as base entries; they are community-voted. This table holds all convergence annotations in all statuses: proposed, community_endorsed, disputed, and archived.

---

#### Table 4: Sphere Reference

**Purpose:** Lookup table defining the eight Kairos spheres. Used to populate the Sphere field in the Entries and Pending Submissions tables via linked record. Centralizing sphere definitions here ensures consistency and allows sphere metadata (color codes, descriptions) to be updated in one place. This table should be fully populated before any entries are created.

---

#### Table 5: Revision Log

**Purpose:** Append-only audit log of all status changes and material revisions to Entries records. When an entry's status changes (a deadline slips, a commitment is abandoned, a scope revision is announced), the change is logged here — never silently overwritten in the Entries table. This table is the structural basis for the `revision_history` array in the exported JSON schema. Records in this table are created manually by the founding editor or a designated maintainer at the time of the revision.

---

## Section 2 — Entries Table Field Specification

Configure fields in the Entries table in the exact order listed below. Field names must match exactly as written — these names map directly to the JSON export keys used in the public dataset and the Softr front-end integration.

---

### Field 1: Entry ID

| Property | Value |
|---|---|
| **Field name** | `Entry ID` |
| **Airtable field type** | Formula |
| **Required** | Automatically generated |
| **Public submission form** | No — do not include on form |

**Formula:**

```
IF(
  AND({Sphere} != "", {Date Announced} != "", {Slug} != ""),
  LOWER(
    SUBSTITUTE({Sphere}, " ", "_") & "-" &
    DATETIME_FORMAT({Date Announced}, "YYYYMMDD") & "-" &
    {Slug}
  ),
  ""
)
```

**Configuration notes:** This field depends on the `Sphere`, `Date Announced`, and `Slug` fields. Add the `Slug` field (Field 2 below) first before configuring this formula, or Airtable will flag an error. The formula produces an ID in the format `regulation-20240513-eu-ai-act-high-risk-compliance`. The Slug field is a helper field that contributors fill in manually; it is not shown on the public form but is visible to reviewers.

---

### Field 2: Slug

| Property | Value |
|---|---|
| **Field name** | `Slug` |
| **Airtable field type** | Single line text |
| **Required** | Required (for Entry ID generation) |
| **Public submission form** | No — reviewer-assigned |

**Configuration notes:** A short, lowercase, hyphenated identifier unique within the entry's sphere. Example: `eu-ai-act-high-risk-compliance`. This field is completed by the founding editor or reviewer, not the submitter. It is used only to construct the Entry ID formula.

---

### Field 3: Title

| Property | Value |
|---|---|
| **Field name** | `Title` |
| **Airtable field type** | Single line text |
| **Required** | Required |
| **Public submission form** | Yes |

**Configuration notes:** Short plain-language title of the commitment. 15 words or fewer. Must be legible to a non-specialist without reading the Summary. Set this as the **primary field** for the Entries table (Airtable uses the primary field as the record label throughout the interface).

---

### Field 4: Institution

| Property | Value |
|---|---|
| **Field name** | `Institution` |
| **Airtable field type** | Single line text |
| **Required** | Required |
| **Public submission form** | Yes |

**Configuration notes:** Full legal or official name of the institution making the commitment. Do not abbreviate. Example: "European Union" not "EU"; "International Business Machines Corporation" or common official name "IBM" per the institution's own usage.

---

### Field 5: Source URL

| Property | Value |
|---|---|
| **Field name** | `Source URL` |
| **Airtable field type** | URL |
| **Required** | Required |
| **Public submission form** | Yes |

**Configuration notes:** Must resolve to a document published by the named institution. Reviewers should click every submitted URL before approving. If the URL resolves to a journalist article, the submission fails the primary source criterion and should be returned to the submitter.

---

### Field 6: Source Type

| Property | Value |
|---|---|
| **Field name** | `Source Type` |
| **Airtable field type** | Single select |
| **Required** | Required |
| **Public submission form** | Yes |

**Options — add exactly as listed:**

| Option label | Color suggestion |
|---|---|
| `corporate_roadmap` | Blue |
| `regulatory_text` | Red |
| `government_commitment` | Orange |
| `research_milestone` | Purple |
| `investment_announcement` | Green |
| `standards_body` | Gray |

**Configuration notes:** Option labels must use underscores, not spaces, to match the JSON schema enum values. These are the only permitted values.

---

### Field 7: Sphere

| Property | Value |
|---|---|
| **Field name** | `Sphere` |
| **Airtable field type** | Linked record — links to **Sphere Reference** table |
| **Required** | Required |
| **Public submission form** | Yes |

**Configuration notes:** Link this field to the Sphere Reference table. Set **Allow linking to multiple records** to **off** — each entry belongs to exactly one sphere. Populate the Sphere Reference table completely before configuring this field. On the submission form, this field will appear as a dropdown of sphere names.

---

### Field 8: Sphere ID (Lookup)

| Property | Value |
|---|---|
| **Field name** | `Sphere ID` |
| **Airtable field type** | Lookup — from the `Sphere ID` field in Sphere Reference |
| **Required** | Auto-populated via lookup |
| **Public submission form** | No |

**Configuration notes:** Add this as a lookup field on the Sphere linked record. It pulls the short sphere ID string (e.g., `regulation`, `tech`, `health`) from the Sphere Reference table. This value is used in the Entry ID formula and in the JSON export path logic. Configure after both the Sphere field (Field 7) and the Sphere Reference table are set up.

---

### Field 9: Sector

| Property | Value |
|---|---|
| **Field name** | `Sector` |
| **Airtable field type** | Single line text |
| **Required** | Required |
| **Public submission form** | Yes |

**Configuration notes:** Sub-domain within the sphere. Free text but should follow the convention of lowercase with underscores. Examples: `financial_services`, `health_ai`, `autonomous_vehicles`, `grid_infrastructure`, `foundation_models`, `pharmaceutical_development`. There is no enforced list — consistency is maintained through reviewer normalization at the time of promotion from Pending Submissions.

---

### Field 10: Date Announced

| Property | Value |
|---|---|
| **Field name** | `Date Announced` |
| **Airtable field type** | Date |
| **Required** | Required |
| **Public submission form** | Yes |

**Configuration notes:** Set date format to **ISO (YYYY-MM-DD)**. This is the date the commitment was publicly announced. If the commitment is a date range, this field holds the range start date. Do not enable "Include time."

---

### Field 11: Date Target

| Property | Value |
|---|---|
| **Field name** | `Date Target` |
| **Airtable field type** | Date |
| **Required** | Required |
| **Public submission form** | Yes |

**Configuration notes:** Set date format to **ISO (YYYY-MM-DD)**. The deadline, target date, or range end date the institution has attached to the commitment. Must fall within five years of the current date per the forward-facing entry criterion. Do not enable "Include time."

---

### Field 12: Date Is Range

| Property | Value |
|---|---|
| **Field name** | `Date Is Range` |
| **Airtable field type** | Checkbox |
| **Required** | Optional |
| **Public submission form** | Yes |

**Configuration notes:** Check this box when the institution specified a date range rather than a single target date. When checked, `Date Announced` is interpreted as the range start and `Date Target` as the range end. Default: unchecked.

---

### Field 13: Confidence Level

| Property | Value |
|---|---|
| **Field name** | `Confidence Level` |
| **Airtable field type** | Single select |
| **Required** | Required |
| **Public submission form** | Yes |

**Options — add exactly as listed:**

| Option label | Color suggestion | Meaning |
|---|---|---|
| `confirmed` | Green | Obligatory language: "will," "shall," "requires," "mandates" |
| `expected` | Teal | Structural obligation imposed on institution by enacted law or regulation |
| `announced` | Blue | Intentional language: "plans to," "intends to," "is targeting" |
| `speculative` | Yellow | Aspirational language: "hopes to," "aims to," "is exploring" |

---

### Field 14: Status

| Property | Value |
|---|---|
| **Field name** | `Status` |
| **Airtable field type** | Single select |
| **Required** | Required |
| **Public submission form** | No — set by reviewer at time of entry |

**Options — add exactly as listed:**

| Option label | Color suggestion |
|---|---|
| `active` | Green |
| `slipped` | Orange |
| `revised` | Blue |
| `abandoned` | Red |
| `completed` | Gray |

**Configuration notes:** Default value for new entries: `active`. This field is set by the founding editor at the time a submission is promoted to the Entries table. It is updated — and always logged in the Revision Log — when a commitment's status changes.

---

### Field 15: Summary

| Property | Value |
|---|---|
| **Field name** | `Summary` |
| **Airtable field type** | Long text |
| **Required** | Required |
| **Public submission form** | Yes |

**Configuration notes:** Enable **rich text formatting: off** — summaries must be plain text. Two to four sentences maximum. Written in neutral, descriptive language for a non-specialist audience. This field maps directly to the `summary` field in the JSON schema and is displayed as the primary entry description on the public timeline. Reviewers should normalize tone and length at the time of promotion.

---

### Field 16: Implications

| Property | Value |
|---|---|
| **Field name** | `Implications` |
| **Airtable field type** | Long text |
| **Required** | Optional (required if cross-sphere relevance score is 2 or 3) |
| **Public submission form** | Yes |

**Configuration notes:** Enable **rich text formatting: off**. One to three sentences describing downstream consequences for other spheres or actors. Optional on submission but reviewers should add or request implications for entries with high cross-sphere relevance. This field is surfaced on the public entry detail view and is the basis for the "Needs Implications" view.

---

### Field 17: Tags

| Property | Value |
|---|---|
| **Field name** | `Tags` |
| **Airtable field type** | Multiple select |
| **Required** | Required (minimum 2 tags) |
| **Public submission form** | Yes |

**Configuration notes:** Pre-populate with a starter set of common tags (see list below). Contributors can suggest new tags in their submission; reviewers normalize and add to the option list. All tags must be lowercase with underscores. Do not allow spaces or capital letters in tag values.

**Starter tag list to pre-populate:**

`eu_ai_act`, `artificial_intelligence`, `machine_learning`, `foundation_models`, `autonomous_vehicles`, `compliance_deadline`, `net_zero`, `climate_target`, `renewable_energy`, `healthcare`, `health_ai`, `clinical_trial`, `drug_approval`, `financial_services`, `banking_regulation`, `capital_allocation`, `infrastructure`, `broadband`, `grid_modernization`, `workforce`, `reskilling`, `labor_policy`, `space`, `defense`, `semiconductor`, `cybersecurity`, `data_governance`, `standards`, `interoperability`, `supply_chain`, `quantum_computing`, `biotechnology`, `genomics`, `public_health`, `carbon_pricing`, `emissions_trading`, `sovereign_fund`, `venture_capital`, `ipo`, `merger`, `divestment`

---

### Field 18: Parent Entry ID

| Property | Value |
|---|---|
| **Field name** | `Parent Entry ID` |
| **Airtable field type** | Linked record — self-referential (links to **Entries** table) |
| **Required** | Optional |
| **Public submission form** | No — reviewer-assigned |

**Configuration notes:** Links a child entry back to its parent entry. Self-referential linked record fields are supported in Airtable. Set **Allow linking to multiple records** to **off** — each entry has at most one parent. This field is populated by the reviewer at the time of promotion, not by submitters.

---

### Field 19: Child Entry IDs

| Property | Value |
|---|---|
| **Field name** | `Child Entry IDs` |
| **Airtable field type** | Linked record — self-referential (links to **Entries** table) |
| **Required** | Optional |
| **Public submission form** | No — auto-populated via reciprocal link |

**Configuration notes:** This is the reciprocal of the Parent Entry ID field. When you configure the Parent Entry ID linked record field, Airtable will offer to create a reciprocal field — accept this and name it `Child Entry IDs`. Allow linking to multiple records: **on**, since one parent entry can have multiple children.

---

### Field 20: Has Convergences

| Property | Value |
|---|---|
| **Field name** | `Has Convergences` |
| **Airtable field type** | Checkbox |
| **Required** | Optional |
| **Public submission form** | No |

**Configuration notes:** Set manually by the founding editor when one or more approved convergence annotations exist that reference this entry. Used by the front-end to display a convergence indicator on the timeline. Default: unchecked. This field is updated whenever a convergence annotation in the Convergence Annotations table moves to `community_endorsed` status and references this entry.

---

### Field 21: Published

| Property | Value |
|---|---|
| **Field name** | `Published` |
| **Airtable field type** | Checkbox |
| **Required** | Required |
| **Public submission form** | No |

**Configuration notes:** Gates visibility on the public site. Only records with `Published = true` are included in the weekly JSON export and visible on the Softr front-end. Default: unchecked. This field is the final step in the review workflow — checked by the founding editor only after all required fields have been verified and the entry meets all five mandatory criteria. The Airtable automation in Section 6 triggers on this field being set to true.

---

### Field 22: Submission Source

| Property | Value |
|---|---|
| **Field name** | `Submission Source` |
| **Airtable field type** | Single select |
| **Required** | Required |
| **Public submission form** | No — set by reviewer |

**Options — add exactly as listed:**

| Option label | Color suggestion |
|---|---|
| `founder` | Dark gray |
| `github_pr` | Purple |
| `web_form` | Blue |

**Configuration notes:** Tracks the origin of the entry. `founder` = entered directly by the founding editor. `github_pr` = submitted via GitHub pull request and manually entered by the founding editor after merge. `web_form` = promoted from the Pending Submissions table after web form review. This field is used in the "Pending Review" view filter.

---

### Field 23: Date Added

| Property | Value |
|---|---|
| **Field name** | `Date Added` |
| **Airtable field type** | Date — with **Use the same time zone for all collaborators** enabled |
| **Required** | Auto-populated |
| **Public submission form** | No |

**Configuration notes:** Set date format to ISO (YYYY-MM-DD). This field cannot be auto-populated natively in Airtable without an automation — configure it via the automation in Section 6, or use **Created time** field type instead (which Airtable auto-sets at record creation). If using Created time, rename to `Date Added` and note it is read-only.

**Recommended:** Use the **Created time** field type rather than a plain Date field for this purpose. It is automatically set by Airtable and cannot be inadvertently altered.

---

### Field 24: Last Updated

| Property | Value |
|---|---|
| **Field name** | `Last Updated` |
| **Airtable field type** | Last modified time |
| **Required** | Auto-populated |
| **Public submission form** | No |

**Configuration notes:** Use the **Last modified time** field type. Set it to track modifications across all fields. Format: ISO (YYYY-MM-DD). This field is read-only and automatically maintained by Airtable.

---

### Field 25: Internal Notes

| Property | Value |
|---|---|
| **Field name** | `Internal Notes` |
| **Airtable field type** | Long text |
| **Required** | Optional |
| **Public submission form** | No — reviewer use only |

**Configuration notes:** Rich text formatting: off. Used by the founding editor and reviewers to record concerns, sourcing questions, PR thread references, or context that should not appear in any public-facing export. This field must be explicitly excluded from all JSON export scripts. It is not included in the Timeline Export view.

---

### Field 26: Quality Score

| Property | Value |
|---|---|
| **Field name** | `Quality Score` |
| **Airtable field type** | Number |
| **Required** | Optional (entered manually at review) |
| **Public submission form** | No |

**Configuration notes:** Integer between 4 and 12. Entered by the reviewer based on the four-dimension quality scoring rubric in CONTRIBUTING.md. Used to filter the "High Priority Queue" view. Configure number format as **Integer** with no decimal places. Valid range: 4–12.

---

### Summary: Entries Table Fields in Order

| # | Field Name | Type | Required | On Form |
|---|---|---|---|---|
| 1 | Entry ID | Formula | Auto | No |
| 2 | Slug | Single line text | Required | No |
| 3 | Title | Single line text | Required | Yes |
| 4 | Institution | Single line text | Required | Yes |
| 5 | Source URL | URL | Required | Yes |
| 6 | Source Type | Single select | Required | Yes |
| 7 | Sphere | Linked record | Required | Yes |
| 8 | Sphere ID | Lookup | Auto | No |
| 9 | Sector | Single line text | Required | Yes |
| 10 | Date Announced | Date | Required | Yes |
| 11 | Date Target | Date | Required | Yes |
| 12 | Date Is Range | Checkbox | Optional | Yes |
| 13 | Confidence Level | Single select | Required | Yes |
| 14 | Status | Single select | Required | No |
| 15 | Summary | Long text | Required | Yes |
| 16 | Implications | Long text | Optional | Yes |
| 17 | Tags | Multiple select | Required | Yes |
| 18 | Parent Entry ID | Linked record (self) | Optional | No |
| 19 | Child Entry IDs | Linked record (self) | Optional | No |
| 20 | Has Convergences | Checkbox | Optional | No |
| 21 | Published | Checkbox | Required | No |
| 22 | Submission Source | Single select | Required | No |
| 23 | Date Added | Created time | Auto | No |
| 24 | Last Updated | Last modified time | Auto | No |
| 25 | Internal Notes | Long text | Optional | No |
| 26 | Quality Score | Number | Optional | No |

---

## Section 3 — Views to Create in the Entries Table

Create the following views in the Entries table. Airtable creates a default "Grid view" when the table is created — rename it to **"All Records"** and keep it as an unfiltered internal reference view. Then create each named view below.

---

### View 1: All Published

**View type:** Grid

**Purpose:** The canonical view of all entries that are live on the public site. Used as the primary editorial reference.

**Configuration:**
- **Filter:** `Published` is checked
- **Sort:** `Date Target` — ascending
- **Group by:** None
- **Hidden fields:** `Internal Notes`, `Slug`, `Sphere ID`, `Has Convergences`, `Child Entry IDs`, `Parent Entry ID`, `Submission Source`, `Quality Score`
- **Field order:** Title, Institution, Sphere, Sector, Date Target, Confidence Level, Status, Summary, Tags, Date Announced, Source URL, Source Type

---

### View 2: Pending Review

**View type:** Grid

**Purpose:** All web form submissions that have not yet been published. This is the primary queue the founding editor works from when reviewing incoming submissions.

**Configuration:**
- **Filter (both conditions must be true):**
  - `Published` is not checked
  - `Submission Source` is `web_form`
- **Sort:** `Date Added` — descending (newest submissions first)
- **Group by:** None
- **Hidden fields:** `Entry ID`, `Slug`, `Sphere ID`, `Child Entry IDs`, `Has Convergences`, `Last Updated`
- **Field order:** Title, Institution, Source URL, Source Type, Sphere, Sector, Date Announced, Date Target, Confidence Level, Summary, Implications, Tags, Quality Score, Internal Notes, Date Added

---

### View 3: By Sphere

**View type:** Grid

**Purpose:** All published entries organized by sphere. Used for editorial gap analysis — identifying which spheres are thin and need more entries.

**Configuration:**
- **Filter:** `Published` is checked
- **Sort:** `Date Target` — ascending (applied within each group)
- **Group by:** `Sphere` — sorted alphabetically
- **Hidden fields:** `Internal Notes`, `Slug`, `Sphere ID`, `Submission Source`, `Quality Score`, `Date Added`, `Last Updated`

---

### View 4: Slipped & Revised

**View type:** Grid

**Purpose:** All entries whose status is no longer `active`. Used to monitor commitment performance over time and identify entries requiring revision log updates.

**Configuration:**
- **Filter (either condition must be true):**
  - `Status` is `slipped`
  - `Status` is `revised`
- **Sort:** `Date Target` — ascending
- **Group by:** `Status`
- **Hidden fields:** `Internal Notes`, `Slug`, `Sphere ID`, `Published`, `Submission Source`, `Date Added`
- **Field order:** Title, Institution, Sphere, Status, Date Target, Confidence Level, Summary, Source URL, Last Updated

---

### View 5: High Priority Queue

**View type:** Grid

**Purpose:** Unpublished entries that have been scored at 10 or above. These are fast-tracked for review. Used by the founding editor to prioritize the review queue.

**Configuration:**
- **Filter (both conditions must be true):**
  - `Published` is not checked
  - `Quality Score` is greater than or equal to `10`
- **Sort:** `Quality Score` — descending
- **Group by:** None
- **Field order:** Title, Institution, Sphere, Date Target, Quality Score, Confidence Level, Source URL, Source Type, Summary, Tags, Submission Source, Date Added, Internal Notes

---

### View 6: Needs Implications

**View type:** Grid

**Purpose:** Published entries that are missing an Implications value. Used as a to-do list for editorial enrichment — particularly useful for entries with high cross-sphere relevance scores that were published without implications text.

**Configuration:**
- **Filter (both conditions must be true):**
  - `Published` is checked
  - `Implications` is empty
- **Sort:** `Date Target` — ascending
- **Group by:** `Sphere`
- **Field order:** Title, Institution, Sphere, Sector, Date Target, Confidence Level, Summary, Source URL, Quality Score

---

### View 7: Timeline Export

**View type:** Grid

**Purpose:** The source view for the weekly JSON export. Contains only published entries and only the fields needed to construct the vis-timeline JSON output. The Python export script in Section 7 targets this view via the Airtable API.

**Configuration:**
- **Filter:** `Published` is checked
- **Sort:** `Date Target` — ascending
- **Group by:** None
- **Hidden fields:** All fields EXCEPT the following (hide everything not listed here):

| Field included in Timeline Export |
|---|
| `Entry ID` |
| `Title` |
| `Institution` |
| `Sphere` |
| `Sphere ID` |
| `Sector` |
| `Date Announced` |
| `Date Target` |
| `Date Is Range` |
| `Confidence Level` |
| `Status` |
| `Summary` |
| `Implications` |
| `Tags` |
| `Has Convergences` |
| `Parent Entry ID` |
| `Child Entry IDs` |

**Important:** `Internal Notes`, `Slug`, `Quality Score`, `Submission Source`, `Published`, `Last Updated`, and `Date Added` must all be hidden in this view. They must never appear in any public export.

---

## Section 4 — Pending Submissions Table

### 4.1 Purpose

The Pending Submissions table is the intake buffer between the public submission form and the Entries table. Every web form submission creates a new record here. No record in Pending Submissions is ever published directly — all approved submissions must be manually promoted to the Entries table by the founding editor.

### 4.2 Field Specification

The Pending Submissions table mirrors the submission form fields with the addition of four reviewer-only fields. Configure fields in the order below.

---

| # | Field Name | Type | Notes |
|---|---|---|---|
| 1 | `Submission Title` | Single line text | Primary field. Maps to `Title` in Entries. |
| 2 | `Submitter Name` | Single line text | Contributor's name or pseudonym. Not published. |
| 3 | `Submitter Email` | Email | For reviewer follow-up. Not published. |
| 4 | `Institution` | Single line text | Maps to `Institution` in Entries. |
| 5 | `Source URL` | URL | Maps to `Source URL` in Entries. |
| 6 | `Source Type` | Single select | Same options as Entries table. |
| 7 | `Sphere` | Single select | Use Single select here (not linked record) for form simplicity. Same display names as Sphere Reference. |
| 8 | `Sector` | Single line text | Maps to `Sector` in Entries. |
| 9 | `Date Announced` | Date | ISO format. Maps to `Date Announced` in Entries. |
| 10 | `Date Target` | Date | ISO format. Maps to `Date Target` in Entries. |
| 11 | `Date Is Range` | Checkbox | Maps to `Date Is Range` in Entries. |
| 12 | `Confidence Level` | Single select | Same options as Entries table. |
| 13 | `Summary` | Long text | Maps to `Summary` in Entries. |
| 14 | `Implications` | Long text | Maps to `Implications` in Entries. Optional on form. |
| 15 | `Tags Suggested` | Long text | Free text — submitter suggests tags, reviewer normalizes and enters as Multiple select in Entries. |
| 16 | `Hard Gate Self-Check` | Long text | Submitter pastes or answers the five hard-gate checklist questions. |
| 17 | `Quality Score Self-Assessment` | Long text | Submitter provides their four-dimension quality score with brief justification. |
| 18 | `Date Submitted` | Created time | Auto-set by Airtable. ISO format. |
| 19 | `Reviewer Decision` | Single select | Options: `approved`, `rejected`, `needs_info`. Reviewer-only. |
| 20 | `Reviewer Notes` | Long text | Reviewer's internal comments. Not shared with submitter unless the reviewer chooses to. |
| 21 | `Date Reviewed` | Date | Date the reviewer made their decision. ISO format. |
| 22 | `Promoted to Entries` | Checkbox | Checked by the reviewer after the record has been manually entered into the Entries table. |

---

### 4.3 Review Workflow

The following steps describe how a submission moves from Pending Submissions to the Entries table.

**Step 1 — Submission received.** A public submitter completes the Airtable Form. A new record is created automatically in Pending Submissions. The Airtable automation (Section 6, Automation 1) sends an email notification to the founding editor.

**Step 2 — Initial triage.** The founding editor opens the "Pending Review" view in the Entries table (or directly views the Pending Submissions table). The founding editor reads the submission and checks:
- Does the Source URL resolve to an institution-published document?
- Does the entry meet all five hard gate criteria?
- Is the Summary written in neutral language?

**Step 3 — Decision.** The founding editor sets `Reviewer Decision` to one of three values:
- `approved` — the entry meets all criteria and is ready to be promoted.
- `rejected` — the entry fails one or more mandatory criteria. The founding editor records the specific failure in `Reviewer Notes`. If the submitter provided an email address, the founding editor may optionally send a brief explanation.
- `needs_info` — the entry is promising but requires clarification (e.g., a better source URL, a corrected date). The founding editor records the specific question in `Reviewer Notes` and contacts the submitter.

**Step 4 — Promotion (approved entries only).** For approved entries, the founding editor manually creates a new record in the Entries table, copying field values from the Pending Submissions record. During this step, the founding editor:
- Assigns the `Slug` field value (generates the Entry ID).
- Sets `Submission Source` to `web_form`.
- Sets `Status` to `active`.
- Normalizes the Summary if needed.
- Converts the free-text `Tags Suggested` value into proper Multiple select `Tags` entries.
- Enters the `Quality Score`.
- Adds `Implications` if the submitter did not include them and the cross-sphere relevance warrants it.

**Step 5 — Publishing.** After all fields are verified, the founding editor sets `Published` to checked. The Airtable automation (Section 6, Automation 2) triggers the Softr webhook.

**Step 6 — Mark promoted.** The founding editor checks `Promoted to Entries` in the Pending Submissions record. This closes the record in the review queue.

**Do not delete records from Pending Submissions**, regardless of outcome. The table serves as a permanent audit trail of all received submissions, including rejected ones.

---

## Section 5 — Submission Form Configuration

### 5.1 Creating the Form

In the Entries table, click **+ Add view** and select **Form**. Name the form: **Submit an Entry to Kairos**.

### 5.2 Form Introductory Text

Configure the form's title and description fields as follows.

**Form title:** Submit a Commitment Entry to Kairos

**Form description (paste exactly):**

> Kairos is a community-maintained timeline of publicly announced institutional commitments. Every entry must be sourced, time-bound, and forward-facing — this is not a predictions platform.
>
> Before submitting, please read the full contribution guidelines at: **[link to CONTRIBUTING.md on GitHub]**
>
> **Your submission must meet all five criteria to be accepted:**
> 1. A named institution making the commitment about itself.
> 2. A primary source — a link to the institution's own publication (not a journalist article).
> 3. A specific timeframe the institution itself stated.
> 4. A target date within five years from today.
> 5. Consequential scope — meaningful at the institutional or systemic level.
>
> Submissions are reviewed by the founding editor. Review typically takes 5–10 business days. You will receive a response at the email address you provide if your submission needs clarification or is rejected with explanation.
>
> By submitting, you agree that your contribution is licensed under Creative Commons Attribution 4.0 International (CC BY 4.0).

---

### 5.3 Field Order and Configuration on the Form

Configure the fields to appear in the following order. For each field, the label and help text to enter in the form builder are specified.

---

**Field 1: Your Name**
- Airtable source field: `Submitter Name`
- Label: `Your name or pseudonym`
- Help text: `How you would like to be credited if your entry is accepted. You may use a pseudonym.`
- Required: Yes

---

**Field 2: Your Email Address**
- Airtable source field: `Submitter Email`
- Label: `Your email address`
- Help text: `Used only to follow up if your submission needs clarification or if it is accepted. Not published.`
- Required: No (encourage but do not require — anonymous submissions are permitted)

---

**Field 3: Entry Title**
- Airtable source field: `Submission Title`
- Label: `Entry title`
- Help text: `A short, plain-language title for the commitment. 15 words or fewer. Example: "EU AI Act: High-Risk AI System Compliance Deadline"`
- Required: Yes

---

**Field 4: Institution**
- Airtable source field: `Institution`
- Label: `Institution name`
- Help text: `The full official name of the organization making this commitment about itself. Example: "European Union" or "Microsoft Corporation"`
- Required: Yes

---

**Field 5: Source URL**
- Airtable source field: `Source URL`
- Label: `Primary source URL`
- Help text: `A direct link to the institution's own publication — legislative text, IR filing, official press release, or official strategy document. Journalist articles do not qualify. If you found the commitment via a news article, follow the link in the article back to the original institution document and paste that URL here.`
- Required: Yes

---

**Field 6: Source Type**
- Airtable source field: `Source Type`
- Label: `What type of source is this?`
- Help text: `Select the type that best describes the primary source document you linked above.`
- Required: Yes

---

**Field 7: Sphere**
- Airtable source field: `Sphere`
- Label: `Which Kairos sphere does this entry belong to?`
- Help text: `Select the sphere that best fits the domain of this commitment. Enterprise Technology & AI covers corporate AI and product timelines. Regulation & Policy covers legislation and regulatory deadlines. Economic & Investment Signals covers capital allocation and fund commitments. Health & Biotech covers clinical and public health timelines. The four remaining spheres (Climate, Infrastructure, Workforce, Space) are planned — contributions welcome.`
- Required: Yes

---

**Field 8: Sector**
- Airtable source field: `Sector`
- Label: `Sector (sub-domain)`
- Help text: `A short, specific sub-domain within the sphere. Use lowercase with underscores. Examples: health_ai, autonomous_vehicles, grid_infrastructure, foundation_models, pharmaceutical_development`
- Required: Yes

---

**Field 9: Date Announced**
- Airtable source field: `Date Announced`
- Label: `Date announced`
- Help text: `The date this commitment was publicly announced by the institution. If this is a date range, enter the range start date here.`
- Required: Yes

---

**Field 10: Date Target**
- Airtable source field: `Date Target`
- Label: `Target date`
- Help text: `The deadline or target date the institution itself attached to this commitment. Must be within five years from today. If this is a date range, enter the range end date here.`
- Required: Yes

---

**Field 11: Date Is Range**
- Airtable source field: `Date Is Range`
- Label: `This commitment specifies a date range, not a single date`
- Help text: `Check this box if the institution stated a range (e.g., "between 2025 and 2028"). Leave unchecked if the institution named a single target date.`
- Required: No (checkbox)

---

**Field 12: Confidence Level**
- Airtable source field: `Confidence Level`
- Label: `Confidence level`
- Help text: `How firmly did the institution commit? "Confirmed" = obligatory language (will, shall, requires). "Expected" = the institution is legally required to comply by enacted regulation. "Announced" = intentional language (plans to, intends to, is targeting). "Speculative" = aspirational language (hopes to, aims to, is exploring).`
- Required: Yes

---

**Field 13: Summary**
- Airtable source field: `Summary`
- Label: `Summary`
- Help text: `Two to four sentences in plain, neutral language describing what the institution committed to, by when, and why it is consequential. Write for a non-specialist reader. Do not editorialize — describe, do not assess. Example: "The EU AI Act requires all high-risk AI systems deployed within the EU to comply with its requirements by August 2, 2026. High-risk system operators must implement risk management systems, maintain technical documentation, ensure human oversight, and register in the EU database."`
- Required: Yes

---

**Field 14: Implications**
- Airtable source field: `Implications`
- Label: `Implications for other spheres (optional)`
- Help text: `One to three sentences describing downstream consequences for other sectors or institutional domains. If this commitment creates constraints or opportunities for actors in a different sphere — for example, a regulatory deadline that affects enterprise procurement timelines — describe the mechanism here. Leave blank if you are unsure.`
- Required: No

---

**Field 15: Tags Suggested**
- Airtable source field: `Tags Suggested`
- Label: `Suggested tags`
- Help text: `List two to eight short descriptive tags separated by commas. Use lowercase with underscores. Examples: eu_ai_act, compliance_deadline, artificial_intelligence, health_ai. Your suggested tags will be reviewed and normalized before publication.`
- Required: Yes

---

**Field 16: Hard Gate Self-Check**
- Airtable source field: `Hard Gate Self-Check`
- Label: `Hard gate checklist — please answer Yes or No to each question`
- Help text: `Copy and complete the checklist below before submitting:
1. Named institution: Does this entry name a specific institution making a commitment about itself? (Yes/No)
2. Primary source: Does your Source URL link directly to a document published by the named institution? (Yes/No)
3. Specific timeframe: Does the target date reflect a date the institution itself stated? (Yes/No)
4. Forward-facing: Does the target date fall within five years from today? (Yes/No)
5. Consequential scope: Would a well-informed journalist covering this domain consider this commitment worth noting in a trend piece? (Yes/No)`
- Required: Yes

---

**Field 17: Quality Score Self-Assessment**
- Airtable source field: `Quality Score Self-Assessment`
- Label: `Quality score self-assessment (optional but helpful)`
- Help text: `Rate the entry on each of the four dimensions from CONTRIBUTING.md (1–3 each, maximum 12 total). Format: "Source authority: X/3 — [one-line justification]. Confidence level: X/3 — [justification]. Cross-sphere relevance: X/3 — [justification]. Audience legibility: X/3 — [justification]. Total: X/12." Leave blank if you have not read the scoring rubric.`
- Required: No

---

### 5.4 Form Submission Settings

- **Submit button label:** `Submit Entry`
- **Post-submission message:** `Thank you for your submission. Kairos entries are reviewed by the founding editor, typically within 5–10 business days. If your submission needs clarification, you will be contacted at the email address you provided. Accepted entries will appear on the timeline after review and publication.`
- **Allow resubmission:** Yes (do not lock form after submission)
- **Form access:** Public (no login required)

---

## Section 6 — Automation Recommendations

### Automation 1: New Submission Notification

**Trigger:** When a record is created in the **Pending Submissions** table.

**Action:** Send an email notification to the founding editor.

**Configuration steps:**

1. In the Kairos base, click the **Automations** tab (bolt icon, top right).
2. Click **+ Create automation**.
3. Name the automation: `New Submission — Notify Founding Editor`
4. Set trigger: **When a record is created**
5. Select table: **Pending Submissions**
6. Add action: **Send an email**
7. Configure the email:
   - **To:** [founding editor's email address]
   - **Subject:** `New Kairos Submission: {Submission Title}`
   - **Body:**

```
A new entry has been submitted to Kairos for review.

Title: {Submission Title}
Institution: {Institution}
Sphere: {Sphere}
Date Target: {Date Target}
Source URL: {Source URL}
Submitted: {Date Submitted}
Submitter: {Submitter Name} ({Submitter Email})

Review this submission in Airtable:
[Link to Pending Submissions table]

Remember to check the Pending Review view in the Entries table for your review queue.
```

8. Click **Turn on automation**.

**Note:** Test this automation by submitting a test entry through the form after configuration. Confirm the email arrives before publicizing the form link.

---

### Automation 2: Publish Webhook to Softr

**Trigger:** When a record is updated in the **Entries** table such that `Published` changes to checked (true).

**Action:** Send a POST request to the Softr webhook endpoint to trigger a data refresh on the timeline view.

**Configuration steps:**

1. Click **+ Create automation**.
2. Name the automation: `Entry Published — Trigger Softr Refresh`
3. Set trigger: **When a record is updated**
4. Select table: **Entries**
5. Select field to watch: **Published**
6. Add condition: **Run when `Published` is checked (true)**
7. Add action: **Run a script** (or **Send a webhook** if available in your Airtable plan)

**If using the webhook action:**
- **URL:** [Your Softr webhook URL — retrieved from Softr dashboard under Settings > Integrations > Airtable]
- **Method:** POST
- **Body:** `{ "action": "refresh", "source": "airtable_publish" }`
- **Headers:** `Content-Type: application/json`

**If using the script action (Airtable Scripting extension):**

```javascript
const webhookUrl = '[YOUR SOFTR WEBHOOK URL]';

const response = await fetch(webhookUrl, {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    action: 'refresh',
    source: 'airtable_publish',
    timestamp: new Date().toISOString()
  })
});

if (response.ok) {
  console.log('Softr refresh triggered successfully.');
} else {
  console.error('Webhook failed with status:', response.status);
}
```

8. Click **Turn on automation**.

**Note:** The Softr webhook URL is available in your Softr app's settings. If you have not yet configured a Softr app, set up the webhook connection after launching the Softr front-end. The automation can be configured now with a placeholder URL and updated when Softr is ready.

---

## Section 7 — Weekly Export Workflow

### 7.1 Overview

Once per week (or whenever a batch of new entries has been published), the founding editor exports the Timeline Export view from Airtable, converts it from CSV to structured JSON, organizes the output into sphere folders matching the `/data/{sphere_id}/` structure in the GitHub repository, and commits the updated files. This workflow keeps the GitHub repository — the canonical open-source dataset — synchronized with the Airtable CMS.

### 7.2 Step-by-Step Export Instructions

**Step 1 — Navigate to the Timeline Export view.**
In the Entries table, select the **Timeline Export** view from the view sidebar. Confirm that only published entries are visible and that Internal Notes, Slug, Quality Score, Submission Source, and Published fields are hidden.

**Step 2 — Export as CSV.**
Click the **grid icon** in the top-left of the view (or use the toolbar menu) → **Download CSV**. Airtable will download a file named something like `Kairos — Primary Database-Entries-Timeline Export.csv`. Rename it to `kairos_export.csv` and move it to your local working directory for the export script.

**Step 3 — Run the Python conversion script.**
Open a terminal, navigate to the working directory containing `kairos_export.csv`, and run:

```
python3 kairos_export.py
```

The script (provided in full below) reads the CSV, converts each row to the Kairos JSON schema format, writes individual `.json` files into `/data/{sphere_id}/` subdirectories, and prints a summary of files written.

**Step 4 — Review the output.**
Open several generated JSON files and verify that field values look correct: dates are in ISO format, tags are arrays, boolean fields (Date Is Range, Has Convergences) are true/false (not "true"/"false" strings), and Entry IDs are correctly formed.

**Step 5 — Commit to GitHub.**
```
cd /path/to/kairos-repo
git status
git add data/
git commit -m "Weekly export: add/update entries from Airtable [YYYY-MM-DD]"
git push origin main
```

---

### 7.3 Python Export Script

Save the following script as `kairos_export.py` in the same directory as `kairos_export.csv`. The script requires Python 3.7+ and no external dependencies beyond the standard library.

```python
#!/usr/bin/env python3
"""
kairos_export.py
Converts a Kairos Airtable CSV export (Timeline Export view) into
individual JSON files organized by sphere under /data/{sphere_id}/.

Usage:
    python3 kairos_export.py

Expects kairos_export.csv in the current working directory.
Writes output to ./data/{sphere_id}/{entry_id}.json
"""

import csv
import json
import os
import sys
from pathlib import Path

# ------------------------------------------------------------------ #
# Configuration
# ------------------------------------------------------------------ #

INPUT_FILE = "kairos_export.csv"
OUTPUT_DIR = Path("data")

# Maps the Sphere display name (as it appears in Airtable's linked
# record export) to the sphere_id used in folder paths and Entry IDs.
# Update these if Sphere Reference display names change.
SPHERE_ID_MAP = {
    "Enterprise Technology & AI": "tech",
    "Regulation & Policy": "regulation",
    "Economic & Investment Signals": "economic",
    "Health & Biotech": "health",
    "Climate & Energy Transition": "climate",
    "Infrastructure & Built Environment": "infrastructure",
    "Workforce & Labor": "workforce",
    "Space & Defense": "space",
}

# Fields to exclude entirely from the JSON output.
# These should never appear in the public dataset.
EXCLUDED_FIELDS = {
    "Internal Notes",
    "Slug",
    "Quality Score",
    "Submission Source",
    "Published",
    "Date Added",
    "Last Updated",
    "Submitter Name",
    "Submitter Email",
}

# Fields that should be parsed as lists (comma-separated in CSV export).
LIST_FIELDS = {"Tags", "Child Entry IDs"}

# Fields that should be parsed as booleans.
# Airtable exports checkboxes as "" (unchecked) or "checked" (checked).
BOOLEAN_FIELDS = {"Date Is Range", "Has Convergences"}

# Fields that should be omitted from output if empty.
OPTIONAL_FIELDS = {
    "Implications",
    "Parent Entry ID",
    "Child Entry IDs",
    "Has Convergences",
    "Date Is Range",
}

# ------------------------------------------------------------------ #
# Field name to JSON key mapping
# Converts Airtable display names to JSON schema keys.
# ------------------------------------------------------------------ #

FIELD_KEY_MAP = {
    "Entry ID": "id",
    "Title": "title",
    "Institution": "institution",
    "Source URL": "source_url",
    "Source Type": "source_type",
    "Sphere": "sphere",
    "Sphere ID": "sphere_id",
    "Sector": "sector",
    "Date Announced": "date_announced",
    "Date Target": "date_target",
    "Date Is Range": "date_range",
    "Confidence Level": "confidence_level",
    "Status": "status",
    "Summary": "summary",
    "Implications": "implications",
    "Tags": "tags",
    "Parent Entry ID": "parent_entry_id",
    "Child Entry IDs": "child_entry_ids",
    "Has Convergences": "has_convergences",
}

# ------------------------------------------------------------------ #
# Helper functions
# ------------------------------------------------------------------ #

def parse_boolean(value: str) -> bool:
    """Convert Airtable checkbox export value to Python bool."""
    return value.strip().lower() in ("checked", "true", "1", "yes")


def parse_list(value: str) -> list:
    """Convert a comma-separated string to a list of stripped strings."""
    if not value.strip():
        return []
    return [item.strip() for item in value.split(",") if item.strip()]


def parse_field(field_name: str, value: str):
    """Parse a CSV field value into the appropriate Python type."""
    if field_name in BOOLEAN_FIELDS:
        return parse_boolean(value)
    if field_name in LIST_FIELDS:
        return parse_list(value)
    return value.strip() if value else None


def get_sphere_id(sphere_display_name: str) -> str:
    """Resolve sphere display name to sphere_id. Falls back to lowercase."""
    return SPHERE_ID_MAP.get(
        sphere_display_name.strip(),
        sphere_display_name.strip().lower().replace(" ", "_")
    )


def build_entry(row: dict) -> dict:
    """Convert a CSV row dict into a Kairos JSON entry dict."""
    entry = {}

    for field_name, value in row.items():
        # Skip excluded fields
        if field_name in EXCLUDED_FIELDS:
            continue

        # Skip fields not in the key map (unrecognized columns)
        if field_name not in FIELD_KEY_MAP:
            continue

        json_key = FIELD_KEY_MAP[field_name]
        parsed = parse_field(field_name, value)

        # Skip optional fields that are empty
        if field_name in OPTIONAL_FIELDS:
            if parsed is None or parsed == "" or parsed == [] or parsed is False:
                continue

        entry[json_key] = parsed

    # Normalize sphere field: Airtable linked record exports the
    # display name; replace with the sphere_id for JSON output.
    if "sphere" in entry:
        sphere_display = entry["sphere"]
        entry["sphere"] = get_sphere_id(sphere_display)

    # Remove sphere_id helper field from output (used only for
    # path resolution; it is redundant with the sphere field value).
    sphere_id = entry.pop("sphere_id", entry.get("sphere", "unknown"))

    # Add empty revision_history array for completeness.
    # GitHub maintainers populate this field when status changes.
    if "revision_history" not in entry:
        entry["revision_history"] = []

    return entry, sphere_id


def write_entry(entry: dict, sphere_id: str) -> Path:
    """Write a single entry dict to its output JSON file."""
    entry_id = entry.get("id")
    if not entry_id:
        raise ValueError(f"Entry is missing an 'id' field: {entry.get('title', '[no title]')}")

    output_path = OUTPUT_DIR / sphere_id / f"{entry_id}.json"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(entry, f, indent=2, ensure_ascii=False)

    return output_path


# ------------------------------------------------------------------ #
# Main
# ------------------------------------------------------------------ #

def main():
    if not os.path.exists(INPUT_FILE):
        print(f"Error: Input file '{INPUT_FILE}' not found in current directory.")
        print(f"Current directory: {os.getcwd()}")
        sys.exit(1)

    written = []
    skipped = []

    with open(INPUT_FILE, newline="", encoding="utf-8-sig") as csvfile:
        reader = csv.DictReader(csvfile)

        for i, row in enumerate(reader, start=1):
            try:
                entry, sphere_id = build_entry(row)

                if not entry.get("id"):
                    print(f"  [SKIP] Row {i}: No Entry ID generated. "
                          f"Title: '{row.get('Title', '[none]')}' — "
                          f"check Slug, Sphere, and Date Announced fields.")
                    skipped.append(row.get("Title", f"row_{i}"))
                    continue

                output_path = write_entry(entry, sphere_id)
                written.append(str(output_path))
                print(f"  [OK]   {output_path}")

            except Exception as e:
                title = row.get("Title", f"row_{i}")
                print(f"  [ERR]  Row {i} ('{title}'): {e}")
                skipped.append(title)

    print()
    print(f"Export complete.")
    print(f"  Files written: {len(written)}")
    print(f"  Rows skipped:  {len(skipped)}")

    if skipped:
        print()
        print("Skipped entries (review before committing):")
        for title in skipped:
            print(f"  - {title}")

    print()
    print("Next steps:")
    print("  1. Review generated JSON files in ./data/")
    print("  2. Spot-check dates, tags (should be arrays), and booleans.")
    print("  3. git add data/ && git commit -m 'Weekly export: [date]'")
    print("  4. git push origin main")


if __name__ == "__main__":
    main()
```

---

### 7.4 Script Notes

**Sphere name resolution.** The script uses `SPHERE_ID_MAP` to convert Airtable's linked record display names (e.g., "Regulation & Policy") to sphere IDs (e.g., `regulation`). If the Sphere Reference table display names are changed at any point, update `SPHERE_ID_MAP` in the script accordingly.

**Missing Entry IDs.** If any entry is missing an Entry ID in the export (because the Slug, Sphere, or Date Announced fields are empty in Airtable), the script skips that row and prints a warning. Resolve these in Airtable before committing.

**Idempotency.** The script overwrites existing JSON files with the same Entry ID on every run. This is intentional — it ensures that revisions and status changes made in Airtable are reflected in the GitHub dataset on the next export. It does not delete files for entries that have been unpublished in Airtable. If an entry is unpublished (Published unchecked), it will no longer appear in the Timeline Export view CSV, so its JSON file in the repository will not be updated — but it will also not be deleted automatically. Manually delete the corresponding JSON file from the repository if a published entry is permanently removed.

**Character encoding.** The script uses `utf-8-sig` encoding when reading the CSV to handle the byte-order mark (BOM) that Airtable sometimes prepends to CSV exports on Windows.

**Revision history.** The script always adds an empty `revision_history` array to exported JSON files. For entries whose status has changed, revision history objects must be added manually to the JSON file in the GitHub repository (or maintained as a separate merge from the Revision Log table export). The Revision Log table is not automatically included in this export — see below.

---

### 7.5 Optional: Exporting the Revision Log

To export revision history entries and merge them into the appropriate JSON files, perform a separate CSV export of the Revision Log table and use the following extension to the script. This step is optional on the weekly cadence but recommended whenever entries with `slipped`, `revised`, or `abandoned` status are present.

Add a second pass to `kairos_export.py` that reads `kairos_revision_log.csv` (exported separately from the Revision Log table) and appends revision history objects to the matching JSON files in `/data/`:

```python
def merge_revision_log(revision_log_file: str = "kairos_revision_log.csv"):
    """
    Optional second pass: merge revision log entries into existing
    JSON files. Run after the main export has written all entry files.
    """
    if not os.path.exists(revision_log_file):
        print(f"No revision log file found at '{revision_log_file}' — skipping.")
        return

    # Group revision records by Entry ID
    revisions_by_entry = {}
    with open(revision_log_file, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            entry_id = row.get("Entry ID", "").strip()
            if not entry_id:
                continue
            if entry_id not in revisions_by_entry:
                revisions_by_entry[entry_id] = []
            revisions_by_entry[entry_id].append({
                "date": row.get("Date", "").strip(),
                "source_url": row.get("Source URL", "").strip(),
                "previous_status": row.get("Previous Status", "").strip(),
                "new_status": row.get("New Status", "").strip(),
                "note": row.get("Note", "").strip(),
            })

    # Merge into existing JSON files
    merged = 0
    for entry_id, revisions in revisions_by_entry.items():
        # Find the file across all sphere subdirectories
        matches = list(OUTPUT_DIR.glob(f"**/{entry_id}.json"))
        if not matches:
            print(f"  [WARN] Revision log references unknown entry: {entry_id}")
            continue
        filepath = matches[0]
        with open(filepath, "r", encoding="utf-8") as f:
            entry = json.load(f)
        entry["revision_history"] = revisions
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(entry, f, indent=2, ensure_ascii=False)
        merged += 1
        print(f"  [REV]  Merged {len(revisions)} revision(s) into {filepath}")

    print(f"Revision log merge complete. Entries updated: {merged}")
```

Call `merge_revision_log()` at the end of `main()` if the revision log export file is present.

---

*This specification is version 1.0. It should be treated as a living document — update it when fields are added, views are reconfigured, or the export workflow changes. Version history is maintained in the Kairos GitHub repository commit log.*
