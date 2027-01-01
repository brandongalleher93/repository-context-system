# Repository Context System (RCS)

RCS is a reusable context architecture for software repositories used with capable coding agents. It keeps durable project knowledge in Git and uses a small router plus current-state file to progressively disclose the right requirements, architecture, decisions, risks, research, code, and tests for the task at hand.

## v1.1 review candidate
The owner approved the candidate architecture. [Start at the router](AGENTS.md) for current project work. All four optional extensions remain experimental under [RD-06](docs/v1.1/DECISION_LOG.md). v1.0 remains released on main. Begin review with [the candidate charter](docs/v1.1/PROJECT_CHARTER.md), [decision register](docs/v1.1/DECISION_LOG.md), [roadmap](docs/v1.1/ROADMAP.md), and [risk register](docs/v1.1/RISK_REGISTER.md). Core needs no configuration. For repeated routing misses, try the [scoped guide](guides/SCOPED_CONTEXT_GUIDE.md). For recurring reference drift, see the [checker and limits](docs/v1.1/TOOLING_AND_EVALUATION.md). See the [review brief and verification matrix](docs/v1.1/REVIEW_BRIEF.md) for coverage and open gates.

From a trusted full clone, run `python3 -I -B -m unittest discover -s tools -v` with Python 3.11+ and Git. Run `python3 -I tools/rcs.py check` for this repository's selected documents. The compatibility tests read the pinned v1.0 commit. Adopters need neither a root configuration nor these tests to use Core.

## Start Here
1. Read [RCS_SPECIFICATION.md](RCS_SPECIFICATION.md).
2. For a new project, start with Core and add only justified extensions and instantiate only the templates the project genuinely needs.
3. For an existing project, follow `guides/MIGRATION_GUIDE.md`.
4. Validate the setup with a fresh agent session using only: `Continue this project.`

## Design Goal
The repository should be sufficient for a new capable agent to determine where the project is, what comes next, what constrains the work, how to validate it, and what requires human approval—without relying on prior conversation history.
