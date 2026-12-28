# Independent Review Brief — RCS v1.1

Review the draft PR against the pinned v1.0 baseline and [research](RESEARCH.md). Do not implement, edit or approve the candidate. Identify defects and make recommendations, not silent fixes.

Check in particular:
- preservation of global and root governance, human approvals, intended-versus-implemented distinctions;
- Core backward compatibility and justified optionality;
- localized scope conflicts, missing authority, cross-boundary work;
- stale/inferred/unknown map evidence, transitive and external consumers;
- validator safety, false passes, fixture coverage, deterministic index writes;
- measurement bias, comparable baseline knowledge and practical benchmark costs;
- migration consumer and parity safeguards;
- traceability between spec, templates, decisions, risks, requirements and milestone exit conditions.

For each finding use REV-RCS-###, severity (Critical/High/Medium/Low), exact file/section, evidence, failure scenario, alternatives, recommendation and verification acceptance criterion. Separate questions/recommendations from factual contradictions. State what was not tested. Rank release blockers first; do not treat draft as approved. Continue numbering after the [initial findings](RESEARCH.md) and return the review for owner reconciliation before acceptance.

Review the prototype against its documented subset and the broader acceptance criteria separately. Report missing coverage and unresolved benchmark thresholds before M03/M04 acceptance.

## Verification matrix for the prototype

Compare the candidate head against v1.0 at `12fb0e8ba106c2630a95e959e4342e50a55ea1a8`. The [requirements](TOOLING_AND_EVALUATION.md) are acceptance targets. The following evidence is from the implementer's pass. Independent sign-off and milestone acceptance remain open.

| REQ-RCS | Evidence | Remaining review |
|---|---|---|
| 001 | [Compatibility tests](../../tools/test_compat.py) compare seven templates, ordered authority and continue steps, approved decisions, state, approvals, rationale, milestone and anti-bloat rules against Git. Core is implicit. Both roadmap paths are exercised in fixture construction. | Check additions for semantic drift and run fresh orientation. |
| 002–003 | Root and child templates specify boundaries, routing, exclusions, checks and approvals. The nested fixture checks parent and child links and missing targets. | Walk conflicts, overlaps, missing routes and cycles manually. The CLI cannot infer applicable scopes. |
| 004 | [Pilot tests](../../tools/test_rcs.py) report file bytes over budget while still checking later records. | Task totals and model tokens are unmeasured. |
| 005–006, 009 | Verified imports, reversed caller lookup in the guide, transitive UI exposure, unknown consumers, missing/changed evidence, inferred edges and incompatible endpoints. | Verify actual callers, locator meaning, tests and approval by hand. Missing edges remain unknown. |
| 007–008 | Candidate link subset across all 21 Markdown files, malformed records, typed references, UTF-8 BOM, reserved names, aliases, traversal, ambiguous case and special files. | Review prose IDs, external links and unsupported Markdown. No guarantee under hostile filesystem mutation. |
| 010–011 | Sorted output, repeatability, unchanged check snapshots, invalid inputs, publication failures and a competing destination. Common network and command calls blocked in a test. | Inspect filesystem assumptions and diagnostics. No general sandbox guarantee. |
| 012 | Paired inputs, parity assertions and proposed protocol are ready. | Freeze thresholds with owner before any trial. No empirical results. |
| 013 | [Migration guide](../../guides/MIGRATION_GUIDE.md) covers approval, inventory, recovery and retained source. Synthetic copies exercise the alternate path, broken consumer, byte mismatch despite a passing link check, and rollback. | Verify external consumers and rehearse recovery in the target repository before a real move. No production migration performed. |

## Environment evidence

The [suite](../../README.md) passed 27 tests without skips on Linux x86-64 under CPython 3.11.18, 3.12.14 and 3.13.5. These runs used a local filesystem with hard links, case-distinct names, FIFOs and symlinks. The synthetic display assertion also passed under Python 3.12 for all eight combinations of routing, conflict and roadmap location. This checks fixture behavior only. The Windows reparse attribute was mocked. Decomposed Unicode entries and CRLF were tested on Linux.

Native Windows and macOS remain unverified. Repeat the suite from a full clone on NTFS and APFS (on Windows use `py -3.12 -I -B -m unittest discover -s tools -v`). Record commit, OS, Python, volume, case sensitivity, results and skips. Exercise actual junctions and symlink privileges, Unicode normalization and hard-link publication in disposable copies. Confirm an unavailable feature fails safely. A skip or a simulated attribute cannot establish native support.
