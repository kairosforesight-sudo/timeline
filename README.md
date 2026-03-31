# Kairos

**Kairos is a community-maintained interactive timeline of publicly announced institutional commitments across technology, regulation, economics, and health — a Wikipedia for the planned future.**

---

## What Kairos Is

Kairos tracks **commitments, not predictions**. Every entry in this repository represents a time-bound, forward-facing statement made by a named institution about its own future actions — sourced directly from the institution's own published documents. Kairos does not speculate. It does not editorialize. It indexes what institutions have said they will do, when they said they would do it, and links to the primary source where they said it.

The result is a navigable public record: filterable by time horizon, searchable by institution, browsable by sphere, and open to anyone to extend, correct, or annotate.

---

## The Five Active Spheres at Launch

Kairos launches with entries organized across five spheres:

1. **Enterprise Technology & AI** — Corporate roadmaps, product timelines, AI capability commitments, and technology deployment milestones announced by companies and consortia.

2. **Regulation & Policy** — Legislative implementation deadlines, regulatory rulemaking timelines, enforcement phase-ins, and government program commitments at the national and supranational level.

3. **Economic & Investment Signals** — Capital allocation commitments, divestment timelines, fund launch announcements, and public forward guidance from institutional investors, development banks, and sovereign funds.

4. **Health & Biotech** — Clinical trial milestone commitments, regulatory submission targets, public health program deployment dates, and biotechnology development timelines from institutions and public health bodies.

5. *(See also: [Data Schema](./SCHEMA.md) for sphere identifiers used in the data folder structure.)*

### Four Planned Spheres (Forthcoming)

The following spheres are defined in the schema and folder structure but are not yet actively populated. Community contributions to these spheres are welcome:

- **Climate & Energy Transition** — Net-zero pledges, renewable capacity commitments, emissions reduction targets with defined timelines.
- **Infrastructure & Built Environment** — Transportation, grid, housing, and broadband deployment commitments by governments and public utilities.
- **Workforce & Labor** — Announced headcount changes, reskilling program timelines, collective bargaining implementation dates, and labor policy phase-ins.
- **Space & Defense** — Mission timelines, procurement commitments, treaty implementation schedules, and publicly announced capability milestones.

---

## What Qualifies as an Entry

An entry must meet **all five** of the following criteria:

1. A **named institution** making the commitment about itself — not a third-party prediction about what an institution might do.
2. A **primary source** — a link to the institution's own publication (legislation, IR filing, official press release, official roadmap, or strategy document). Journalist articles are not primary sources.
3. A **specific timeframe** attached to the commitment by the institution itself.
4. A **forward-facing target** — the deadline must fall within a five-year forward window from today's date.
5. **Consequential scope** — meaningful at the institutional or systemic level.

For the complete entry qualification criteria, quality scoring rubric, field schema, and submission instructions, see [CONTRIBUTING.md](./CONTRIBUTING.md).

---

## How to Contribute

There are two paths to contributing an entry:

### Path 1 — GitHub Pull Request

Fork this repository, add a new JSON file to the appropriate sphere folder under `/data/`, complete all required fields per the [Data Schema](./SCHEMA.md), and open a PR with the completed checklist from [CONTRIBUTING.md](./CONTRIBUTING.md). Detailed step-by-step instructions are in [CONTRIBUTING.md § Section 4](./CONTRIBUTING.md#section-4--how-to-submit-via-github-pr).

### Path 2 — Web Submission Form

If you are not comfortable with GitHub, you can submit an entry using the web form at **https://airtable.com/appyYW0rb1beB9jzw/shrWcdX4tExhgd0tY**. Web submissions are reviewed by maintainers before being added to the repository. Accepted submissions will credit contributors by name or pseudonym per their preference.

---

## Links

| Resource | URL |
|---|---|
| Live Site | *[placeholder — to be added at launch]* |
| GitHub Repository | [kairosforesight-sudo/timeline](https://github.com/kairosforesight-sudo/timeline) |
| Contribution Guidelines | [CONTRIBUTING.md](./CONTRIBUTING.md) |
| Data Schema Documentation | [SCHEMA.md](./SCHEMA.md) |
| Code of Conduct | [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md) |
| Web Submission Form | [Submit an entry](https://airtable.com/appyYW0rb1beB9jzw/shrWcdX4tExhgd0tY) |

---

## Editorial Disclosure

The founding editor of Kairos is employed by IBM. IBM is an institution that may appear as a named actor in entries across multiple spheres. The founding editor recuses from editorial decisions on any entry in which IBM is the named institution. Such entries follow the same sourcing and quality standards as all other entries and are subject to the same community review process. This disclosure is a permanent part of the project's public record.

---

## License

- **Data** (all files under `/data/`): [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)
- **Code** (all files under `/src/`, `/scripts/`, and any tooling): [MIT License](./LICENSE-MIT)

All contributors agree that their submissions are licensed under the applicable license at the time of contribution. Attribution for data contributions is maintained in revision history and commit records.

---

*Kairos is an independent open-source project. It is not affiliated with, endorsed by, or sponsored by any institution whose commitments appear in the dataset.*
