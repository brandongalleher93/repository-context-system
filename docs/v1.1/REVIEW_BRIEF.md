# External review brief · RCS v1.1

Compare PR #1 with v1.0 at `12fb0e8ba106c2630a95e959e4342e50a55ea1a8`. Review without editing or approving. Rank blockers first. For each finding give severity, file and section, evidence, failure case, alternatives, fix and acceptance check. Mark untested assumptions. Use a separate namespace from the [historical REV entries](RESEARCH.md). Owner-approved design and verified behavior are distinct.

## Reconciliation and traceability

Claude reviewed 317d242. The implementer compared that draft and the actual starting head 9757022 before remediation. PR #1 had no review threads, reviews or comments supplying the original texts. The following IDs use the owner's consolidated groups. Individual topic assignments within groups are inferred for tracking, not quotations or confirmation of each original finding. Check them against the original reviews if available. The [decision log](DECISION_LOG.md) records the authoritative dispositions. No status here closes an independent milestone.

Read REQ numbers as REQ-RCS identifiers in the [requirements and trial sheet](TOOLING_AND_EVALUATION.md). Tests below are in [compatibility](../../tools/test_compat.py) and [pilot](../../tools/test_rcs.py). The [roadmap](ROADMAP.md) defines exit authority.

| Claude | Starting evidence → current evidence | Status | RD · REQ · milestone |
|---|---|---|---|
| 001 | Contracts held tier 3. Specification restores root-only tier and separates navigation. See test_v1_governance. | Addressed | 01 · 002 · M01 |
| 002 | Parent traversal existed. Root delegation and parent-only fixture now cover native instruction files. Actual loader precedence needs external checks. | Partially addressed | 01 · 002 · M01 |
| 003 | Overlap stop existed. Scoped guide and instructions(overlap/conflict) distinguish union from contradiction. Agent behavior still needs scoring. | Partially addressed | 01 · 002/003 · M01 |
| 004 | Bundled profiles removed. Core and four extensions have explicit dependencies. See test_validation_alone. | Addressed | 02 · 001 · M01 |
| 005 | Core was implicit. Template and ordered governance comparisons retained. Fresh-agent acceptance remains unproven. | Partially addressed | 02 · 001 · M01 |
| 006 | Checker already ignored commands. Trusted root, vendor and unauthorized-command cases now address agent trust. Native enforcement remains unverified. | Partially addressed | 01 · 008 · M01/M03 |
| 007 | In-process hashes retained. Safe Git assumptions documented separately. See test_trusted_inspection and test_inert_content. | Addressed | 01 · 008/009 · M03 |
| 008 | Exact document bases and ID resolution retained. CLI grammar distinguishes root paths, typed references and duplicate definitions. | Addressed | 03 · 007 · M03 |
| 009 | Existing status dictionaries and diagnostics retained. Incomplete coverage now outranks stale evidence and unresolved IDs. See test_incomplete_precedes_violation. | Addressed | 03 · 007/011 · M03 |
| 010 | Existing exclusive publication retained. See test_index, test_failed_publication and test_publish_collision. Replacement deliberately deferred. | Addressed | 03 · 010 · M03 |
| 011 | Hash checks lacked locator bounds. Physical ranges, stale edges, canonical outbound tuples, reverse lookup and contract links now tested. Actual callers need source review. | Addressed | 03 · 005/006/009 · M02 |
| 012 | Paired plan replaced by A–D protocol, impact threshold, guardrails, missing-data rules and uncertainty. No controlled results. | Partially addressed | 04 · 012 · M04 |
| 013 | Matrix ties requirements to decisions, tests and milestones. M03 implementer and M05 independent migration checks separated. | Addressed | 04 · 013 · M03/M05 |
| 014 | Added root, current state and reviewed input list. See [cold-start evidence](RESEARCH.md). | Partially addressed | 05 · 001 · M01 |
| 015 | Selective adoption now requires a problem and trial measure. Byte budgets remain advisory even on subsequent invalid input. See test_integrity. | Addressed | 02 · 004 · M01 |
| 016 | Migration guide adds independent withdrawal, fallback links and review. See test_migration_rehearsal for synthetic parity and rollback. | Addressed | 02 · 013 · M03 |
| 017 | Existing alias and Unicode safeguards retained. Added bounded reads, traversal limits and unsupported-platform rejection. Native macOS and Windows remain open. | Partially addressed | 03 · 008/010 · M03 |
| 018 | Comparative sources pinned and credited. RCS licensing remains pending. | Requires owner input | 05 · M05 |

| Earlier Copilot decision | Status and evidence |
|---|---|
| 1 · thresholds | Addressed in RD-04 and M04 preregistration. No measured gain asserted. |
| 2 · writes | Addressed for exclusive creation in RD-03, test_index and competing-writer test. Automatic replacement deferred. |
| 3 · migration | Addressed in RD-05, test_audit and M03/M05 assignments. Final independent execution outstanding. |
| 4 · resolution | Addressed in RD-03, test_paths, test_portable_grammar and test_forward_and_cross_document_ids. |
| 5 · incremental CLI | Addressed in RD-03. Check, audit and create only. Unseen consumer inventory remains manual. |

## Environment and outstanding verification

The implementation pass ran 36 tests without skips on Linux x86-64 under CPython 3.11.18, 3.12.14 and 3.13.5. All 32 combinations of arm, size, conflict and freshness passed the display assertion. Four fresh D maps passed and four altered D maps reported stale evidence. All five trusted check invocations across the four security fixtures passed. None of those assertions scores agent behavior. The [fresh-session diagnostics](RESEARCH.md) did not establish acceptance.

Run the [suite](../../README.md) and configured check on the exact candidate. Linux tests include real symlinks, hard links, case-distinct names, FIFO rejection, a competing destination and decomposed Unicode entries. The Windows reparse attribute is mocked. No protection against hostile directory swaps is claimed.

Windows and macOS remain unverified. Repeat from trusted full clones on NTFS and APFS. Use `py -3.12 -I -B -m unittest discover -s tools -v` and `py -3.12 -I tools/rcs.py check` on Windows, and the root equivalents on macOS. Record revision, OS, Python, case sensitivity, volume, skips and failures. In disposable copies test real junctions, symlink privileges, reserved names, case-only aliases, Unicode normalization, LF/CRLF, hard links, unsupported links and competing publication. Expect unsafe targets to return 2 without mutation. For exclusive creation verify one winner and unchanged existing bytes. A skip cannot establish support.

The implementer's diff against v1.0 has no moves or deletions. No production migration occurred. M05 must independently repeat the inventory, verify consumers, exercise recovery and resolve licensing before release.
