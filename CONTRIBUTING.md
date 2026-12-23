<!-- managed by bakefile; run `bake mc view <path>` to see what you may edit -->

# Contributing

Thank you for your interest in contributing! This repository welcomes contributions from the community.

New here? Go to [Ways to Contribute](#ways-to-contribute), then [Development Setup](#development-setup) and [Development Workflow](#development-workflow). They take you from a clone to a pull request.

You can skip the sections before them. They are a reference for the maintainer and for the coding agents used on this repository, so they name files a contribution does not need. The [Workflow](#workflow) section lists the checks your pull request gets, and [CODING_STANDARDS.md](CODING_STANDARDS.md) says how code and tests are written here.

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
- CI also runs `repo-checks`, on every pull request:
    - `test-reproducibility`, on Linux, macOS and Windows, regenerates `leetcode/` from the JSON templates, compares the result with the committed files, and checks that each problem has [enough test cases](#1-add-new-problems).
    - `test-cross-platform` runs the unit tests on macOS and Windows, and the end-to-end test on Linux, macOS and Windows, all on Python 3.11. The end-to-end test builds the wheel, installs it in a clean environment and solves a generated problem with it. Run it with `bake test-e2e`.
    - `live-scrape` runs `lcpy scrape` against LeetCode. It fails only on `our code broke`, which needs a fix. `LeetCode blocked us` and `LeetCode could not be reached` are warnings on a passing check. A unit test that connects to another host fails, so run it against a saved response.
- CD runs the same checks on `main` after a merge: `test`, `lint` and `repo-checks`, on the same systems and Python versions. The release does not wait for them. Add a check to `.github/workflows/repo-checks.yml`, so both run it.
- GitHub does not block a merge on any check. The maintainer waits for every check to finish, and merges only when all of them pass.
- `semantic-pull-request` checks that the pull request title is a [Conventional Commit](https://www.conventionalcommits.org/), such as `feat: add two sum`.
- `regressed-in` checks the `Regressed-in: vX.Y.Z` lines of the pull request body. Only a fix for a released defect that users saw needs one.
- A pull request from a branch of this repository also gets Trivy and gitleaks scans, a coverage upload and a SonarQube scan. One from a fork gets none of these.
- CI builds the package on every pull request, forks included, and CD builds it for a release. A pull request publishes nothing without the `pre-release` label.
- The maintainer adds the `pre-release` label to publish a pull request to TestPyPI, which works only for a branch of this repository.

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

- Every check your pull request gets passes ([Workflow](#workflow) lists them)
- At least 11 test cases per problem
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

- Git.
- [uv](https://docs.astral.sh/uv/getting-started/installation/), which also downloads the Python version this repository uses.
- [mise](https://mise.jdx.dev/getting-started.html), activated in your shell. It installs the other tools in `.mise.toml`, Graphviz included.
- [Bake](https://bakefile.wisl.dev/), the task runner: `uv tool install "bakefile[locked]"`.
- For a sandboxed coding agent: network access, and write access to the uv cache (`uv cache dir`) and `~/.cookiecutter_replay`.
- For Claude Code on Windows: Developer Mode on, and a clone made with `git clone -c core.symlinks=true <URL>`. The folders in `.claude/skills/` are symbolic links to `.agents/skills/`. Without [symbolic link support](https://gitforwindows.org/symbolic-links.html), git checks them out as small text files and Claude Code does not find the skills.

## Development Workflow

### 1. Fork and Setup

```bash
# Fork the repository on GitHub, then clone your fork
git clone https://github.com/YOUR_USERNAME/leetcode-py.git
cd leetcode-py

# Add upstream remote
git remote add upstream https://github.com/wislertt/leetcode-py.git

# Let mise read this repository's .mise.toml
mise trust

# Install the tools, the Python packages and the git hooks
bake setup-dev --fast

# Verify setup
bake test
```

On macOS, `bake setup-dev` without `--fast` also upgrades every Homebrew package on your machine.

### 2. Create Feature Branch

```bash
git checkout -b your-feature-name
```

### 3. Make Changes and Test

```bash
# Generate/regenerate a problem (if needed)
bake p-gen -p problem_name

# Test specific problem
bake p-test -p problem_name

# Lint your changes
bake lint
```

### 4. Submit Pull Request

```bash
# Run the full checks
bake lint --all-tiers
bake test

# Commit and push to your fork
git add .
git commit -m "feat: your descriptive commit message"
git push origin your-feature-name

# Then create a pull request on GitHub from your fork to the main repository
```

The git hooks run `bake lint` on each commit and convert `.ipynb` notebooks to `.py`. When a hook changes a file, the commit stops: run `git add .` and commit again.

**Ensure every check passes before requesting review.**

## Questions?

Open an issue for questions or discussions about contributions.
