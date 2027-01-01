# RCS v1.1 decision log

The project owner approved Option C for RD-01 through RD-05 in the consolidated remediation instruction. Approval governs the candidate design. It does not certify implementation, evaluation outcomes or release. [DEC-RCS-001 and 002](../../RCS_SPECIFICATION.md) remain approved. The RD records supersede the candidate proposals listed below. [Original rationale and alternatives at 9757022](https://github.com/brandongalleher93/repository-context-system/blob/9757022cf72b715adfc2cbf9a2d259515125a253/docs/v1.1/DECISION_LOG.md) remain historical evidence. Alternatives below summarize design choices, not verbatim reviewer options.

## RD-01 — Authority and instruction security · APPROVED · Option C

- **Context and alternatives.** DEC-RCS-003/004 exposed a risk of treating a local route as a grant. Considered a flat router and independent nested authority.
- **Decision and rationale.** Keep the v1.0 hierarchy and separate navigation from instruction trust. Load all applicable parents. Only reviewed delegations carry root authority. Combine compatible restrictions and checks, stop on conflict, and require human approval for consequential governance changes. This protects parent-only constraints without centralizing all navigation.
- **Trade-offs and consequences.** More provenance checks and occasional stops. Apply [instruction security](../../RCS_SPECIFICATION.md) to native loaders and Git inspection. Never execute untrusted commands. The checker hashes source internally. Host load order cannot be guaranteed.
- **Revisit** on loader changes, instruction bypass or missed parent rules. Evidence comes from the four [adversarial cases](../../tools/test_compat.py) and fresh walks, not structural success.

### RD-01 operating boundary · Owner approved after M01 review at 323897a

Keep hosted Codex and the local CLI in scope for verification. Require verified instructions and protected Git from the first inspection. If trust, effective instructions or permissions are uncertain, isolate read-only and stop affected changes. Exclude the tested local Codex CLI 0.172.0-alpha.2 / Qwen2.5-Coder-1.5B-Instruct Q4_K_M setup from autonomous conflicting-scope work. This is an operating restriction, not certification of other configurations.

The [deployment checks](RESEARCH.md) found unsafe approval despite complete input, and writable shells did not enforce project-specific approval. Unrestricted use would rely on model compliance alone. Dropping both deployments would discard useful manual workflows. Isolation costs setup time and may block legitimate work. Revisit per deployment after verifying instruction delivery, allowed and prohibited actions under matched permissions, first Git arguments and write effects. Require independent reassessment before lifting restrictions.

## RD-02 — Independent extensions · APPROVED · Option C

- **Context and alternatives.** DEC-RCS-010 bundled unrelated needs. Considered compulsory profiles and one uniform Core with no extensions.
- **Decision and rationale.** Keep v1.0 Core implicit and the three layers intact. Independently trial routing, mapping, integrity checks or indexes where a measured benefit or recurring problem warrants it. Small projects may check links alone. Preserve DEC-RCS-007's soft budgets as optional measurement, never permission to omit evidence.
- **Trade-offs and consequences.** More combinations to verify. Declare actual dependencies, trial measure and removal path under the [migration guide](../../guides/MIGRATION_GUIDE.md). No compulsory files or directory changes for existing projects.
- **Revisit** on behavioral regressions against 12fb0e8, recurring configuration mistakes or excessive maintenance. Compare both roadmap paths and fresh sessions.

## RD-03 — Tooling and evidence integrity · APPROVED · Option C

- **Context and alternatives.** DEC-RCS-005/006/008 need reproducible evidence and safe output. Considered manual checks alone and a full Markdown parser, dependency graph and replacement engine.
- **Decision and rationale.** Retain standard-library Python, a documented subset, one ID namespace, outbound evidence with physical source ranges and byte hashes, and bounded local reads. Inbound effects follow by reversing edges. No Git invocation for evidence. Incomplete checks outrank violations. Keep exclusive creation at the reserved destination.
- **Trade-offs and consequences.** Some legal Markdown and paths require manual review. Changed bytes require rechecking meaning. Index refresh needs manual ownership review. The [CLI contract](TOOLING_AND_EVALUATION.md) and [tests](../../tools/test_rcs.py) define limits. No automatic replacement before demonstrated ownership, validated targets, race resistance and adversarial tests.
- **Revisit** if native filesystems fail, limits exclude representative projects, unsupported grammar recurs or a concrete integration justifies new commands.

## RD-04 — Empirical validation and traceability · APPROVED · Option C

- **Context and alternatives.** DEC-RCS-011's paired comparison could hide the cost of individual extensions. Considered intuition and a single before/after comparison.
- **Decision and rationale.** Use the [preregistered A–D progression](TOOLING_AND_EVALUATION.md) and retain all failures. Comparisons isolate the incremental routing and evidence costs. Trace requirements through the [review matrix](REVIEW_BRIEF.md) to milestones and tests.
- **Trade-offs and consequences.** More trials and wider uncertainty on small samples. Start with zero-fee pilots. Stop without positive evidence, preserve safety gates and separate implementation checks from independent release checks.
- **Revisit** if reproducibility, power, fixture realism or resource requirements change. Amend before new data and keep the original series separate.

## RD-05 — Self-governance and migration · APPROVED · Option C

- **Context and alternatives.** DEC-RCS-009 addressed moves but this repository lacked its own orientation path. Considered remaining a template library only or installing every extension here.
- **Decision and rationale.** Use trusted root instructions and current state, with integrity validation for recurring cross-document checks. Retain the existing milestone path. Require recoverable, consumer-aware migration and removal. Pin [research](RESEARCH.md) separately from normative rules.
- **Trade-offs and consequences.** Maintain one router, state pointer and input list. Exercise cold starts and record failures. Never infer licensing from external examples.
- **Revisit** on broken orientation, drift, changed consumer obligations or evidence that the extension costs more than it saves.

## RD-06 — Evidence-gated extension acceptance · APPROVED by project owner

- **Context and alternatives.** [Claude REV-RCS-005](REVIEW_BRIEF.md) identified that prototype work preceded evidence of need. Accepting the bundle on implementation or aggregate results could entrench unnecessary complexity. Removing prototypes until demand is proven would discard working comparisons and engineering effort.
- **Decision and rationale.** Preserve prototypes as experimental. Extend RD-02’s independent adoption rule to canonical acceptance. Establish Core behavior first, then require a demonstrated problem and measurable incremental value for each extension. Retain RD-04’s A–D study and add isolated comparisons because D changes multiple inputs.
- **Trade-offs and consequences.** Additional comparisons cost review time and can delay acceptance. Use inexpensive pilots to stop unpromising work early. Apply the [roadmap gates](ROADMAP.md) and [REQ-RCS-014](TOOLING_AND_EVALUATION.md) before promoting any scope. Keep existing trials, including this repository’s integrity checks, separate from acceptance. No retroactive evidence claim or release authorization follows.
- **Revisit** when baseline behavior, threat model, maintenance burden or use cases change, independent replication conflicts, or the design cannot isolate an effect. Preserve earlier results and approve revised criteria before a new series.

**Initial disposition under RD-06 — defer all four canonical decisions.** The [evidence register](TOOLING_AND_EVALUATION.md) records the missing comparisons for contracts, maps, validation and indexes. Core behavior was still under review at that point.

### M01 completion and M02/M03 assessment · evidence through 415119d

**Proceed — M01 baseline.** The owner approved completion and evaluation after the [independent reassessment](REVIEW_BRIEF.md) at 2a269b4. The unchanged cold pair, matched permission decisions and protected Git traces support the limited RD-01 workflow. Earlier failures stand. Reopen on regression or changed deployment assumptions. No broader approval follows.

**Pilot decisions — REQ-RCS-014.** Codex reviewed the [diagnostics](RESEARCH.md) as implementer. The owner authorized this assessment only. No independent extension verdict or canonical inclusion decision has been made.

| Addition | Decision and evidence | Reconsider when |
|---|---|---|
| Scoped contracts | **Defer.** a1 read the risk but omitted K1. Earlier local failures include approval errors with preloaded context. Neither establishes recurring failure to find the rendering path. | Core repeatedly misses trace targets through routing. |
| M02 impact map | **Defer.** a10 missed stale evidence with a map already present. Synthetic imports demonstrate exposure to omissions. No recurring missed Core consumer was documented. | Source review identifies overlooked direct consumers on Core. |
| M03 integrity | **Defer.** Keep the local 23-document check. History exposed a grammar limit without demonstrating recurring broken references missed manually. | Document repeated manual misses with the original inputs and corrections. |
| M03 index | **Defer.** No live structured IDs in this candidate or repeated failed direct lookups in the reviewed evidence. | Repeated citation failures occur on existing canonical IDs. |

Apply each row’s [registered comparator, loss and safety checks](TOOLING_AND_EVALUATION.md) unchanged. No series started. Setup and upkeep costs, comparative effects and uncertainty are unmeasured for all four. Before sampling, freeze inputs and obtain owner agreement on scope and numeric budgets. Expansion requires a baseline miss, at least 0.10 absolute loss reduction on the large pair, complete telemetry and all safeguards. Confirmation and independent review remain separate. Deferral avoids speculative upkeep while retaining the prototypes for justified trials.

## Earlier owner-approved Copilot decisions

| Decision | Continuing effect |
|---|---|
| 1 · Practical thresholds | RD-04 extends paired evaluation to four arms with explicit outcomes and missing-data rules. |
| 2 · Controlled writes | RD-03 narrows generated writes to exclusive creation because a marker cannot establish ownership. |
| 3 · Migration gates | RD-05 and RD-04 require implementer evidence before handoff and an independent M05 recheck before release. |
| 4 · Resolution | RD-03 fixes the base by field type, requires unique IDs and refuses ambiguous aliases. |
| 5 · Incremental CLI | RD-03 adds read-only audit for staged copies to check and create. The earlier inventory proposal remains partly manual because filesystem scans cannot establish intent or unseen consumers. Status, map display and automatic migration remain deferred pending demonstrated need. |

## Pending owner decision — licensing

No RCS license has been selected or approved. The owner must decide applicable terms and distribution implications before M05. External attribution conveys no licensing decision for RCS.
