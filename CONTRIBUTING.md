<!-- managed by bakefile; run `bake mc view <path>` to see what you may edit -->

# Contributing

Thank you for your interest in contributing! This repository welcomes contributions from the community.

New here? Pick something in [Ways to Contribute](#ways-to-contribute), then follow [Development Setup](#development-setup) and [Development Workflow](#development-workflow). Those three sections take you from a fork to a pull request.

The sections before them are a reference for the maintainer and for coding agents. From them, a contributor needs only [Setup and checks](#setup-and-checks), a summary of the commands, and [CODING_STANDARDS.md](CODING_STANDARDS.md), which says how code and tests are written here.

## Read first

- Read `CODING_STANDARDS.md` before writing code or reviewing a diff.
- Read `docs/agents/steering.md` before editing a Steering file or reviewing a diff to one.
- Read `docs/agents/pstack/comment-sicko.md` and `docs/agents/pstack/unslop.md` before reviewing a diff.
- Read `GLOSSARY-MAP.md` and the glossaries it lists before naming something new.
- Read `docs/adr/` before changing a decision already made.

## Setup and checks

- Install the `bake` CLI once, globally: `uv tool install "bakefile[locked]"` or `mise use -g 'pipx:bakefile[extras=locked]'`.
- Set up the repo: `bake setup-dev`.
- Quick automated checks (before you commit): `bake lint`.
- Automated checks (before you open a pull request): `bake lint --all-tiers`, then `bake test`.
- Update tools and dependencies: `bake update`.
- Every other command: `bake --help`.

## Workflow

- Releases are cut from the `main` branch.
- CI runs these checks on a pull request: `test`, `lint`.
- CI gives each pull request a version with zerv.
- A push to `main` runs CD: semantic-release cuts the next `vX.Y.Z` tag and a GitHub release when one is due.

## Tickets

Report a bug, ask a question or propose a larger change in a [GitHub issue](https://github.com/wislertt/leetcode-py/issues).

The maintainer's own work is tracked as markdown files under `.tracker/`, committed to git. Read `docs/agents/issue-tracker.md` before reading or writing one; a contribution needs none.

## More to read

- Documentation site: [leetcode-py.wisl.dev](https://leetcode-py.wisl.dev/).
- The `bake` commands of this repo: [Contributor Reference](https://leetcode-py.wisl.dev/contributing/bakefile/).

## Ways to Contribute

### 1. Add New Problems

For adding new LeetCode problems, please refer to the comprehensive guide:

📖 **[LLM-Assisted Problem Creation Guide](https://leetcode-py.wisl.dev/contributing/problem-creation/)**

This document provides detailed instructions for using LLM assistants to generate new problems with proper templates, test cases, and documentation.

**Acceptance Criteria:**

- All GitHub Actions CI checks must pass (includes linting, testing, security scanning, reproducibility verification, and minimum 10 test cases per problem)
- Proper type hints and code formatting
- Complete the solution (documentation is auto-generated)

### 2. Other Contributions

All other contributions are welcome! This includes:

- Bug fixes and improvements
- Documentation enhancements
- Helper class improvements
- CI/CD workflow enhancements
- Test case enhancements
- New data structure visualizations

**For small changes:** Feel free to open a pull request directly.

**For larger changes:** Please open an issue for discussion first.

I'm also open to feedback and suggestions for improving the project!

## Development Setup

### Prerequisites

- **Python 3.11+** - Modern Python runtime
- **uv** - Fast Python package manager ([install guide](https://docs.astral.sh/uv/getting-started/installation/))
- **Bake** - Modern task runner, installed once with `uv tool install "bakefile[locked]"` ([docs](https://bakefile.wisl.dev/))
- **Git** - Version control
- **Graphviz** - Graph visualization, installed by `mise install` from `.mise.toml` ([manual install guide](https://graphviz.org/download/))

## Development Workflow

### 1. Fork and Setup

```bash
# Fork the repository on GitHub, then clone your fork
git clone https://github.com/YOUR_USERNAME/leetcode-py.git
cd leetcode-py
uv sync

# Add upstream remote
git remote add upstream https://github.com/wislertt/leetcode-py.git

# Verify setup
bake test
bake lint
```

### 2. Create Feature Branch

```bash
git checkout -b your-feature-name
```

### 3. Make Changes and Test

```bash
# Test specific problem
bake p-test -p problem_name

# Test all
bake test

# Lint your changes
bake lint

# Generate/regenerate problems (if needed)
bake p-gen -p problem_name
```

### 4. Submit Pull Request

```bash
# Commit and push to your fork
git add .
git commit -m "feat: your descriptive commit message"
git push origin your-feature-name

# Then create a pull request on GitHub from your fork to the main repository
```

**Ensure all GitHub Actions CI checks pass before requesting review.**

## Questions?

Open an issue for questions or discussions about contributions.
