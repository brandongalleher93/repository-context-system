# Comparative Research — ICM Architect and RCS
- Reviewed: 2026-12-24 (rechecked RCS baseline 2026-12-27)
- Baseline: RCS main commit 12fb0e8ba106c2630a95e959e4342e50a55ea1a8 (v1.0).
- Evidence: Repository documentation inspected; neither system was benchmarked or executed for this comparison.

## Sources
- [RCS v1.0 baseline](https://github.com/brandongalleher93/repository-context-system/tree/12fb0e8ba106c2630a95e959e4342e50a55ea1a8)
- [ICM Architect README](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/README.md)
- [ICM Architect methodology](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/SKILL.md)
- [ICM core](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/references/core.md)
- [ICM system mapping](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/references/system-map.md)
- [ICM link-check script](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/scripts/links.py)
- [ICM paper as linked by the repository](https://arxiv.org/abs/2603.16021) (not independently reviewed for this candidate).
The remediation pass pinned the current ICM checkout, including its [upstream license](https://github.com/RinDig/icm-architect/blob/8bc2f5610d3843b3ffa31a142effe6b6337fef3c/LICENSE). This identifies the rechecked material, without assuming the initial review used identical bytes. Concepts are attributed to ICM Architect (MIT); this candidate independently specifies RCS rather than importing its implementation.

## Findings
Both favor selective loading, lightweight routers, persistent plain-file state, model independence and fresh-session orientation. ICM provides recursive routing, localized contracts, source-backed impact maps, generated catalogs, approximate context sizing and migration checks. RCS formalizes intended authority vs code reality, milestone-based development, decision rationale, human approval, explicit current state and documentation reconciliation. Adopt complementary techniques, not wholesale replacement or mandatory sequential folder numbering.

## Limits
No proof of efficiency, security or performance superiority; the comparison is qualitative. Evaluate using matched fixtures.


## Candidate reconciliation against draft 317d242 (implementation review only)

- REV-RCS-001 (High) — Specification, Scoped Context. Starting at the closest contract can skip parent constraints. Adopt ICM's progressive routing with explicit parent traversal. Exercise overlapping scopes before acceptance. Keep Work as Layer 3 for existing references. Reject mandatory folder contracts and fixed token ceilings because sparse projects would pay for unused structure.
- REV-RCS-002 (High) — Tooling, CLI proposal. A configured replacement path could target a canonical document. Prefer exclusive publication at one reserved name over marker-based replacement. Test refusal even when the target looks generated. The cost is manual refresh.
- REV-RCS-003 (Medium) — Scoped guide, Mapping creation. A commit label alone misses dirty evidence. Check cited byte revisions and review callers manually. Exercise a changed source without committing. Defer full graph generation and Git integration until repeated investigations demonstrate value. Uncited consumers can still change.
- REV-RCS-004 (Medium) — Tooling, Findings. Arbitrary Markdown and prose IDs have no reliable implicit namespace. Restrict automated coverage to selected documents and explicit structured fields. Test ambiguous paths and typed references. Review unannotated material by hand. No independent evaluation or efficiency claim follows from these checks.
