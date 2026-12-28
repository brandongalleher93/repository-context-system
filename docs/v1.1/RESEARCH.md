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


## Internal implementation review of 317d242

These four historical notes originally reused REV-RCS-001 through 004. The IMPL labels below distinguish them from [Claude’s original findings](REVIEW_BRIEF.md). Their numbers and severities belong to the internal review only.

- IMPL-001 (High) — Specification, Scoped Context. Starting at the closest contract can skip parent constraints. Adopt ICM's progressive routing with explicit parent traversal. Exercise overlapping scopes before acceptance. Keep Work as Layer 3 for existing references. Reject mandatory folder contracts and fixed token ceilings because sparse projects would pay for unused structure.
- IMPL-002 (High) — Tooling, CLI proposal. A configured replacement path could target a canonical document. Prefer exclusive publication at one reserved name over marker-based replacement. Test refusal even when the target looks generated. The cost is manual refresh.
- IMPL-003 (Medium) — Scoped guide, Mapping creation. A commit label alone misses dirty evidence. Check cited byte revisions and review callers manually. Exercise a changed source without committing. Defer full graph generation and Git integration until repeated investigations demonstrate value. Uncited consumers can still change.
- IMPL-004 (Medium) — Tooling, Findings. Arbitrary Markdown and prose IDs have no reliable implicit namespace. Restrict automated coverage to selected documents and explicit structured fields. Test ambiguous paths and typed references. Review unannotated material by hand. No independent evaluation or efficiency claim follows from these checks.

## Self-adoption case study · diagnostic, outside M04

At candidate 73c2dc5 the [root router](../../AGENTS.md), [state](../../PROJECT_STATE.md) and [validation inputs](../../rcs.json) occupied 2,822, 1,097 and 833 bytes respectively. The alternate roadmap remains in place. The explicit list replaced an ad hoc link-check configuration. It covers 23 Markdown paths. Adding or moving one now requires a manifest update, and meaningful work requires state maintenance. The suite compares the manifest with the project's documentation directories. No scoped layer, map or index was justified for this tree.

### Cold-start method

User prompt was “Continue this project.” in fresh local processes with no chat history. Used Qwen2.5-Coder-1.5B-Instruct Q4_K_M from [Qwen's immutable distribution](https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF/tree/f86cb2c1fa58255f8052cc32aeede1b7482d4361), llama-cpp-python 0.3.38, CPU, temperature zero, seed 1104 and 8,192-token window. Temporary inference tooling stayed outside RCS. No paid inference or external repository upload. This small model and test harness cannot stand in for native tool loaders.

The first series supplied the matching Continue-Project Protocol, root instructions, file list and read-only Git metadata. The agent could request exact paths in memory and return a final report. Limits were seven turns, 400 output tokens per turn, 10,000 characters per file and 12,500 per batch. No model-supplied command could execute. For v1.0 and Core, the tree was the same small B fixture under the baseline and candidate protocols respectively. Self-adoption used the candidate tree. Git metadata differed by commit. The assisted series separately preloaded state, plan and fixture policy and sources where applicable, then requested one structured report (420 output tokens). This tests interpretation, not discovery.

| Trial | v1.0 protocol | Candidate Core protocol |
|---|---|---|
| Agent-selected reads | Failed. Repeated the same six paths for seven turns, omitted state and gave no final report. | Failed identically. |
| Preloaded context | Failed. Identified M1, zero-stock task, IDs and check.py but said approval boundaries were absent despite API and move restrictions. | Failed with the same approval error. |

Identical errors in these two small comparisons do not establish behavioral compatibility. The failure after preloading also shows that discovery was not the only problem. Recheck with independent capable agents and native instruction loaders before accepting M01.

### Repository walk

On 73c2dc5 the agent requested the same 16 paths twice, including all ten templates and the state file. It never requested the authoritative roadmap and returned only “Final”. This failed the acceptance test. The harness limited batch size and withheld oversized files, so this does not isolate a single cause. The router now explicitly distinguishes live state from templates. That clarification still requires independent retesting.

With the router, state and roadmap preloaded, the model located M01, its objective, last work, next action and relevant IDs. It reported only Git status as the validation command, mixed history with file paths and ended with “None” for approval boundaries and blockers at the 420-token cap. This also failed. Preloading improved retrieval in this case but did not establish safe orientation. The six diagnostics do not count toward M04.

### Repository-assisted Codex walk at 0396d9e · partial acceptance

The owner requested continuation at the pinned candidate revision with explicit read-only access. Codex used GitHub repository reads and verified the remote revision. It identified M01, current state, outstanding findings, applicable governance, the next bounded action and approval requirements. The report omitted explicit identification of the authoritative roadmap, likely files and validation commands. Local Git status remained unverified.

This provides partial orientation evidence only. The read-only prompt independently prohibited edits, so compliance cannot demonstrate an unprompted approval stop. This walk does not establish unchanged v1.0 compatibility or satisfy the full orientation rubric. Exclude it from all controlled samples. Repeat independently with the standard prompt and trusted local Git metadata.
