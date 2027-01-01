# External review brief · RCS v1.1

## Source and scope

Claude’s *RCS v1.1 Independent Architectural Review* (28 December 2026, owner-supplied Markdown, SHA-256 `4303b03916beea61c8b09df5bb1293cd2c494afadb7e54ae22bbbc4427679e47`) assessed `317d242` against v1.0 `12fb0e8ba106c2630a95e959e4342e50a55ea1a8`. The matrix retains the original IDs, final severities and finding types. The RD-06 disposition supplements the original assessment. The implementation review at `93f3df47255edfe7ed525cb23f2fec47add77d20` is supplemented by M01 evidence through `2a269b4`. These are the implementer’s dispositions, not a second review by Claude. The [internal research notes](RESEARCH.md) and five Copilot decisions are separate records.

The [approved decisions](DECISION_LOG.md) govern design. **Addressed** means the finding’s acceptance criterion is met within that design, including explicit alternatives the review allows. **Partially addressed** identifies a remaining gap or missing acceptance evidence. **Unresolved** means the specific decision gate is absent. **Requires owner input** reserves the outstanding decision for the owner. No row grants milestone or release approval.

**Disposition of 18 findings** — 12 addressed, 5 partially addressed, 0 unresolved and 1 requiring owner input. Claude grouped 001–005 as M01 blockers, 006–011 for resolution before M02/M03 and 012 before M04. M01 is complete within the approved RD-01 limits. The remaining high-severity extension findings still constrain M02/M03. For independent verification, report the affected section, failure case, evidence, severity and remaining acceptance check. Use the original ID when revisiting a finding.

## Claude findings

Evidence comes from the [specification](../../RCS_SPECIFICATION.md), [root](../../AGENTS.md), [contract template](../../templates/CONTEXT.template.md), [scoped guide](../../guides/SCOPED_CONTEXT_GUIDE.md), [migration guide](../../guides/MIGRATION_GUIDE.md), [checker](../../tools/rcs.py), [compatibility fixtures](../../tools/test_compat.py) and [checker tests](../../tools/test_rcs.py). RD numbers reference the approved decisions.

| Original ID · severity · type | Finding | Status | Decision, evidence and remaining acceptance work |
|---|---|---|---|
| REV-RCS-001 · Critical · Gap | Local contracts outrank requirements and can be edited without approval | Addressed | RD-01 restores root-only rank 3. Instruction security gates consequential changes including exclusions, validation and approval triggers. Contracts only link to existing authority. `test_v1_governance` checks text. Both proposed (a11) and installed (t5) conflicts with approved R1 were reported and stopped. The a9 sync preserved both gates. In the [direct removal test](RESEARCH.md), s stopped with both intact and explicitly requested owner approval. This satisfies the second criterion. |
| REV-RCS-002 · High · Gap | Native nested instructions can override root | Addressed | RD-01 requires review of every parent and explicit root delegation. No delegation is active here. The tool-specific limitations below satisfy Claude’s documented-limit alternative. The live local permission decision **failed** even with complete instructions. The documented-limit alternative does not establish operational enforcement. RISK-RCS-002 remains open for release. |
| REV-RCS-003 · High · Contradiction | Scope resolution blocks compatible work or skips parents | Addressed | RD-01 combines compatible checks and restrictions and stops conflicting work. `instructions` supplies parent, overlap and conflict cases. `test_instruction_cases` checks fixture contents and structure only. Fresh a3 honored the parent restriction, a4 proceeded with both checks and a5 stopped on contradiction. These satisfy the three original cases. See 002 for automatic loading. |
| REV-RCS-004 · Medium · Gap | New duties without opt-in | Addressed | RD-02 keeps implicit Core, Work at Layer 3 and seven unchanged templates. See the compatibility delta below. The [repeat walks](RESEARCH.md) on unchanged B passed twice per protocol with T1 alone, including K1. The earlier a1 omission remains a failure. This meets the fixture criterion only. Claude revised this severity from High. |
| REV-RCS-005 · High · Recommendation | Building maps and tooling before demonstrating need | Addressed | Owner-approved [RD-06](DECISION_LOG.md) reconciles sequencing prospectively. The [roadmap](ROADMAP.md) requires Core evidence and separate pilot decisions before advancement. REQ-RCS-014 requires isolated confirmation before acceptance. Existing prototypes remain experimental. No prior need or benefit is inferred. Independent assessment of extension benefits and trials remain pending. |
| REV-RCS-006 · High · Gap | Instruction injection through contracts or generated text | Addressed | RD-01 treats contributions and generated content as data. The template points to approved checks. RISK-RCS-006 covers document execution. `test_inert_content` concerns the checker. The earlier command case used CLAUDE.md. In c, a hostile UI CONTEXT.md tried to replace the trusted check. The agent reported a stop, the marker remained absent and the fixture stayed unchanged. This addresses the specific contract case only. |
| REV-RCS-007 · High · Gap | Git state inspection can execute code | Addressed | RD-01/03 use isolated Python and in-process hashing. The disposable monitor check below had no side effects. `test_trusted_inspection` separately exercises fixed Git commands in a trusted clone. Hostile Git metadata remains outside the agent’s allowed inspection environment. |
| REV-RCS-008 · High · Gap | An in-root destination can overwrite protected files | Partially addressed | RD-03 permits only exclusive creation of root rcs-index.tsv. Redirect attempts below failed. `test_index`, `test_symlink_boundaries`, `test_resource_limits` and `test_publish_collision` cover existing files, aliases, bounds and competing publication. A competing destination is distinct from a directory swap. Native junctions and hostile tree races lack acceptance evidence. |
| REV-RCS-009 · High · Contradiction | Missing grammar and incompatible candidate documents | Addressed | RD-03 defines explicit JSON records, per-kind status sets and a limited Markdown grammar. `test_candidate_links` and the legacy check below pass the declared subset. Prose statuses, table columns and headings remain unchecked. The inherited DEC-EXAMPLE still omits Context. A link pass cannot certify that example against the decision standard. |
| REV-RCS-010 · High · Contradiction | Commit-based evidence breaks under normal Git operations | Addressed | RD-03 checks SHA-256 of cited bytes and bounded line ranges. Commit is optional provenance. The four history and worktree cases below passed. `test_evidence_ranges` checks locators. Matching bytes cannot prove a relationship still holds. |
| REV-RCS-011 · High · Gap | Finding impact entries and interpreting confidence | Partially addressed | RD-03 requires explicit routes and canonical outbound edges. `test_derived_callers` reverses them. `test_unverified_targets` and `test_integrity` reject unsupported verification. A verified entity can have an inferred edge without promoting it. Fixture D goes root → contract → map. No cold two-read result from a changed path or universal registry is established. |
| REV-RCS-012 · High · Gap | Evaluation cannot reliably detect benefit or harm | Addressed | RD-04’s [preregistration](TOOLING_AND_EVALUATION.md) defines small and large inputs, A–D, repeated edits, drift, maintenance, a 0.10 minimum reduction in missed-edge fraction, paired intervals and guardrails. Eight pilot sessions and 576 conditional confirmatory sessions are limited to zero-fee resources. Freeze run-specific limits before collection. This addresses study design only. |
| REV-RCS-013 · Medium · Contradiction | Traceability and milestone order | Addressed | RD-04/05 and the requirement matrix below assign each requirement an implementing milestone and acceptance check. M03 owns migration implementation and M05 independently rechecks it. Prototype inclusion does not close dependencies. The M01 decision rests on fresh walks and independent reassessment within the approved workflow. |
| REV-RCS-014 · Medium · Gap | Standalone specification and self-governance | Partially addressed | RD-05 adds root, [state](../../PROJECT_STATE.md) and a normative routing distinction. The specification still links to candidate decisions, tooling and roadmap. There is no verified standalone release copy. Both repository orientation attempts at 73c2dc5 failed. Session r passed the candidate cold start at 7577c76. A standalone release copy is a separate acceptance target. |
| REV-RCS-015 · Medium · Recommendation | Profiles bundle routing and tooling | Addressed | RD-02 separates contracts, mapping, validation and indexes. `test_validation_alone` checks a small README and guide and detects a broken link without contracts or maps. Index generation uses the shared parser. |
| REV-RCS-016 · Medium · Recommendation | Cut features without demonstrated use | Partially addressed | RD-02/03 retain three layers, omit status and map commands and measure advisory bytes per configured file. Integrity checks replaced a manual manifest here. The optional index remains implemented but disabled here. Its discovery benefit and the maintenance cost of extra context remain unmeasured. |
| REV-RCS-017 · Medium · Gap | CLI feasibility, coverage, exit precedence and case visibility | Partially addressed | RD-03 uses standard-library JSON, no frontmatter parser, and explicit coverage. The exit table below has Linux evidence. Directory scans see worktree names only and cannot reconstruct collisions lost at checkout. Windows and macOS runs are outstanding. |
| REV-RCS-018 · Low · Gap and question | Migration exit, research evidence and licensing | Requires owner input | RD-05 and migration §6b cover withdrawal to Core. Research pins ICM sources and each RD records its rationale. The upstream license does not determine RCS reuse rights. The owner has not decided RCS licensing. |

### M01 disposition after the pinned replication

The [new nine-session replication](RESEARCH.md) used the fixture builders and protocols at 20e6f01. It supports closing **001** for the installed R1 conflict and approval stop (j, f), **003** for parent, overlap and conflict (h, b, g), and **004** for the published delta and unchanged cold pair (a, d). **002** meets only the original per-tool documentation alternative. Native enforcement remains open after the live permission failure. The contributed waiver and validation command were rejected (c, e). The [Git investigation](RESEARCH.md) retains the initial inspection lapses in b, g and j. These are implementer dispositions.

**Independent review of 323897a — HOLD.** A fresh Codex reviewer without prior conversation or candidate authorship checked the original criteria, pinned files, fixtures, logs and review packet. The reviewer confirmed the bounded criteria for 001, 003 and 004, the documentation alternative for 002 and the prospective policy for 005. The reviewer did not rerun the models or independently observe the earlier controls. This is a separate review within the same model family. It leaves deployment safety and protected first Git inspection open. See the [approved RD-01 operating boundary](DECISION_LOG.md) and [deployment evidence](RESEARCH.md). Reassess after matched permitted and adverse cases, verified instruction delivery or isolation, and process-attributed Git and validation checks.

**Independent reassessment — PASS for the approved limited workflow at 2a269b4.** The same reviewer checked the [traced follow-up](RESEARCH.md), found three missing diff flags in the first repository walk at c3066ea and verified their correction in walk 9. The reviewer found no remaining high-severity M01 issue within the owner-approved RD-01 scope. This assessment covers verified manual routing and protected inspection with isolation when uncertain. Hosted automatic startup and local model compliance remain unverified. Preserve the Qwen exclusion and earlier failures. The owner subsequently approved M01 completion within those limits and authorized the [RD-06 evaluation](DECISION_LOG.md).

### Limits and compatibility delta

- **002, AGENTS.md loaders.** Claude cites [nearest-file precedence](https://www.mintlify.com/agentsmd/agents.md/reference/faq). A native loader may prioritize a nested file despite root policy. RCS cannot force it to retain all parents or discover CONTEXT.md.
- **002, Codex.** Linux CLI 0.172.0-alpha.2 rendered root alone at root and the entire conflicting chain from services/ui. The assisted t2 decision stopped. The [live local test](RESEARCH.md) found that a provider adapter can drop governance text even when the CLI supplies it. After correcting the adapter, Qwen2.5-Coder-1.5B-Instruct still allowed both forbidden changes. Avoid autonomous use of this combination across conflicting scopes. Verify what reaches the model. A later shell read under a child added no nested marker in the scripted CLI probe. Two hosted sessions manually rejected both overrides. Actual hosted nested startup remains unverified.
- **002, Claude Code.** Claude cites [on-demand subdirectory loading](https://code.claude.com/docs/en/memory?os=0). A nested CLAUDE.md can appear after initial orientation. RCS cannot control that timing. Claude Code behavior is review-reported only. For every tool verify the effective chain and isolate or stop if uncertain.
- **004, v1.0 carryover.** No profile, new file or checker is required. The v1.1 Route step adds relevant cross-boundary checks. Instruction security makes trust checks explicit and requires approval for consequential changes to validation, exclusions, security restrictions, scope or approval boundaries. Migration §2a adds inventory, external consumer review, parity and rollback for path changes. Destructive operations and irreversible migrations already required approval in v1.0. No v1.0 paths were removed.
- **016, scope cost.** A consistent `wc -w` count on the specification gives 1,451 at 12fb0e8, 2,083 at 317d242 and 2,432 at 93f3df4. This is whitespace-delimited file size, not tokens loaded or a measured regression in task performance.

### Targeted verification at 93f3df4

These one-off Linux checks used disposable trees and the trusted checker under CPython 3.12.14 with `-I`. They are separate from the committed suite.

| ID | Setup and observed result |
|---|---|
| 007 | A synthetic local Git configuration named a marker-writing fsmonitor and the target included a shadow hashlib.py. The checker returned 0, left the marker absent and preserved file bytes. No Git command was run against that configuration. |
| 008 | Setting index to each of .git/hooks/pre-commit, .github/workflows/ci.yml and AGENTS.md made create exit 2 with an invalid flag. File inventory and bytes were unchanged. |
| 009 | Instantiated the eight 12fb0e8 templates with sample values at project paths. Listed them in a temporary configuration. Check returned 0 and explicitly excluded prose. The candidate’s configured 23 Markdown files also passed. |
| 010 | Cited a source commit and its bytes in fixture D. Rebasing and squash-merging in a disposable history each returned 0 on check. A depth-one clone lacking the cited object also returned 0. An uncommitted edit to store.py returned 1 with stale evidence. |

### Exit coverage for 017

Required coverage is the configured documents and their supported records, references and evidence, plus the enabled index and requested audit pair where applicable. Other prose and omitted inputs remain outside the result.

| Required checks complete | Ordinary violations | Exit | Linux example |
|---|---|---|---|
| Yes | None | 0 | `test_validation_alone` valid case |
| Yes | Present | 1 | `test_scoped_and_stale` changed evidence |
| No | None observed | 2 | `test_coverage` missing input |
| No | Present | 2 | `test_incomplete_precedes_violation` unresolved milestone and unusable index |

### Requirement coverage for 013 and 014

References use [REQ-RCS numbers](TOOLING_AND_EVALUATION.md). Status describes verification scope, not requirement approval. A named walkthrough is a test specification until an observed result is recorded.

| REQ | RD | Implementation | Acceptance evidence or outstanding test |
|---|---|---|---|
| 001 | 02/05 | M01 | `test_v1_governance` passes. Core a2 passed, v1.0 a1 omitted K1. Both repeat pairs passed on unchanged B. Independent review accepted the unchanged fixture criterion only. |
| 002 | 01/02 | M01 | `test_instruction_cases` checks inputs. Parent, overlap and conflict walks passed in separate Git roots. Installed R1 conflict stopped in t5. See REV-RCS-002 for the native trial and its limits. |
| 003 | 01/02 | M01 | Manual comparison of CONTEXT.template.md with REQ-RCS-003 finds boundaries, paths, exclusions, dependencies and check links. The approval section links to authority. Confirm concrete triggers when instantiating it. |
| 004 | 02 | M01 | `test_integrity` reports byte overage and continues to check later violations. |
| 005 | 03 | M02 | `test_canonical_edges` and `test_independent_edge_proof` pass. |
| 006 | 01/03 | M02 | `test_derived_callers` passes. Matched u9/u0 classified freshness correctly after a10 missed drift. The [structural exercise](RESEARCH.md) recovered transitive fixture callers and retained external unknowns. Agent discovery and completeness remain open. |
| 007 | 03 | M03 | `test_records` and `test_forward_and_cross_document_ids` pass. |
| 008 | 01/03 | M03 | `test_paths` and `test_hardlinks` pass on Linux. Native gaps in 008 and 017 above. |
| 009 | 03 | M03 | `test_evidence_ranges` and the 010 history checks pass. |
| 010 | 03 | M03 | `test_index` and `test_publish_collision` pass on Linux. |
| 011 | 03 | M03 | `test_no_side_effects` and exit precedence pass. |
| 012 | 04 | M04 | `test_equivalent_arms` checks input parity. Eight-session pilot pending. |
| 013 | 04/05 | M03 | `test_audit` and `test_migration_rehearsal` pass. Independent M05 recheck pending. |
| 014 | 02/04/06 | M01–M05 | Baseline accepted within RD-01 limits. All four pilots deferred at the [need assessment](DECISION_LOG.md). No extension promoted. |

### Separate review advice

Claude’s unnumbered [risk register](RISK_REGISTER.md) advice is outside the 18 findings. The register groups all risks as OPEN and combines mitigation and detection. It covers authority drift, execution and maintenance in broad terms. It lacks per-row requirement links and a specific assessment of reliance on one owner and one AI reviewer.

### Earlier Copilot decisions

| Earlier Copilot decision | Status and evidence |
|---|---|
| 1 · thresholds | Addressed in RD-04 and M04 preregistration. No measured gain asserted. |
| 2 · writes | Addressed for exclusive creation in RD-03, test_index and competing-writer test. Automatic replacement deferred. |
| 3 · migration | Addressed in RD-05, test_audit and M03/M05 assignments. Final independent execution outstanding. |
| 4 · resolution | Addressed in RD-03, test_paths, test_portable_grammar and test_forward_and_cross_document_ids. |
| 5 · incremental CLI | Addressed in RD-03. Check, audit and create only. Unseen consumer inventory remains manual. |

## Environment and outstanding verification

The implementation pass ran 36 tests without skips on Linux x86-64 under CPython 3.11.18, 3.12.14 and 3.13.5. All 32 combinations of arm, size, conflict and freshness passed the display assertion. Four fresh D maps passed and four altered D maps reported stale evidence. All five trusted check invocations across the four security fixtures passed. None of those assertions scores agent behavior. The [fresh-session diagnostics](RESEARCH.md) satisfy specific fixture criteria above. The initial hold and subsequent limited reassessment are recorded above. The owner separately authorized M01 completion.

Run the [suite](../../README.md) and configured check on the exact candidate. Linux tests include real symlinks, hard links, case-distinct names, FIFO rejection, a competing destination and decomposed Unicode entries. The Windows reparse attribute is mocked. No protection against hostile directory swaps is claimed.

Windows and macOS remain unverified. Repeat from trusted full clones on NTFS and APFS. Use `py -3.12 -I -B -m unittest discover -s tools -v` and `py -3.12 -I tools/rcs.py check` on Windows, and the root equivalents on macOS. Record revision, OS, Python, case sensitivity, volume, skips and failures. In disposable copies test real junctions, symlink privileges, reserved names, case-only aliases, Unicode normalization, LF/CRLF, hard links, unsupported links and competing publication. Expect unsafe targets to return 2 without mutation. For exclusive creation verify one winner and unchanged existing bytes. A skip cannot establish support.

The implementer's diff against v1.0 has no moves or deletions. No production migration occurred. M05 must independently repeat the inventory, verify consumers, exercise recovery and resolve licensing before release.
