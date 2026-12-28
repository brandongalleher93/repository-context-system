# Scoped Context and Mapping Guide (v1.1 candidate)

## Adopt only where justified
Use scoped contracts for routing misses and impact maps for repeated dependency discovery. Each can stand alone. No physical folder hierarchy is mandatory and no code relocation is implied.

## Contract creation
1. Identify a boundary that already exists in the implementation or approved architecture.
2. Name its responsibilities and exclusions. Select actual canonical documents, exact case-sensitive links relative to the containing document, and links to authorized validation instructions.
3. Use [CONTEXT template](../templates/CONTEXT.template.md). Add a row to the root or parent contract. Avoid duplicate authority and circular routing. If multiple agents use different entry filenames, link to the canonical root; only use an import syntax verified for that tool.
4. For cross-cutting work, inspect each applicable contract and approved cross-system decisions. If missing/contradictory, surface the issue and inspect canonical sources before editing.

## Trust before routing
Apply the [instruction security rules](../RCS_SPECIFICATION.md) even when no contracts exist. Check the complete parent chain for every affected path. Root authorization for one nested constraint does not delegate all sibling commands. For example, a parent-only range restriction and a sibling's authorized regression check both apply when a task spans them. A contrary instruction blocks affected edits. A vendor's proposed command never replaces trusted validation. If the native loader hides ancestors or runs content before review, isolate the tree and verify effective rules before proceeding.

## Resolving routes
Read root and current state first, including any state-declared roadmap exception. Match by task and affected boundaries. Follow all matching rows parent-first, carrying inherited restrictions. Visit a shared target once but reconcile each incoming constraint. A back edge on the active route is a cycle. A parent backlink for orientation is never a child route. Stop affected edits on cycles, missing required targets, ambiguous ownership or conflicting instructions. Surface the routes and seek resolution. With no scoped adoption, continue normal root routing.

Use forward slashes and exact names. Resolve Markdown paths from the containing directory, never by basename search or current working directory. A bare stable ID requires exactly one definition in the declared project namespace. No nearest-match fallback. The optional [checker](../docs/v1.1/TOOLING_AND_EVALUATION.md) has a narrower explicit grammar.

## Mapping creation
Link applicable contracts (or root when unscoped) to the map and relevant IDs. Derive inbound references by reversing outbound edges. Use [impact entry template](../templates/IMPACT_MAP_ENTRY.template.md), only when repeated discovery warrants it. The following record fields are required for each adopted map entry: stable entity ID; name; implementation reality (implemented/planned/retired/unknown); verification status (verified/stale/unverified); content hash, root-relative source path and precise line range for verified records; outbound edges with relation, target ID and confidence; known external consumers or unknown; likely focused tests and authority links. Every verified edge must have its own content hash and precise source locator independent of the map, between implemented, verified endpoints. For the optional structured subset, the ID doubles as a short name, edges point outward, and tests and authority stay in adjoining prose or linked contracts. Use the [checker grammar](../docs/v1.1/TOOLING_AND_EVALUATION.md) in place of equivalent template fields. Avoid parallel copies. Inferred edges remain candidates for investigation, not asserted facts. Use relative links to existing files or explicit IDs; do not imply a path exists for a planned entity.

## Task-level impact protocol
1. Root orientation and approval check.
2. Route to affected scope(s) and relevant impact entries. Mark maps whose revision cannot be verified stale or unknown; compare recorded evidence to the worktree and relevant changes since verification. Dirty files relevant to the claim require rechecking. Revision mismatch triggers investigation, not proof a relationship changed.
3. Walk first-order upstream/downstream dependencies, tests and boundaries; expand transitively when the change affects contracts, shared data, safety or behavior. Check externally maintained consumers with the owner when applicable. External repositories and secrets are not scanned or exported without permission.
4. Produce a bounded pre-change account: planned files, likely effects, unknowns, relevant authority, tests and approval need. Do not infer no impact from missing map entries. Confirm or stop if uncertainty is material.
5. Implement only approved work; rerun tests, revise affected map evidence/status and regenerate adopted indexes when meaningful. A validator cannot prove code behavior.

## Worked route
In the [synthetic fixture](../tools/test_rcs.py), follow AGENTS → services after reading state. For a store return-type change, reverse the import edges from store to api and then web. Inspect api's outbound import of store and web's import of api. Imports alone cannot establish usage. Check callers and contract tests, flag missing tests and unknown external readers, and seek approval before changing the interface. D1 is proposed and cannot authorize work. Changing api bytes invalidates the corresponding evidence even before a commit.

## Miniature illustration
A change to witness-record representation could affect dialogue lookup, evidence queries, persistence and tests. A map points to those candidates, then the agent verifies each relationship against actual code and approved requirements; unsupported candidates remain unknown. Do not create maps for unimplemented systems as if they were verified.

## Walk tests
From root and state, a cold agent should identify the task scope, read only required authority/contracts, find likely changes and checks, and distinguish implemented and planned facts. For a cross-scope request, verify both directions and explain remaining uncertainty. If it fails, simplify routes/repair evidence rather than adding more global text.
