# Comparative Research — ICM Architect and RCS
- Reviewed: 2026-12-24 (rechecked RCS baseline 2026-12-27)
- Baseline: RCS main commit 12fb0e8ba106c2630a95e959e4342e50a55ea1a8 (v1.0).
- Evidence: Repository documentation inspected; neither system was benchmarked or executed for this comparison.

## Sources
- [RCS v1.0 baseline](https://github.com/brandongalleher93/repository-context-system/tree/12fb0e8ba106c2630a95e959e4342e50a55ea1a8)
- [ICM Architect README](https://github.com/RinDig/icm-architect/blob/main/README.md)
- [ICM Architect methodology](https://github.com/RinDig/icm-architect/blob/main/SKILL.md)
- [ICM core](https://github.com/RinDig/icm-architect/blob/main/references/core.md)
- [ICM system mapping](https://github.com/RinDig/icm-architect/blob/main/references/system-map.md)
- [ICM link-check script](https://github.com/RinDig/icm-architect/blob/main/scripts/links.py)
- [ICM paper as linked by the repository](https://arxiv.org/abs/2603.16021) (not independently reviewed for this candidate).
ICM references were inspected on its main branch; files may change. Concepts are attributed to ICM Architect (MIT); this candidate independently specifies RCS rather than importing its implementation.

## Findings
Both favor selective loading, lightweight routers, persistent plain-file state, model independence and fresh-session orientation. ICM provides recursive routing, localized contracts, source-backed impact maps, generated catalogs, approximate context sizing and migration checks. RCS formalizes intended authority vs code reality, milestone-based development, decision rationale, human approval, explicit current state and documentation reconciliation. Adopt complementary techniques, not wholesale replacement or mandatory sequential folder numbering.

## Limits
No proof of efficiency, security or performance superiority; the comparison is qualitative. Evaluate using matched fixtures.
