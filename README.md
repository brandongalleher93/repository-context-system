# Repository Context System (RCS)

RCS is a reusable context architecture for software repositories used with capable coding agents. It keeps durable project knowledge in Git and uses a small router plus current-state file to progressively disclose the right requirements, architecture, decisions, risks, research, code, and tests for the task at hand.

## v1.1 review candidate
This branch proposes backwards-compatible scoped context and integrity capabilities. It is documentation only; v1.0 remains released on main. Begin review with [the candidate charter](docs/v1.1/PROJECT_CHARTER.md), [decision register](docs/v1.1/DECISION_LOG.md), [roadmap](docs/v1.1/ROADMAP.md), and [risk register](docs/v1.1/RISK_REGISTER.md). No tooling is implemented yet.

## Start Here
1. Read [RCS_SPECIFICATION.md](RCS_SPECIFICATION.md).
2. For a new project, choose the smallest adoption profile and instantiate only the templates the project genuinely needs.
3. For an existing project, follow `guides/MIGRATION_GUIDE.md`.
4. Validate the setup with a fresh agent session using only: `Continue this project.`

## Design Goal
The repository should be sufficient for a new capable agent to determine where the project is, what comes next, what constrains the work, how to validate it, and what requires human approval—without relying on prior conversation history.
