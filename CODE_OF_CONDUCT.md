# Code of Conduct

This document governs behavior within the Kairos project — in pull requests, issues, discussion threads, the web submission form, and any other project space where contributors interact. It is a governing document, not a statement of aspiration. Violations are handled through the process described here.

---

## 1. The Purpose of This Document

Kairos exists to be useful. Its usefulness depends entirely on two properties: the accuracy of its data and the trustworthiness of its editorial process. Both properties are fragile. They can be undermined by poor sourcing, by advocacy dressed as documentation, by hostile review culture that discourages contributors, or by a founding editor who mistakes their own sense of importance for editorial authority.

This Code of Conduct is designed to protect against all of those failure modes.

---

## 2. Editorial Neutrality

### 2.1 The Standard

All written content contributed to Kairos — summaries, implications fields, revision notes, convergence annotation mechanisms, PR descriptions, and issue comments discussing specific entries — must be written in neutral, descriptive language. The standard is journalistic in the old sense: describe what happened, who did it, when, and to what stated end. Do not assess, celebrate, or condemn.

### 2.2 What Neutrality Requires in Practice

Neutral language describes the commitment: what the institution said it would do, by when, and in what terms.

Neutral language does not:
- Characterize the commitment as ambitious, overdue, inadequate, concerning, promising, or any other evaluative term.
- Imply that the institution is more or less likely to meet the commitment than the source documents indicate.
- Frame the commitment against an implied standard the contributor holds.
- Editorialize about the institution's motivations, past record, or credibility.

**Fails neutrality:** "In a long-overdue acknowledgment of its market dominance, Company X has finally committed to..."
**Passes neutrality:** "Company X announced a commitment to... by [date], citing [stated rationale from source]."

**Fails neutrality:** "The regulation falls well short of what experts believe is necessary to address..."
**Passes neutrality:** "The regulation requires [specific provisions] by [date]. The [institution] has noted that [any additional context from the source document]."

The distinction is between recording what an institution has committed to and rendering a verdict on whether that commitment is sufficient. Kairos does the former. It does not do the latter.

### 2.3 The Distinction Between Facts and Opinions

Disputed **facts** — whether a source says what a contributor claims, whether a deadline applies to a given institution, whether a commitment has been superseded — are resolved through sourcing. They have a right answer. Bring a source.

**Editorial opinions** — whether a commitment is bold enough, whether a regulation goes far enough, whether an institution deserves credit for its stated goals — are not permitted in base entries. They have no place in the dataset regardless of how widely shared or well-supported they might be in a given domain.

Convergence annotations are the one place where a form of structured argument is permitted, and even there the argument must be mechanistic — how two commitments interact structurally — not evaluative.

---

## 3. No Advocacy

### 3.1 The Rule

No entry, annotation, comment, or contribution to Kairos may advocate for or against any institution's stated commitment. This rule applies in both directions. An entry that promotes an institution's goals is as disqualifying as one that dismisses them.

Kairos is a record. It is not a platform for advancing a policy agenda, a technology philosophy, a competitive position, or a social movement. Contributors who wish to advocate for positions — including positions that are well-supported, widely shared, or correct — should do so through other channels. Not here.

### 3.2 Why This Rule Exists

The utility of Kairos rests on the perception that it is not working for any particular interest. The moment a contributor, a reviewer, or the founding editor begins selecting and framing entries to advance a viewpoint — even a viewpoint they are confident is right — the dataset becomes something other than a record. It becomes a curated argument. Curation for persuasion is incompatible with the project's core function.

### 3.3 What This Does Not Prohibit

This rule does not prohibit entries that document commitments contributors find objectionable. It does not prohibit entries about institutions whose policies contributors disagree with. The neutrality rule applies to how entries are written and the advocacy rule applies to why entries are submitted — not to which institutions are eligible for inclusion.

An entry about a commitment to expand fossil fuel infrastructure is as eligible as an entry about a commitment to phase it out, provided both meet the five mandatory criteria. The same sourcing standard, the same tone requirement, the same editorial neutrality applies to both.

---

## 4. PR Review Culture

### 4.1 What Good Review Looks Like

Pull request review is a technical and editorial function. Its purpose is to ensure that entries meet the criteria in [CONTRIBUTING.md](./CONTRIBUTING.md). Good review is specific, sourceable, and constructive.

Good review comments:
- Identify a specific field or criterion the reviewer believes the entry fails, with a brief explanation.
- Suggest a correction or ask a clarifying question.
- Point to a source or alternative source where relevant.
- Are proportionate to the issue: a missing comma does not require the same response as a failed primary source criterion.

### 4.2 What Is Not Permitted in Review

Review comments must not:
- Dismiss an entry because the reviewer finds the institution's commitment uninteresting, unimportant, or misguided.
- Characterize the contributor's motivation or judgment.
- Be sarcastic, dismissive, or contemptuous.
- Substitute the reviewer's opinion about the domain for the criteria in the contributing guidelines.

Rejecting an entry that meets all five mandatory criteria because the reviewer does not personally find it significant is a violation of this Code of Conduct. The criteria are the criteria. If a reviewer believes the criteria are wrong, the right response is to open a discussion about the criteria — not to apply a personal standard to an individual PR.

### 4.3 Appealing a Review Decision

If a contributor believes a PR has been rejected on grounds not supported by the contributing guidelines, they may open an issue labeled `review-appeal` describing the specific criterion the reviewer applied and why the contributor believes it was applied incorrectly. The founding editor will review appeals and publish a brief written response. Appeals are decided on the criteria, not on the merits of the underlying commitment.

---

## 5. The Founding Editor's Role

### 5.1 Architect, Not Arbiter

The founding editor's role is to maintain the structural integrity of the project: the schema, the criteria, the guidelines, the folder structure, the review process. The founding editor is responsible for the architecture of Kairos — not for deciding which commitments are interesting, important, or worth tracking.

The founding editor does not have editorial authority over content that meets the documented criteria. An entry that passes the five mandatory criteria and meets the quality scoring threshold is eligible for inclusion. The founding editor's personal view of the institution or the commitment is irrelevant.

### 5.2 IBM Disclosure

The founding editor is employed by IBM. IBM is an institution that may appear as a named actor in entries across multiple spheres. The founding editor **recuses from review decisions on any entry in which IBM is the named institution**. Recused entries are reviewed by a designated maintainer whose identity is disclosed in the PR. This policy is permanent and is not subject to override by the founding editor.

### 5.3 Structural Changes

The founding editor may propose structural changes to the schema, criteria, or guidelines. Structural changes are proposed as PRs to the relevant governing document, open for community comment for a minimum of fourteen days before being merged. No structural change takes effect without that comment window, except emergency corrections to factual errors in the schema.

---

## 6. Accuracy Disputes

### 6.1 The Process

If you believe an entry in Kairos contains inaccurate information — the source says something different from the summary, the date is wrong, the confidence level is miscoded, the institution named is incorrect — the correct response is:

1. Open an issue labeled `accuracy-dispute` on the GitHub repository.
2. In the issue, specify: the entry ID, the field you believe is inaccurate, what the field currently says, what you believe it should say, and a link to the source that supports your position.
3. Do not open a PR to edit the entry without first opening an issue. Silent corrections are not permitted.

Maintainers will review the dispute, assess the competing sources, and respond within fourteen days. If the dispute is upheld, the entry is updated and a revision history record is added per the policy in [CONTRIBUTING.md § Section 7](./CONTRIBUTING.md#section-7--revision-and-accountability-policy).

### 6.2 What an Accuracy Dispute Is Not

An accuracy dispute is about facts: what the source says, what the institution committed to, what the correct date is. It is not a mechanism for challenging entries because you believe the institution's commitment is misguided, because you believe the commitment is not significant, or because you disagree with the founding editor's structural decisions. Those concerns have other channels: PR discussion, issues labeled `criteria-discussion`, and the structural change process in Section 5.3.

### 6.3 Entries Are Not Deleted Due to Disputes

Entries are not removed from the dataset because they are disputed. Disputed entries are annotated with the dispute and held in the dataset while the dispute is resolved. If a dispute is upheld, the entry is corrected and the correction is logged. If a dispute is not upheld, the issue is closed with a brief explanation and the entry remains unchanged. Deletion is reserved for entries that were never eligible — entries that fail a mandatory criterion upon review, or that were submitted in bad faith.

---

## 7. Enforcement

### 7.1 Violations

Violations of this Code of Conduct include:
- Submitting an entry with fabricated or misrepresented sourcing.
- Writing advocacy, promotion, or condemnation into any entry field.
- Conducting PR review in a manner that is personal, dismissive, or outside the criteria.
- Attempting to delete or silently alter entries outside the documented process.
- Repeatedly submitting entries that fail mandatory criteria after the criteria have been explained.
- Harassing, threatening, or demeaning any contributor in any project space.

### 7.2 Consequences

Violations are handled in proportion to their severity and pattern. First violations that are clearly inadvertent result in a correction request with explanation. Repeated violations or violations involving deliberate misrepresentation result in removal from the contributor list and, where applicable, reversion of affected entries. Determinations are made by the founding editor in consultation with active maintainers. All enforcement decisions are documented in a public log.

### 7.3 Reporting

To report a violation, open an issue labeled `conduct-report` or, if you prefer privacy, email the founding editor directly at the address listed in the repository's contact information. Reports are handled confidentially. The reporter's identity is not disclosed without their consent.

---

## 8. Scope

This Code of Conduct applies to:
- All pull requests and code review comments in the Kairos repository.
- All GitHub issues and discussion threads.
- The web submission form and any associated moderation queue.
- Any official Kairos communication channel established in the future.

It does not apply to contributors' behavior in other contexts. Kairos does not regulate what contributors say or do outside of project spaces.

---

## 9. Changes to This Document

Proposed changes to this Code of Conduct follow the structural change process in Section 5.3: proposed as a PR, open for community comment for fourteen days, merged only after the comment window closes. The founding editor does not have unilateral authority to narrow or expand this document outside that process.

---

*This Code of Conduct is version 1.0, effective at the public launch of the Kairos repository. Version history is maintained in the repository's commit log.*
