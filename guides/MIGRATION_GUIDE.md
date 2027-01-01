# RCS Migration Guide

## Goal
Migrate an existing repository to RCS without destroying useful documentation, fabricating missing facts, or creating duplicate sources of truth.

## Version Compatibility
An existing v1.0 project may remain Core without rearranging its files. Select an optional capability only for a demonstrated problem. Before changing extensions or moving any files, separate authorized project intent from implemented reality; record the proposed changes and approval requirements.

## Procedure
### 1. Audit Before Editing
Determine from repository evidence:
- project purpose and boundaries;
- existing documentation and authority;
- current milestone/state;
- recent meaningful work;
- active requirements/decisions/risks;
- canonical validation;
- safety/approval boundaries;
- obvious stale or conflicting documents.

Do not rely on prior chat history when testing repository self-sufficiency.

### 2. Classify Existing Artifacts
For each document classify it as:
- retain as authoritative;
- move/rename without semantic change;
- merge into a canonical RCS artifact;
- retain as research/history;
- superseded/archive candidate;
- ambiguous — requires human decision.

### 2a. Plan and approve path changes
Inventory inbound references, relative links, symlinks, build/config paths, CI, external consumers and destination collisions after Unicode NFC normalization and case folding. Check actual target filesystem restrictions as well. The optional checker examines visited components only and cannot certify a migration plan. Ask the owner about consumers outside repository visibility. Record old/new path, classification, referring consumers, corrective edits, parity check and rollback strategy. Require approval before consequential or destructive moves. Prefer links over moves. Work from a clean/explicitly understood Git state and an authorized recoverable baseline; never discard unrelated edits. Copy and verify bytes or semantic equivalence before removing originals. Update all agreed consumers in the same change; unresolved ones block removal.

### 3. Avoid Template-Driven Bureaucracy
Create only artifacts with distinct information to hold. A small repository may need only `AGENTS.md`, `PROJECT_STATE.md`, `README.md`, and one or two context documents.

### 4. Create Layer 1
Create project `AGENTS.md` as the router and `PROJECT_STATE.md` as the current-state pointer. Derive both from repository evidence. Do not invent unknown state.

### 5. Normalize Layer 2 Selectively
Where useful, establish Charter, Requirements, Architecture, Roadmap, Decision Log, Risk Register, and `docs/research/`. Preserve existing strong documents and link to them rather than duplicating them.

### 6. Encode Routing
Add task-specific positive and negative routing. Point to canonical validation and project-specific approval boundaries.

### 6a. Trial one extension at a time
Record the problem, expected gain, maintenance cost, owner and rollback point. Declare only adopted capabilities under explicit root routing. Verify cited relationships and checks. No source relocation is required. See [Scoped Context Guide](SCOPED_CONTEXT_GUIDE.md).

Pilot one route in place first. If adopting the checker, list only reviewed documents, run read-only checks and compare task answers and validation against the baseline. Preserve existing IDs and state pointers. If parity fails, stop rollout, restore the prior routes and consumers from the reviewed diff, withdraw only the pilot additions and repeat the baseline checks. Keep originals until external consumers and rollback are accounted for.

### 6b. Remove or return to Core
Before withdrawal inventory incoming routes, scripts and CI. Restore direct links to authoritative sources and root checks, including any parent restrictions. Preserve unique evidence and decision rationale. Retire index consumers before withdrawing its generator, replace maps with source routes and contracts with direct root routes. If dropping validation, preserve manual checks and account for any remaining index dependency. Retest orientation, links, baseline behavior and relevant consumers before approved cleanup. Stop on unknown ownership. Restore the reviewed pre-trial changes if parity fails.

### 7. Reconcile
Check that state, roadmap, requirements, architecture, decisions, README, code, and tests do not make unexplained contradictory claims. Surface unresolved conflicts.

### 8. Validate
At implementation the maintainer records each source, intended copy, reviewed consumer inventory, external unknowns, verified parity and rollback evidence. Where adopted, run the [read-only audit](../docs/v1.1/TOOLING_AND_EVALUATION.md) for staged pairs. A reviewer must explain and independently check any intentional byte differences. At release an independent verifier repeats the inventory and checks against the frozen tree, exercises recovery and blocks removal on unresolved consumers. When nothing moved, record that result from the diff.
Run canonical repository validation if migration changed executable/configuration content. Documentation-only migration still requires link/path/reference review and Git diff review. Run integrity checks if adopted; verify any old-to-new mapping and external consumers, report unknowns, and test cold-start plus cross-scope tasks if affected.

### 9. Cold-Start Test
Start a fresh coding-agent session and provide only: `Continue this project.`

Pass only if the agent can orient correctly and efficiently without hidden conversational context.

## Migration Rules
- Never fabricate historical decisions or rationale. Mark unknowns or ask the human.
- Do not rewrite working source merely to match RCS structure.
- Do not move files solely for aesthetic consistency if routing can solve discoverability.
- Preserve Git history where practical.
- Project-specific rules may be stricter than RCS/global rules, never weaker.
