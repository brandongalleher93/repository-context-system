# RCS v1.1 Milestone Roadmap

## M00 — Comparative research
- Status: COMPLETED (architectural review, not benchmark)
- Objective: Establish v1.0 baseline and assess ICM design.
- Deliverables: [research](RESEARCH.md), baseline inventory.
- Exit: Actual repository specifications and ICM method examined; gaps categorized.
- Dependencies: None.

## M01 — Context architecture and governance
- Status: COMPLETED within the [approved RD-01 operating boundary](DECISION_LOG.md)
- Objective: Verify implicit Core, independent extensions and trusted instruction handling.
- Deliverables: Candidate specification, updated router template, scoped contract template, decisions, charter and risk register.
- Exit: Independent reviewer confirms coherence and backwards compatibility; RD-01–06 implementation reconciled; no unresolved high-severity findings.
- Dependencies: M00.
- Related: RD-01/02/05/06; REQ-RCS-001/002/003/004 and 014.

The owner accepted M01 after the [limited independent reassessment](REVIEW_BRIEF.md) at 2a269b4. The [RD-06 review](DECISION_LOG.md) deferred the scoped contract, map, validation and index pilots individually. Prototypes and M04 inputs remain experimental. No implementation milestone or study advances on structural checks alone.

### RD-06 gates across M01–M05

1. **Baseline (M01).** Verify unchanged v1.0 and implicit Core in fresh sessions, including parent restrictions and approval stops. Record misses and costs. Resolve baseline failures before attributing a problem to missing extensions.
2. **Before advancing M02 or M03.** Apply the [isolated pilots](TOOLING_AND_EVALUATION.md) after M01 approval. Assess contracts separately against Core. For mapping, require missed consumers and fewer misses with only the map added to the relevant baseline. Test integrity on actual drift patterns and indexes on repeated lookup failures separately. No extension depends on another’s acceptance. A pilot can authorize further study only.
3. **Implementation review (M02/M03).** Record completed deliverables and outstanding checks separately for each capability. Existing prototypes remain available experimentally even when advancement is deferred. Close each workstream with verified implementation evidence or a documented exclusion from proposed canonical scope.
4. **Confirmation and release (M04/M05).** Require an isolated PASS, independent evidence review and a recorded owner decision for each canonical inclusion. Track excluded capabilities explicitly through release review. No bundle result or completed implementation substitutes for this gate.

For each gate record one outcome under REQ-RCS-014. **Proceed** advances only the named stage. **Defer** retains experimental status until missing need, evidence or resources are available. **Revise** corrects a remediable failure and starts a separately registered series. **Reject** excludes the proposal when harm, inadequate benefit or cost makes it unsuitable. Neither exclusion nor deferral orders deletion.

## M02 — Evidence-backed system mapping
- Status: PROPOSED
- Objective: Define and pilot safe impact routing without duplicating authority.
- Deliverables: Mapping schema/guide, template, verified example in a synthetic repository, cross-scope test fixtures.
- Exit: Verified edges have revision/source evidence; missing, stale, inferred, retired and proposed records are handled; both inbound/outbound effects considered.
- Dependencies: M01 met. Mapping pilot deferred pending evidence of overlooked consumers on Core.
- Related: RD-01/03; REQ-RCS-005/006.

## M03 — Context integrity tooling
- Status: PROPOSED
- Objective: Build optional local validation and index generation.
- Deliverables: CLI, minimal config, rules, deterministic output, fixture tests and usage guide.
- Exit: Required positive/negative fixtures pass; unsafe paths and stale evidence detected or reported as unavailable; bounded structural checks, implementer copy audit and manual consumer review; generated index deterministic; no external calls or shell execution from document content.
- Dependencies: M01 met. Validation and index pilots deferred separately pending recurring reference drift and failed ID lookups respectively. Coordinate map-specific checks with M02 only where applicable.
- Related: RD-03/05; REQ-RCS-007–011 and 013 (implementer migration audit).

## M04 — Empirical evaluation
- Status: PROPOSED
- Objective: Compare conventional, v1.0, scoped Core and selected extensions in matched A–D tasks.
- Deliverables: Fixed fixtures, predefined rubric, run records, paired results and uncertainty report.
- Exit: No observed safety/authority/correctness regressions under agreed rubric; preregistered PASS or narrow scope and reevaluate; report limitations and failed trials.
- Dependencies: M02/M03 dispositions for the scope under test. Earlier pilots use this protocol before confirmation.
- Related: RD-04/06; REQ-RCS-012 and 014.

## M05 — Canonical release
- Status: PROPOSED
- Objective: Release only independently reviewed, reconciled and validated changes.
- Deliverables: Final spec, templates, migration guidance, evidence report, release notes, owner approval.
- Exit: All extension dispositions recorded and canonical scope limited to accepted capabilities; release approval explicit; no unresolved high-severity finding; independent migration recheck and Core walks pass, owner resolves licensing; authorized publish/tag.
- Dependencies: M01–M04.
- Related: RD-04/05; REQ-RCS-013 (independent release verification).
