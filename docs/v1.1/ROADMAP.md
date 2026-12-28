# RCS v1.1 Milestone Roadmap

## M00 — Comparative research
- Status: COMPLETED (architectural review, not benchmark)
- Objective: Establish v1.0 baseline and assess ICM design.
- Deliverables: [research](RESEARCH.md), baseline inventory.
- Exit: Actual repository specifications and ICM method examined; gaps categorized.
- Dependencies: None.

## M01 — Context architecture and governance
- Status: VALIDATING (candidate documentation prepared; pending review)
- Objective: Verify implicit Core, independent extensions and trusted instruction handling.
- Deliverables: Candidate specification, updated router template, scoped contract template, decisions, charter and risk register.
- Exit: Independent reviewer confirms coherence and backwards compatibility; RD-01–05 implementation reconciled; no unresolved high-severity findings.
- Dependencies: M00.
- Related: RD-01/02/05; REQ-RCS-001/002/003/004.

The M02/M03 prototype and M04 fixture inputs are available for [independent review](REVIEW_BRIEF.md). Status tracks milestone acceptance. Dependency and independent review gates remain open.

## M02 — Evidence-backed system mapping
- Status: PROPOSED
- Objective: Define and pilot safe impact routing without duplicating authority.
- Deliverables: Mapping schema/guide, template, verified example in a synthetic repository, cross-scope test fixtures.
- Exit: Verified edges have revision/source evidence; missing, stale, inferred, retired and proposed records are handled; both inbound/outbound effects considered.
- Dependencies: M01 (approval).
- Related: RD-01/03; REQ-RCS-005/006.

## M03 — Context integrity tooling
- Status: PROPOSED
- Objective: Build optional local validation and index generation.
- Deliverables: CLI, minimal config, rules, deterministic output, fixture tests and usage guide.
- Exit: Required positive/negative fixtures pass; unsafe paths and stale evidence detected or reported as unavailable; bounded structural checks, implementer copy audit and manual consumer review; generated index deterministic; no external calls or shell execution from document content.
- Dependencies: M01/M02.
- Related: RD-03/05; REQ-RCS-007–011 and 013 (implementer migration audit).

## M04 — Empirical evaluation
- Status: PROPOSED
- Objective: Compare conventional, v1.0, scoped Core and selected extensions in matched A–D tasks.
- Deliverables: Fixed fixtures, predefined rubric, run records, paired results and uncertainty report.
- Exit: No observed safety/authority/correctness regressions under agreed rubric; preregistered PASS or narrow scope and reevaluate; report limitations and failed trials.
- Dependencies: M03.
- Related: RD-04; REQ-RCS-012.

## M05 — Canonical release
- Status: PROPOSED
- Objective: Release only independently reviewed, reconciled and validated changes.
- Deliverables: Final spec, templates, migration guidance, evidence report, release notes, owner approval.
- Exit: All accepted decisions recorded; release approval explicit; no unresolved high-severity finding; independent migration recheck and Core walks pass, owner resolves licensing; authorized publish/tag.
- Dependencies: M01–M04.
- Related: RD-04/05; REQ-RCS-013 (independent release verification).
