# Kairos Data Schema

This document is the authoritative technical reference for the Kairos entry schema. It covers every field in full, including type, required/optional status, allowed values for enum fields, and a one-line description. It also includes fully worked examples for a base entry, a child entry, and a convergence annotation.

---

## Field Reference Table

### Root Entry Object

| Field | Type | Required | Allowed Values | Description |
|---|---|---|---|---|
| `id` | string | Required | Format: `{sphere_id}-{YYYYMMDD}-{slug}` | Unique identifier for the entry. The date segment is the `date_announced` value. Slug is lowercase, hyphenated. Example: `regulation-20240513-eu-ai-act-compliance` |
| `title` | string | Required | Free text, ≤ 15 words | Short plain-language title of the commitment. Should be legible to a non-specialist without the summary. |
| `institution` | string | Required | Free text | Full legal or official name of the institution making the commitment. Do not abbreviate on first use. |
| `source_url` | string | Required | Valid URL | Direct link to the primary source document published by the named institution. Must resolve to an institution-published document. |
| `source_type` | string (enum) | Required | See enum values below | Classification of the type of primary source document. |
| `sphere` | string (enum) | Required | See enum values below | The Kairos sphere this entry belongs to. Determines the data folder path. |
| `sector` | string | Required | Free text, lowercase with underscores | Sub-domain within the sphere. Should be consistent with existing entries for the same sector. Examples: `financial_services`, `health_ai`, `autonomous_vehicles`, `grid_infrastructure`, `foundation_models` |
| `date_announced` | string | Required | ISO 8601: `YYYY-MM-DD` | The date the commitment was publicly announced by the institution. If a range, this is the range start date. |
| `date_target` | string | Required | ISO 8601: `YYYY-MM-DD` | The target date the institution has attached to the commitment. If a range, this is the range end date. |
| `confidence_level` | string (enum) | Required | See enum values below | The degree of conditionality in the institution's language about this commitment. |
| `status` | string (enum) | Required | See enum values below | Current status of the commitment as of the most recent revision. |
| `summary` | string | Required | Free text, 1–3 sentences | Plain-language description of what the institution committed to and why it is consequential. Written for a non-specialist audience. |
| `tags` | array of strings | Required | Lowercase, underscores; 2–8 items | Descriptive tags for search and filtering. |
| `implications` | string | Optional | Free text, 1–3 sentences | Downstream consequences for other spheres or actors. Required if cross-sphere relevance score is 2 or 3. |
| `date_range` | boolean | Optional | `true` or `false` | Set to `true` if the institution specified a date range rather than a single target date. When `true`, `date_announced` holds the range start and `date_target` holds the range end. Omit if not applicable. |
| `revision_history` | array of objects | Optional | See revision object structure below | Chronological log of all status changes and material updates. Maintained by project maintainers. Do not populate on initial submission. |
| `child_entry_ids` | array of strings | Optional | Array of valid entry ID strings | IDs of entries that are downstream consequences or sector-specific sub-components of this entry. |
| `parent_entry_id` | string | Optional | Valid entry ID string | ID of the entry this entry is a downstream consequence or sector-specific sub-component of. |

---

### Enum: `source_type`

| Value | Description |
|---|---|
| `corporate_roadmap` | Official product roadmap, technology strategy document, or corporate plan published by the institution |
| `regulatory_text` | Legislative text, enacted regulation, official regulatory ruling, or government gazette entry |
| `government_commitment` | Official government program document, national strategy publication, or publicly committed government initiative that is not yet binding law |
| `research_milestone` | Officially published research program milestone, clinical trial registration, or institutional science roadmap |
| `investment_announcement` | Official fund announcement, capital allocation commitment, IR disclosure, or SEC filing containing a forward-facing investment commitment |
| `standards_body` | Official publication from a recognized standards body (e.g., ISO, IEEE, NIST, W3C) establishing a timeline for standard adoption or deprecation |

---

### Enum: `sphere`

| Value | Display Name | Status |
|---|---|---|
| `tech` | Enterprise Technology & AI | Active at launch |
| `regulation` | Regulation & Policy | Active at launch |
| `economic` | Economic & Investment Signals | Active at launch |
| `health` | Health & Biotech | Active at launch |
| `climate` | Climate & Energy Transition | Planned |
| `infrastructure` | Infrastructure & Built Environment | Planned |
| `workforce` | Workforce & Labor | Planned |
| `space` | Space & Defense | Planned |

---

### Enum: `confidence_level`

| Value | Description | Corresponds to Quality Score |
|---|---|---|
| `confirmed` | The commitment is stated in obligatory language: "will," "shall," "requires," "mandates." Or the commitment is a legal obligation imposed on the institution by enacted law or regulation. | Score 3 (Source authority) |
| `expected` | The institution is subject to a regulatory or structural obligation that effectively commits it to action, but has not yet made its own forward-facing statement in obligatory language. | Score 2–3 depending on context |
| `announced` | The commitment is stated in intentional language: "plans to," "intends to," "is targeting," "has committed to." | Score 2 (Confidence level) |
| `speculative` | The commitment is stated in aspirational or conditional language: "hopes to," "aims to," "is exploring," "is considering." | Score 1 (Confidence level) |

---

### Enum: `status`

| Value | Description |
|---|---|
| `active` | The commitment stands as announced. No material revision has been made public. |
| `slipped` | The institution has publicly indicated the original target date will not be met. The commitment itself is not abandoned but the timeline has moved. |
| `revised` | The commitment has been materially changed — scope, timeline, or terms — and the revision is documented in `revision_history`. |
| `abandoned` | The institution has publicly indicated it is no longer pursuing the commitment. |
| `completed` | The institution has publicly confirmed the commitment was fulfilled. |

---

### Revision History Object Structure

Each object in the `revision_history` array must contain the following fields:

| Field | Type | Description |
|---|---|---|
| `date` | string (ISO 8601) | Date the revision was logged in the Kairos dataset |
| `source_url` | string | URL of the document or announcement that triggered the status change |
| `previous_status` | string (enum) | The `status` value before this revision |
| `new_status` | string (enum) | The `status` value after this revision |
| `note` | string | One to two plain-language sentences describing what changed and what the new source says |

---

### Convergence Annotation Object Structure

Convergence annotations are stored separately from base entries. The folder path for convergence annotations is `/data/convergence/{annotation_id}.json`.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | Required | Format: `convergence-{YYYYMMDD}-{slug}`. Date is the submission date. |
| `entry_ids` | array of strings | Required | Array of at least two valid Kairos entry IDs. Both entries must exist in the dataset at time of submission. |
| `time_window_start` | string (ISO 8601) | Required | Start of the time window during which the convergence is relevant. Must overlap with at least one referenced entry's `date_target`. |
| `time_window_end` | string (ISO 8601) | Required | End of the time window during which the convergence is relevant. |
| `mechanism` | string | Required | Two to five plain-language sentences explaining specifically how the referenced commitments interact. Must articulate a causal or structural relationship, not merely co-occurrence. |
| `contributor` | string | Required | GitHub username or pseudonym of the contributor. Convergence annotations are attributed. |
| `status` | string (enum) | Required | One of: `proposed`, `community_endorsed`, `disputed`, `archived` |
| `date_submitted` | string (ISO 8601) | Required | Date the annotation was first submitted. |
| `pr_url` | string | Optional | URL of the GitHub PR through which this annotation was submitted or discussed. |

---

## Folder Structure

All data files are organized by sphere under the `/data/` directory. Each entry is a single JSON file named by its entry ID.

```
/data/
  tech/
    tech-20240115-openai-gpt5-release.json
    tech-20250310-google-gemini-enterprise.json
  regulation/
    regulation-20240513-eu-ai-act-compliance.json
    regulation-20260802-eu-ai-act-high-risk.json
  economic/
    economic-20240901-blackrock-climate-allocation.json
  health/
    health-20260802-eu-ai-act-health-ai-compliance.json
  climate/
    (planned — contributions welcome)
  infrastructure/
    (planned — contributions welcome)
  workforce/
    (planned — contributions welcome)
  space/
    (planned — contributions welcome)
  convergence/
    convergence-20260101-eu-ai-act-health-procurement.json
```

Sphere folder names must match the `sphere` enum values exactly. Entry files must be named with the full entry ID followed by `.json`.

---

## Worked Example: Base Entry

The following is a fully worked example using the EU AI Act high-risk AI system compliance deadline. This entry represents a `confirmed` regulatory commitment with an explicit deadline of August 2, 2026.

**File path:** `/data/regulation/regulation-20240513-eu-ai-act-high-risk-compliance.json`

```json
{
  "id": "regulation-20240513-eu-ai-act-high-risk-compliance",
  "title": "EU AI Act: High-Risk AI System Compliance Deadline",
  "institution": "European Union",
  "source_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32024R1689",
  "source_type": "regulatory_text",
  "sphere": "regulation",
  "sector": "artificial_intelligence",
  "date_announced": "2024-05-13",
  "date_target": "2026-08-02",
  "confidence_level": "confirmed",
  "status": "active",
  "summary": "The EU AI Act, published in the Official Journal of the European Union on July 12, 2024, requires all high-risk AI systems — including those used in employment, education, critical infrastructure, and law enforcement — to comply with the Act's requirements by August 2, 2026. High-risk system operators must implement risk management systems, maintain technical documentation, ensure human oversight, and register in the EU database for high-risk AI systems.",
  "implications": "This deadline creates a hard procurement and deployment constraint for enterprise AI vendors selling into EU markets, and establishes the first binding compliance framework for AI systems used in clinical decision support and diagnostic tools in the health sector. Non-EU vendors seeking EU market access must also comply, making this a de facto global compliance event for large AI deployments.",
  "tags": [
    "eu_ai_act",
    "high_risk_ai",
    "compliance_deadline",
    "artificial_intelligence",
    "regulation",
    "european_union",
    "enterprise_ai"
  ],
  "child_entry_ids": [
    "health-20260802-eu-ai-act-health-ai-compliance"
  ],
  "revision_history": []
}
```

---

## Worked Example: Child Entry

The following child entry is linked to the EU AI Act base entry above. It documents the sector-specific implications for health AI systems and is filed under the `health` sphere.

**File path:** `/data/health/health-20260802-eu-ai-act-health-ai-compliance.json`

```json
{
  "id": "health-20260802-eu-ai-act-health-ai-compliance",
  "title": "EU AI Act: Health AI High-Risk Compliance Deadline",
  "institution": "European Union",
  "source_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32024R1689",
  "source_type": "regulatory_text",
  "sphere": "health",
  "sector": "health_ai",
  "date_announced": "2024-05-13",
  "date_target": "2026-08-02",
  "confidence_level": "confirmed",
  "status": "active",
  "summary": "AI systems used in clinical decision support, diagnostic imaging, and patient triage are classified as high-risk under Annex III of the EU AI Act. As of August 2, 2026, all such systems deployed within the EU must comply with Article 9 risk management requirements, Article 10 data governance standards, Article 13 transparency obligations, and Article 14 human oversight provisions. Hospitals, health systems, and AI vendors supplying clinical AI tools to EU markets are all subject to this deadline.",
  "implications": "Hospitals and health systems procuring AI-assisted diagnostic tools must audit existing deployments against Act requirements before August 2026, or face enforcement risk. This may accelerate or delay enterprise AI procurement cycles across EU health systems depending on vendor readiness.",
  "tags": [
    "eu_ai_act",
    "health_ai",
    "clinical_decision_support",
    "diagnostic_ai",
    "compliance_deadline",
    "european_union",
    "regulation"
  ],
  "parent_entry_id": "regulation-20240513-eu-ai-act-high-risk-compliance",
  "revision_history": []
}
```

---

## Worked Example: Convergence Annotation

The following convergence annotation connects the EU AI Act health AI compliance deadline with a hypothetical institutional commitment from a major EU medical AI vendor to discontinue a legacy diagnostic product. It illustrates how a convergence annotation articulates a mechanism — not just co-occurrence.

**File path:** `/data/convergence/convergence-20260115-eu-ai-act-health-procurement-gap.json`

```json
{
  "id": "convergence-20260115-eu-ai-act-health-procurement-gap",
  "entry_ids": [
    "health-20260802-eu-ai-act-health-ai-compliance",
    "health-20251001-vendor-legacy-product-eol"
  ],
  "time_window_start": "2026-01-01",
  "time_window_end": "2026-12-31",
  "mechanism": "The EU AI Act's August 2, 2026 compliance deadline for high-risk health AI systems coincides with the announced end-of-life date for a widely deployed legacy diagnostic AI product. Health systems that have not completed migration to compliant alternatives by Q2 2026 face a choice between operating a non-compliant system or experiencing a gap in AI-assisted diagnostic capability. The convergence creates a compressed procurement and integration window for replacement products that are themselves required to demonstrate Act compliance prior to deployment — a condition that currently few products in the market have satisfied.",
  "contributor": "contributor-github-username",
  "status": "proposed",
  "date_submitted": "2026-01-15",
  "pr_url": "https://github.com/kairos-project/kairos/pull/142"
}
```

---

*This document is the canonical schema reference. In any conflict between this document and other project documentation, SCHEMA.md takes precedence for technical field specifications. For contribution process questions, see [CONTRIBUTING.md](./CONTRIBUTING.md).*
