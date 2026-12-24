<!-- managed by bakefile; run `bake mc view <path>` to see what you may edit -->

# Contributing

Thank you for your interest in contributing! This repository welcomes contributions from the community.

Adding a LeetCode problem? Do [Development Setup](#development-setup), then [Add one problem with your agent](#add-one-problem-with-your-agent). Anything else: [Other contributions](#other-contributions).

## Development Setup

### Prerequisites

- Git.
- [uv](https://docs.astral.sh/uv/getting-started/installation/), which also downloads the Python version this repository uses.
- [mise](https://mise.jdx.dev/getting-started.html), activated in your shell. It installs the other tools in `.mise.toml`, the `bake` task runner ([bakefile](https://bakefile.wisl.dev/)) and Graphviz included.
- On a minimal Linux, such as a container image: `libatomic1` (`apt-get install libatomic1`), which Node.js needs.
- For a sandboxed coding agent: network access, and write access to the uv cache (`uv cache dir`) and `~/.cookiecutter_replay`.
- For Claude Code on Windows: Developer Mode on, and a clone made with `git clone -c core.symlinks=true <URL>`. The folders in `.claude/skills/` are symbolic links to `.agents/skills/`. Without [symbolic link support](https://gitforwindows.org/symbolic-links.html), git checks them out as small text files and Claude Code does not find the skills.

### Fork and set up

Fork the repository on GitHub, then:

```bash
git clone https://github.com/YOUR_USERNAME/leetcode-py.git
cd leetcode-py
git remote add upstream https://github.com/wislertt/leetcode-py.git

mise trust               # let mise read this repository's .mise.toml
mise install             # the tools, bake included
bake setup-dev           # Python, its packages and the git hooks
bake p-test -p two_sum   # verify the setup
```

## Add one problem with your agent

1. Create a branch: `git checkout -b add-<problem_name>`.
2. Ask your agent for the problem, such as `Add problem 70. Climbing Stairs`. The [`problem-creation` skill](.agents/skills/problem-creation/SKILL.md) holds the steps. Claude Code finds it through `.claude/skills/`. Tell any other agent: `Read .agents/skills/problem-creation/SKILL.md and add problem 70`. For several problems at once, name the [`batch-problem-creation` skill](.agents/skills/batch-problem-creation/SKILL.md): it gives you the commit command, then continue at step 5.
3. Run the checks. They are enough for a new problem, because CI runs the whole test suite.

    ```bash
    bake p-test -p <problem_name>
    bake nb-to-py            # turns playground.ipynb into playground.py
    bake lint --all-tiers    # also writes the docs pages
    bake check-test-cases    # every problem needs at least 11 test cases
    bake check-consistency   # leetcode/ matches the JSON; rebuilds every problem, so it takes minutes
    ```

    Without `GH_TOKEN`, `bake lint --all-tiers` can warn about a GitHub rate limit and still pass.

4. Commit everything that `git status` lists. One problem changes 30 to 40 files:

    - `src/leetcode_py/cli/resources/leetcode/json/problems/<problem_name>.json`, and `json/tags.json5` if you added a tag.
    - `leetcode/<problem_name>/`, with `playground.py` and no `playground.ipynb`.
    - The generated `docs/site/problems/` and `docs/site/catalog/` pages.
    - The problem count in `README.md`, `docs/site/index.mdx` and `docs/site/getting-started/why-leetcode-py.mdx`.

    ```bash
    git add -A
    git commit -m "feat: add <problem title>"
    ```

    The git hooks run `bake lint` and `bake nb-to-py`. When a hook changes a file, the commit stops: run `git add -A` and commit again.

5. Before you open the pull request, check that:

    - The commit holds no `bakefile.py` change and no `.tracker/` file. Undo a `bakefile.py` change with `git fetch upstream && git restore --source="$(git merge-base HEAD upstream/main)" bakefile.py && git commit -am "chore: keep bakefile.py unchanged"`.
    - The statement and examples in `leetcode/<problem_name>/README.md` match LeetCode, and its images load.
    - `solution.py` states the real time and space complexity.
    - The title is a [Conventional Commit](https://www.conventionalcommits.org/), such as `feat: add climbing stairs`.

6. Run `git push origin add-<problem_name>`, then open a pull request on GitHub from your fork to `main` of `wislertt/leetcode-py`.

The sections from "Read first" to "Tickets" are reference for the maintainer and for coding agents. [Workflow](#workflow) lists the checks your pull request gets, and [CODING_STANDARDS.md](CODING_STANDARDS.md) says how code and tests are written here.

## Read first

- Read `CODING_STANDARDS.md` before writing code or reviewing a diff.
- Read `docs/agents/steering.md` before editing a Steering file or reviewing a diff to one.
- Read `docs/agents/pstack/comment-sicko.md` and `docs/agents/pstack/unslop.md` before reviewing a diff.
- Read `GLOSSARY-MAP.md` and the glossaries it lists before naming something new.
- Read `docs/adr/` before changing a decision already made.

## Workflow

- Releases are cut from the `main` branch.
- CI runs these checks on a pull request: `test`, `lint`.
- CI gives each pull request a version with zerv.
- On a pull request from a fork, CI skips the generated jobs that deploy or write, such as `tag-pre-release`. A skipped job there is not a failure.
- A push to `main` runs CD: semantic-release cuts the next `vX.Y.Z` tag and a GitHub release when one is due.
- CI also runs `repo-checks`, on every pull request:
    - `test-reproducibility`, on Linux, macOS and Windows, regenerates `leetcode/` from the JSON templates, compares the result with the committed files, and checks that each problem has [enough test cases](#add-one-problem-with-your-agent).
    - `test-cross-platform` runs the unit tests on macOS and Windows, and the end-to-end test on Linux, macOS and Windows, all on Python 3.11. The end-to-end test builds the wheel, installs it in a clean environment and solves a generated problem with it. It also runs the `bash` blocks of `README.md` and the user docs against that wheel, on Linux and macOS. See `tests/e2e/test_documented_commands.py`. Run it with `bake test-e2e`.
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
- How problem creation works: [Problem creation](https://leetcode-py.wisl.dev/contributing/problem-creation/).
- The `bake` commands of this repo: [Contributor Reference](https://leetcode-py.wisl.dev/contributing/bakefile/), or `bake --help`.

## Other contributions

All other contributions are welcome! This includes:

- Bug fixes and improvements
- Documentation enhancements
- Helper class improvements
- CI/CD workflow enhancements
- Test case enhancements
- New data structure visualizations

**For small changes:** Feel free to open a pull request directly.

**For larger changes:** Please open an issue for discussion first.

Fork and branch as above. Before you commit, run `bake lint`. Before you open the pull request, run `bake lint --all-tiers` and `bake test`.

I'm also open to feedback and suggestions for improving the project!

## Questions?

Open an issue for questions or discussions about contributions.
