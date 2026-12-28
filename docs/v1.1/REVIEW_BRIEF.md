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

For each finding use REV-RCS-###, severity (Critical/High/Medium/Low), exact file/section, evidence, failure scenario, alternatives, recommendation and verification acceptance criterion. Separate questions/recommendations from factual contradictions. State what was not tested. Rank release blockers first; do not treat draft as approved. Return review for owner reconciliation before implementation.

Candidate boundary: design only. CLI/schema details and benchmark thresholds are unresolved; mark questions that must be answered prior to M03/M04, not as existing implemented features.
