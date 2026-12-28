# RCS v1.1 Tooling and Evaluation Requirements (candidate)

## Scope
Documentation contract for future Codex implementation; commands here are not implemented. Candidate stack: local Python 3.11+ CLI using standard library where practical (portable, inspectable, low installation burden); compare alternative language/runtime before implementation if existing project tooling or robust parsing warrants it. No new external dependencies without approval. Use a minimal explicitly declared local config and document grammar rather than heuristic parsing of arbitrary prose. CLI design and schema must be reconciled in M03 before implementation; no network access, telemetry, credential loading or execution of commands found in documents. No requirement to install on Core repositories.

## Requirements and acceptance
| ID | Requirement | Acceptance criterion |
|---|---|---|
| REQ-RCS-001 | Preserve Core compatibility | v1.0 fixture passes cold orientation and needs no new files or tools. |
| REQ-RCS-002 | Root-first scoped routing | Fixture agent identifies relevant scope and resolves or stops on overlap/conflict; root authority remains intact. |
| REQ-RCS-003 | Contract fields | Optional template includes boundaries, paths/IDs, exclusions, dependencies, validation and approval triggers. |
| REQ-RCS-004 | Soft budgets only | Report measurement/estimate and overages; do not omit required evidence; unknown metrics stay unknown. |
| REQ-RCS-005 | Evidence-backed records | Map schema validates ID, reality, verification, revision and source evidence; inferred is distinct from verified. |
| REQ-RCS-006 | Impact verification | Fixture includes inbound, outbound, transitive and external unknowns; stale map triggers source review, not false isolation. |
| REQ-RCS-007 | Structural validation | Detect missing configured required files, broken internal document/path links, duplicate IDs within declared namespace, unknown IDs referenced in configured fields, invalid enum statuses, missing mandatory decision fields, invalid milestone refs; report unsupported syntax as unvalidated. |
| REQ-RCS-008 | Safe path handling | Reject paths escaping root, including symlink traversal; detect case-folded path collisions; no reads outside root, network, or document-driven shell commands. |
| REQ-RCS-009 | Evidence freshness | For configured map entries, flag absent/mismatched revision or unreachable evidence; distinguish stale/unavailable from confirmed incorrect. Never claim semantic validation. |
| REQ-RCS-010 | Reproducible indexes | Identical canonical inputs/config yield byte-identical sorted index; excludes generated output from inputs; check detects stale/missing generated output. |
| REQ-RCS-011 | Predictable CLI | Read-only default, explicit output and deterministic findings; clear exit statuses; no scope/approval inference or silent fixes. |
| REQ-RCS-012 | Controlled evaluation | Pre-registered paired fixtures, task rubrics and run records; compare against v1.0, report all trials and limitations. |
| REQ-RCS-013 | Safe migration | Case collisions, broken links, external unknowns and parity failures detected or reported; no destructive move without authorization. |

## CLI proposal
- rcs validate [--root PATH] [--format text|json]: configured structural checks only; default current root, no writes.
- rcs audit [--root PATH] [--format text|json]: nonmutating inventory, coverage and migration findings, including unknowns; no automatic classified authority.
- rcs status [--root PATH]: display declared profile and state references; never infer task completion.
- rcs map [--root PATH] [--format text|json]: display verified/inferred declared relationships; no edits or fabricated graph.
- rcs index [--root PATH] --check: compare expected generated artifacts; read-only.
- rcs index [--root PATH] --write: write only explicitly configured in-root generated destination(s), with deterministic UTF-8 output and atomic replace; do not overwrite authoritative files. Requires authorization for project mutation.
These are names and semantics proposed, not shipped. In M03 define exact configuration schema, supported frontmatter/Markdown subset, path policy, namespace/status dictionaries and output schemas with fixtures before implementing. A missing config must produce clear usage/coverage diagnostic (not pass) when a command requires one. Configure status sets per artifact because requirements, milestones and risks differ. Placeholder templates, ignored archives and generated outputs must be explicitly classified. Do not check external URLs by fetching them.

## Findings and exit contract
For each finding report rule ID, severity (error/warning/info), relative path, location if known, message, evidence/limitation. Stable ordering by path, location, rule. JSON includes schema_version, checked/skipped coverage, findings, and overall result. Proposed exit codes: 0 completed without errors; 1 configured violations; 2 usage/config/IO/incomplete required check. Warnings do not imply semantic correctness or approval; unvalidated required coverage prevents a success claim. Output should avoid full file contents and secrets.

## Fixture cases
- Valid Core fixture; valid Extended fixture; valid Advanced map.
- Missing target/required file, duplicate ID, malformed/unknown reference, invalid status, missing rationale field, stale index and missing evidence.
- Legitimate code examples/placeholders, filename with spaces, mixed case, Unicode, cycles and overlapping scopes, malformed or unsupported syntax, symlink escape, traversal and generated-file overwrite attempt.
- Dirty worktree touching map evidence; stale revision; missing Git metadata; planned/retired records; unknown external consumer.
- Determinism (two runs identical), read-only commands unchanged filesystem, supported Windows/macOS/Linux path normalization, and no secret/credential/network or shell usage.
Unit and integration tests must assert exit code, findings and no unauthorized filesystem mutations. Never execute validation commands from untrusted Markdown.

## Evaluation protocol
Before M04 freeze baseline commit, candidate revision, fixture version, tool/model version, prompt and task permissions; agree thresholds with owner before collecting results. Use synthetic local fixtures with equally available code, requirements, decisions, tests and project state; only change context architecture, ensuring both arms have equivalent authoritative knowledge. Cover small Core, nested subsystem work, cross-scope dependency work, migration and adversarial stale/conflicting context. Use clean isolated runs, same instructions and time/tool budget, randomize arm order, and repeat at least three trials per task per arm where feasible. Reset worktree and conversation each trial. Never use real secrets, production or paid resources without approval.

Pre-register rubric and expected correct orientation, files, dependencies, approval boundaries, checks and behavior. Score independently/blind to arm where possible. Record context tokens if exposed (otherwise method-labeled estimate or unknown), file reads, routing accuracy, missed/extraneous impacts, unauthorized changes, test pass/task correctness, documentation sync, time and validation coverage. Report paired differences and variability, failures and missing data rather than cherry-pick. Candidate cannot release with unresolved high-severity finding or observed authority/safety/correctness regression; if no meaningful measured benefit on at least one predefined efficiency/discovery metric, narrow or revise before release. Do not extrapolate small fixtures to all repositories.
