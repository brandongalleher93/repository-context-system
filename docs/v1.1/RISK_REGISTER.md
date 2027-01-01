# RCS v1.1 Candidate Risk Register
All entries OPEN. Ratings are initial qualitative judgments for review, not measured probabilities.

| ID | Risk; likelihood/impact | Mitigation and detection | Contingency |
|---|---|---|---|
| RISK-RCS-001 | Bloat; M/H | Independent extensions; measure context/read cost, reject empty scaffolds. | Remove or consolidate unnecessary contracts and indexes. |
| RISK-RCS-002 | Authority drift; M/H | No contract authority, verified parent delegation, overlap and loader tests. | Stop affected edits, reconcile with owner. |
| RISK-RCS-003 | Stale/incomplete map; H/H | Evidence revision and dirty-state review, first-order verification, unknowns. | Fall back to direct code discovery; mark stale. |
| RISK-RCS-004 | False validator confidence; H/H | Explicit coverage and semantic limits; adversarial fixtures; canonical tests. | Disable faulty rule and require manual verification; block unsafe claims. |
| RISK-RCS-005 | Migration data loss or broken external consumers; M/H | Case collision and consumer inventory, approved migration map and parity check. | Stop removal; restore using approved Git recovery. |
| RISK-RCS-006 | Unsafe filesystem/docs-driven execution; M/H | Trusted root and Git metadata, bounded reads, no document commands or network, exclusive index write. | Stop, quarantine tool/config, remediate and retest. |
| RISK-RCS-007 | Misleading evaluation; M/H | Matched fixtures, pre-registered rubric, repeat trials, all results reported. | Repeat or narrow conclusions; no unsupported release claims. |
| RISK-RCS-008 | Compatibility/portability regression; M/H | Core walks, native filesystem tests and explicit skips. | Keep v1.0 available; fix migration or disable optional capability. |
| RISK-RCS-009 | Index drift/overwrites; M/H | Deterministic generation, explicit destination, no authoritative overwrites. | Direct source lookup, reject unsafe writes. |
| RISK-RCS-010 | Budget pressure skips authority; M/H | Advisory only and required-evidence checks. | Load necessary context; report overage and improve routing. |

Owner is release authority. Implementation owners must record detection evidence, remediation and residual risks before closure. See [decisions](DECISION_LOG.md) and [tooling/evaluation](TOOLING_AND_EVALUATION.md).

### Current observations

RISK-RCS-002 and 008 remain release blockers. The [follow-up diagnostics](RESEARCH.md) include a passing repository cold start, an explicit approval stop and rejection of a hostile contract command. Retain earlier failures. A local adapter lost the RCS protocol after the CLI loaded it. Even after correction, the local Qwen model accepted an unauthorized nested override. Apply the [RD-01 operating boundary](DECISION_LOG.md). The independent reviewer found no high-severity M01 issue within the restricted workflow at 2a269b4. The local model failure and unverified hosted automatic startup still preclude broader assurance. Read-only isolation blocked a test write while writable shells accepted it. Unprotected status can rewrite the index. Check the first command and index effects separately from tracked changes. Native platform checks remain open.

RISK-RCS-003 remains open after the a10 miss even though both follow-up pairs distinguished stale from fresh evidence. RISK-RCS-004 remains open because syntactically valid instructions can conflict. RISK-RCS-006 assumes a reviewed, stable local checkout. Under RD-06 and REQ-RCS-014, RISK-RCS-001 and 007 stay open until independent comparisons account for setup and upkeep. Defer individual extensions if bundled gains obscure their contribution.
