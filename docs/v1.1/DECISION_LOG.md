# RCS v1.1 Candidate Decision Register

Owner accepted the direction on 2026-12-27. Exact implementation-level choices below are PROPOSED pending independent review and owner reconciliation. DEC-RCS-001/002 remain APPROVED in the original specification; no new approval boundary is implied.

## DEC-RCS-003 — Hierarchical routing
- Status: PROPOSED
- Candidate date: 2026-12-27

### Decision
Use root-first routing with optional scoped contracts; cross-scope tasks follow every applicable route.

### Context
Root-only routing becomes unwieldy as components grow.

### Alternatives considered
1. Keep root-only routing
2. require nested routes everywhere
3. permit selective hierarchy.

### Rationale
Selective hierarchy scales without mandatory overhead or changing authority.

### Trade-offs
Extra navigation hops and potential conflicts.

### Consequences
Root remains entry; conflicts and gaps are surfaced before edits.

### Revisit when
Cold tests show routing ambiguity or excessive reads.

### Evidence
See [comparative research](RESEARCH.md).

---

## DEC-RCS-004 — Local context contracts
- Status: PROPOSED
- Candidate date: 2026-12-27

### Decision
Use a small explicit contract for each justified scope, linked from its parent/router.

### Context
Agents need boundaries, inputs, exclusions, checks and escalation rules.

### Alternatives considered
1. Inline everything in root
2. duplicate full specs locally
3. use linked scoped contracts.

### Rationale
A focused contract makes context selection auditable without duplication.

### Trade-offs
Contracts require maintenance and explicit scope resolution.

### Consequences
Contracts inherit higher authority; no permission expansion or duplicated specs.

### Revisit when
Contracts grow into encyclopedias or fail cross-scope tasks.

### Evidence
See [comparative research](RESEARCH.md).

---

## DEC-RCS-005 — Evidence-backed dependency maps
- Status: PROPOSED
- Candidate date: 2026-12-27

### Decision
Offer optional first-order records distinguishing verified, inferred and unknown relationships with source revision evidence.

### Context
Large projects have non-obvious effects across code and documentation.

### Alternatives considered
1. Rely on source search only
2. mandate exhaustive hand-maintained maps
3. adopt selective verified maps.

### Rationale
Selective maps guide investigation without pretending to be complete or authoritative.

### Trade-offs
Evidence can age; verification costs time.

### Consequences
Recheck source and inbound/outbound effects; do not infer independence from absence; planned is not implemented.

### Revisit when
Stale maps mislead, or automated extraction becomes reliable.

### Evidence
See [comparative research](RESEARCH.md).

---

## DEC-RCS-006 — Automated integrity checks
- Status: PROPOSED
- Candidate date: 2026-12-27

### Decision
Define an optional local, read-only structural validator with explicit rule coverage and text diagnostics. Revisit machine-readable findings when a concrete integration needs them.

### Context
Manual link, ID and state-reference checks are error-prone.

### Alternatives considered
1. Manual review only
2. require language-specific tooling
3. portable optional validator.

### Rationale
Mechanical checks are repeatable and can supplement any stack.

### Trade-offs
False positives and incomplete semantic coverage.

### Consequences
No autofix, network, shell execution or approval inference by default; tests and review still required.

### Revisit when
Frequent false positives or portability issues.

### Evidence
See [comparative research](RESEARCH.md).

---

## DEC-RCS-007 — Context budgets
- Status: PROPOSED
- Candidate date: 2026-12-27

### Decision
Permit advisory project/task budgets with transparent measurement and explicit overage.

### Context
Context consumption matters but completeness outranks reduction.

### Alternatives considered
1. No measurement
2. hard token caps
3. advisory budgets.

### Rationale
Soft warnings encourage efficient routing without omitting critical evidence.

### Trade-offs
Token accounting varies by model and tooling.

### Consequences
Required authority, security and evidence always take precedence; record method and missing measurements.

### Revisit when
Benchmarks indicate budgets are counterproductive or poorly calibrated.

### Evidence
See [comparative research](RESEARCH.md).

---

## DEC-RCS-008 — Derived navigation indexes
- Status: PROPOSED
- Candidate date: 2026-12-27

### Decision
Offer reproducible indexes generated from authoritative records; no editable duplicated facts.

### Context
Manual indexes drift as documentation evolves.

### Alternatives considered
1. Manual indexes only
2. mandatory global generated graph
3. selective generated indexes.

### Rationale
Selective generation improves discoverability with less synchronization work.

### Trade-offs
New tooling/configuration and potentially noisy diffs.

### Consequences
Regenerate deterministically; direct source lookup on stale data; generated status cannot authorize work.

### Revisit when
Indexes fail to reduce discovery cost or become costly to maintain.

### Evidence
See [comparative research](RESEARCH.md).

---

## DEC-RCS-009 — Migration safeguards
- Status: PROPOSED
- Candidate date: 2026-12-27

### Decision
Require evidence-based path inventory, case collision checks, consumer review, parity and approval gates before consequential moves/removals.

### Context
Moving legacy files can break unseen consumers and lose information.

### Alternatives considered
1. Rename freely
2. require total restructuring
3. incremental migration with path safety.

### Rationale
Incremental migration protects working repos and existing automation.

### Trade-offs
More review before risky moves.

### Consequences
Preserve unrelated changes and history; stop if external consumer risks are unresolved.

### Revisit when
Migration tests expose missed consumers or platform-specific failures.

### Evidence
See [comparative research](RESEARCH.md).

---

## DEC-RCS-010 — Adoption profiles
- Status: PROPOSED
- Candidate date: 2026-12-27

### Decision
Keep Core equivalent to v1.0; Extended adds selective scoped context; Advanced adds mapping and optional tooling where justified.

### Context
A single mandatory structure creates needless bureaucracy.

### Alternatives considered
1. One fixed structure
2. arbitrary unlabelled capabilities
3. three lightweight profiles with opt-in capabilities.

### Rationale
Profiles communicate expectations without imposing empty scaffolding.

### Trade-offs
Profiles could become fuzzy or over-prescriptive.

### Consequences
Core is implicit. Record adopted extensions and their profile in the root router. No required migration or weakening of governance.

### Revisit when
Profiles cease to reflect practical project needs.

### Evidence
See [comparative research](RESEARCH.md).

---

## DEC-RCS-011 — Empirical validation
- Status: PROPOSED
- Candidate date: 2026-12-27

### Decision
Use identical baseline/task fixtures and predefined evaluation criteria to compare v1.0/v1.1 before release.

### Context
Architectural plausibility does not establish performance.

### Alternatives considered
1. Release on intuition
2. compare uncontrolled live projects
3. run controlled cold-start and implementation evaluations.

### Rationale
Paired tests reduce bias and let us detect regressions before release.

### Trade-offs
Repeated trials cost effort and model results vary.

### Consequences
No performance claims until evidence is recorded; block release on safety/correctness regression or unresolved results.

### Revisit when
Evaluation fails reproducibility or new model behavior changes materially.

### Evidence
See [comparative research](RESEARCH.md).

