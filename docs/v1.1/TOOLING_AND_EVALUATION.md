# RCS v1.1 Tooling and Evaluation Requirements (candidate)

## Scope
The table and fixture list are acceptance targets. The pilot below is partial. Core has no tool requirement. Python 3.11+ provides JSON, hashing and filesystem checks without package installation. Shell parsing would make path and schema handling fragile. No network, Git subprocess, document execution or automatic discovery.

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

## Candidate pilot

From a trusted checkout use `python3 -I tools/rcs.py check --root PATH` (default check, current directory). Run on a stable, trusted local Linux filesystem without concurrent changes or nested mounts. Inspect configuration and sources first. Include only public-to-the-project text and code. The tool reads whole files. It cannot identify sensitive files or guard against a hostile process swapping directories. Windows and other platforms remain unevaluated.

Create `rcs.json` only where broken references recur. A minimal example follows.

```json
{"docs":["AGENTS.md","PROJECT_STATE.md","docs/ROADMAP.md"],"statuses":{"milestone":["active","done"]},"budget":4096}
```

- docs is the nonempty exhaustive list of required Markdown inputs for this run. Omitted files including templates and archives are outside coverage. Optional budget reports whole-file bytes per input, including examples, excluding linked files unless listed. It never changes exit status. Measure actual task loads separately.
- Use exact root-relative file paths for docs and evidence. Inline Markdown links and images use containing-directory paths. Use literal spaces and forward slashes. Parent steps in links must remain inside root. No symlinks, case-fold collisions on visited components, absolute paths, dot segments, fragments, encoded paths or queries. HTTP(S) destinations are skipped. Use a single-line link label followed by a parenthesized path without titles or parentheses. Fenced examples are skipped. Reference links and nested destinations can fail checks. Inline code can produce false positives. HTML, multiline links, free text IDs and arbitrary Markdown require manual review.
- Optional canonical records begin at column one with `@rcs ` and one JSON object per line outside fences. Use only for new structured material. Do not mirror prose records. Example below.

```text
@rcs {"kind":"milestone","id":"M1","status":"active"}
```

IDs are unique case-sensitive ASCII letters, digits, underscores or hyphens across listed files. Optional refs is an array of exact IDs. For milestone, requirement, risk and decision declare allowed status strings per kind in statuses. Optional milestone must resolve to a milestone. Decisions also require nonblank decision, context, alternatives, rationale, tradeoffs, consequences and revisit strings.

See [executable examples](../../tools/test_rcs.py) for entity records. Use id as short name, external as known consumers or unknown, reality and verification from the map template, edges as outgoing to/relation/confidence objects. Reverse lookup gives inbound candidates. Each verified entity and verified edge needs its own evidence object with path, locator and lowercase sha256 of exact independent source bytes. Both endpoints must be verified and implemented. A mismatch requires investigation. Locator meaning, external coverage, tests, human approvals, missing annotations and whether inferred relationships hold remain manual checks.

Only enable `"index":true` for repeated ID lookups across documents. Check compares sorted ID/kind/location rows byte for byte. With authorization run `python3 -I tools/rcs.py create --root PATH` to publish a new root rcs-index.tsv by atomic hard link. No configurable destination or replacement. For refresh inspect ownership and preserve the old file separately before creating and comparing. Never move a hand-written file to satisfy the checker.

Exit 0 means the declared subset passed, 1 indicates unresolved references, revision mismatch or index drift, 2 indicates usage, unsupported input, structural or IO failure. Text diagnostics may stop at the first incomplete check. No JSON reporting, graph traversal, state inference, migration automation or separate inventory commands. Use the manual guides for these tasks. Run `python3 -I tools/test_rcs.py` for local regression checks.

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
