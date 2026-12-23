import difflib
import re
import shutil
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Annotated

import typer
from bake import CliTask, ParallelCliTaskRunner, command, console
from bakelib import (
    BaseFactory,
    DeployJob,
    GitHubLabel,
    LintStep,
    LintSteps,
    LocalMarkdownTrackerFactory,
    MintlifySpace,
    PreCommitSpace,
    PythonLibSpace,
    RenovateSpace,
    RootDeployEventsSpace,
    SecurityGitHubActionsSpace,
    TestSteps,
    TestTier,
    UnitDeployEventsSpace,
    ZervFlowFactory,
    ZervFlowGitHubSettingsSpace,
)
from bakelib.managed_content import ManagedContentError, ManagedFile
from bakelib.spaces.github_actions import ZERV_FLOW_PYTHON_LIB
from rich.panel import Panel
from rich.syntax import Syntax
from rich.text import Text

from leetcode_py.tools.generator import batch_format_and_check

problem_option = Annotated[str | None, typer.Option("-p", "--problem")]
force_option = Annotated[bool, typer.Option("-f", "--force")]
DOCS_GEN_STEPS = ["gen-catalog", "gen-problems"]
CONTRIBUTING_START = "# Contributing\n\n## Read first\n"
CONTRIBUTING_INTRO = """\
{% editable intro %}
Welcome a newcomer, and say which sections are for them.
{% endeditable %}
"""
CONTRIBUTING_SETUP_SECTION = re.compile(
    r"^## Setup and checks\n.*?(?=^## |^\{% hook workflow %\})", re.MULTILINE | re.DOTALL
)
CONTRIBUTING_SETUP = """\
## Setup and checks

- Install the `bake` CLI once, globally: `uv tool install "bakefile[locked]"` or \
`mise use -g 'pipx:bakefile[extras=locked]'`.
- Set up the repo: `bake setup-dev`.
- Quick automated checks (before you commit): `bake lint`.
- Automated checks (before you open a pull request): `bake lint --all-tiers`, then `bake test`.
{% hook pre_pr_commands %}
- Update tools and dependencies: `bake update`.
- Every other command: `bake --help`.

"""
CONTRIBUTING_CHECKS = """
- CI also runs `repo-checks`, on every pull request:
    - `test-reproducibility`, on Linux, macOS and Windows, regenerates `leetcode/` from the JSON \
templates, compares the result with the committed files, and checks that each problem has [enough \
test cases](#add-one-problem-with-your-agent).
    - `test-cross-platform` runs the unit tests on macOS and Windows, and the end-to-end test on \
Linux, macOS and Windows, all on Python 3.11. The end-to-end test builds the wheel, installs it in \
a clean environment and solves a generated problem with it. It also runs the `bash` blocks of \
`README.md` and the user docs against that wheel, on Linux and macOS. See \
`tests/e2e/test_documented_commands.py`. Run it with `bake test-e2e`.
    - `live-scrape` runs `lcpy scrape` against LeetCode. It fails only on `our code broke`, which \
needs a fix. `LeetCode blocked us` and `LeetCode could not be reached` are warnings on a passing \
check. A unit test that connects to another host fails, so run it against a saved response.
- CD runs the same checks on `main` after a merge: `test`, `lint` and `repo-checks`, on the same \
systems and Python versions. The release does not wait for them. Add a check to \
`.github/workflows/repo-checks.yml`, so both run it.
- GitHub does not block a merge on any check. The maintainer waits for every check to finish, and \
merges only when all of them pass.
- `semantic-pull-request` checks that the pull request title is a [Conventional \
Commit](https://www.conventionalcommits.org/), such as `feat: add two sum`.
- `regressed-in` checks the `Regressed-in: vX.Y.Z` lines of the pull request body. Only a fix \
for a released defect that users saw needs one.
- A pull request from a branch of this repository also gets Trivy and gitleaks scans, a \
coverage upload and a SonarQube scan. One from a fork gets none of these.
- CI builds the package on every pull request, forks included, and CD builds it for a release. A \
pull request publishes nothing without the `pre-release` label.
- The maintainer adds the `pre-release` label to publish a pull request to TestPyPI, which \
works only for a branch of this repository.
"""
CONTRIBUTING_TICKETS = """\
Report a bug, ask a question or propose a larger change in a [GitHub issue](https://github.com/wislertt/leetcode-py/issues).

The maintainer's own work is tracked as markdown files under `.tracker/`, committed to git. \
Read `docs/agents/issue-tracker.md` before reading or writing one; a contribution needs none.
"""
GITHUB_LABELS = [
    GitHubLabel("bug", "d73a4a", "Something isn't working"),
    GitHubLabel("documentation", "0075ca", "Improvements or additions to documentation"),
    GitHubLabel("duplicate", "cfd3d7", "This issue or pull request already exists"),
    GitHubLabel("enhancement", "a2eeef", "New feature or request"),
    GitHubLabel("good first issue", "7057ff", "Good for newcomers"),
    GitHubLabel("help wanted", "008672", "Extra attention is needed"),
    GitHubLabel("invalid", "e4e669", "This doesn't seem right"),
    GitHubLabel("problem-request", "c5def5", "Request for a new LeetCode problem"),
    GitHubLabel("question", "d876e3", "Further information is requested"),
    GitHubLabel(
        "semantic-release", "ededed", "Added by semantic-release to its failed release issue"
    ),
    GitHubLabel("wontfix", "ffffff", "This will not be worked on"),
]


def add_contributing_intro(template: ManagedFile) -> ManagedFile:
    source = template.read_template()
    if not source.startswith(CONTRIBUTING_START):
        raise ManagedContentError(
            f"template {template.key}: expected it to start with {CONTRIBUTING_START!r}; "
            "update add_contributing_intro in bakefile.py"
        )
    title, body = source.split("\n", 1)
    return ManagedFile.from_text(f"{title}\n\n{CONTRIBUTING_INTRO}{body}")


def drop_contributing_setup(template: ManagedFile) -> ManagedFile:
    source = template.read_template()
    found = CONTRIBUTING_SETUP_SECTION.search(source)
    if not found or found[0] != CONTRIBUTING_SETUP:
        raise ManagedContentError(
            f"template {template.key}: the 'Setup and checks' section is missing or changed; "
            "see bakelib/factories/managed/contributing.md for the new text, carry the change to "
            "the 'Development Setup' text in CONTRIBUTING.md, then update CONTRIBUTING_SETUP in "
            "bakefile.py"
        )
    return ManagedFile.from_text(source[: found.start()] + source[found.end() :])


class MyBakebook(
    ZervFlowFactory,
    ZervFlowGitHubSettingsSpace,
    SecurityGitHubActionsSpace,
    RenovateSpace,
    RootDeployEventsSpace,
    UnitDeployEventsSpace,
    PreCommitSpace,
    MintlifySpace,
    PythonLibSpace,
    LocalMarkdownTrackerFactory,
    BaseFactory,
):
    zerv_flow = ZERV_FLOW_PYTHON_LIB
    ci_build = "always"
    bake_manage_content = True
    ci: bool = False
    problem: str = "maximum_split_of_positive_even_integers"

    # Staged template changed: restore CONTRIBUTING.md and bake.lock, `bake mc sync`, edit blocks
    def _get_managed_files(self) -> dict[str, ManagedFile]:
        # TODO: give bakelib's template a block above "Read first" and a setup section a repo can
        # leave out, then drop this copy
        managed_files = super()._get_managed_files()
        contributing = drop_contributing_setup(managed_files["CONTRIBUTING.md"])
        contributing = add_contributing_intro(contributing)
        return managed_files | {"CONTRIBUTING.md": contributing.take_over_hand_file(into="repo")}

    def _get_github_labels(self) -> list[GitHubLabel]:
        return [*super()._get_github_labels(), *GITHUB_LABELS]

    def _get_contributing_workflow(self) -> str:
        return (super()._get_contributing_workflow() or "") + CONTRIBUTING_CHECKS

    def _get_contributing_tickets(self) -> str:
        return CONTRIBUTING_TICKETS

    def _get_lint_steps(self, **options: object) -> LintSteps:
        def script(name: str, *, at: str, parallel: bool = False) -> LintStep:
            return self._command_lint_step(
                f"uv run python scripts/{name}.py", tier="fast", at=at, parallel=parallel
            )

        return (
            super()
            ._get_lint_steps(**options)
            .add(
                {
                    "gen-catalog": script("gen_catalog", at="format"),
                    "gen-problems": script("gen_problems", at="format"),
                    "sort-tags": script("sort_tags", at="check", parallel=True),
                    "check-tag-problems": script("check_tag_problems", at="check", parallel=True),
                    "check-descriptions": script("check_descriptions", at="check", parallel=True),
                }
            )
        )

    def _get_required_cli_tools(self) -> dict[str, set[Path] | None]:
        return super()._get_required_cli_tools() | {"dot": None}

    def _get_test_folders(self) -> dict[TestTier, str]:
        return {"unit": "tests/", "e2e": "tests/e2e/"}

    def _get_test_steps(self, **options: object) -> TestSteps:
        durations = options.get("durations")
        unit = self._pytest_step(
            "tests/ leetcode/",
            tier="unit",
            durations=durations,
            extra_args="--ignore=tests/e2e",
            parallel=True,
        )
        e2e = self._pytest_step(
            "tests/e2e/", tier="e2e", durations=durations, coverage_report=False, parallel=True
        )
        return (
            super()
            ._get_test_steps(**options)
            .replace("pytest-unit", unit)
            .replace("pytest-e2e", e2e)
        )

    def _get_deploy_jobs(self) -> list[DeployJob]:
        return [
            *super()._get_deploy_jobs(),
            DeployJob("cd", "test-pypi"),
            DeployJob("ci", "test-pypi", when="pre-release-label"),
        ]

    def is_problem_exist(self, problem: str) -> Path:
        problem_path = Path(f"leetcode/{problem}")
        if not problem_path.is_dir():
            console.error(f"Problem '{problem}' not found in leetcode/ directory")
            raise typer.Exit(1)

        return problem_path

    @command("p-test", help="Run problem specific tests")
    def problem_test(self, problem: problem_option = None):
        problem = problem or self.problem
        problem_path = self.is_problem_exist(problem)
        tests_path = str(problem_path / "test_solution.py")
        self._test(tests_paths=tests_path, verbose=True, coverage_report=False)

    @command("p-gen", help="Generate specific problem")
    def problem_gen(self, problem: problem_option = None, force: force_option = False):
        problem = problem or self.problem
        console.echo(f"Generating problem: {problem}")
        self.ctx.run(
            f"uv run lcpy gen -s {problem} -o leetcode {'--force' if force else ''}".strip()
        )

    @command("p-del", help="Delete specific problem directory")
    def problem_delete(self, problem: problem_option = None):
        problem = problem or self.problem
        problem_path = self.is_problem_exist(problem)
        shutil.rmtree(problem_path)
        console.echo(f"Deleted: {problem_path}")

    def _convert_notebooks_to_python(self, base_dir: Path = Path("leetcode")) -> None:
        notebooks = list(base_dir.rglob("*.ipynb"))
        if not notebooks:
            return
        batches = [notebooks[i : i + 20] for i in range(0, len(notebooks), 20)]
        dry_run = self.ctx.dry_run
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as jupyter_dir:
            tasks = [
                CliTask(
                    name=f"notebooks {number}/{len(batches)}",
                    command=["uv", "run", "jupytext", "--to", "py:percent", *map(str, batch)],
                    # jupytext signs notebooks in a SQLite file here, which parallel batches lock
                    env={
                        "JUPYTER_DATA_DIR": str(Path(jupyter_dir, str(number), "data")),
                        "IPYTHONDIR": str(Path(jupyter_dir, str(number), "ipython")),
                    },
                )
                for number, batch in enumerate(batches, start=1)
            ]
            ParallelCliTaskRunner(tasks, max_workers=8, fail_fast=True, dry_run=dry_run).run()
        if dry_run:
            return

        for notebook in notebooks:
            notebook.unlink()

    @command("nb-to-py", help="Convert all .ipynb to .py and delete .ipynb")
    def notebook_to_python(self):
        console.echo("Converting all .ipynb files in leetcode/ to .py files...")
        self._convert_notebooks_to_python()
        if not self.ctx.dry_run:
            console.success("Conversion complete. All .ipynb files converted to .py and deleted.")

    @command("brand", help="Regenerate brand assets into docs/site/img/brand/")
    def brand(self):
        console.echo("Regenerating brand assets...")

        self.ctx.run(
            "cd scripts/branding && "
            "uv run python3 gen_mark.py && "
            "uv run --with fonttools python3 gen_wordmark.py && "
            "uv run --with fonttools python3 gen_lockup.py && "
            "uv run --with pillow python3 gen_pngs.py && "
            "uv run --with fonttools --with pillow python3 gen_og.py && "
            "mkdir -p ../../docs/site/img/brand && "
            "cp .cache/leetcode-py-*.svg .cache/leetcode-py-mark-*.png .cache/favicon* "
            ".cache/apple-touch-icon.png .cache/og-card-*.png ../../docs/site/img/brand/"
        )

        console.success("Brand assets regenerated into docs/site/img/brand/")

    @command("check-test-cases", help="Find problems with few test cases")
    def check_test_cases(
        self,
        threshold: Annotated[
            int,
            typer.Option("-t", "--threshold", help="Show problems with test cases <= threshold"),
        ] = 10,
        max: Annotated[
            str,
            typer.Option(
                "-m", "--max", help="Maximum number of results to show ('none' for no limit)"
            ),
        ] = "none",
    ):
        console.echo("Checking test case coverage...")
        self.ctx.run(
            "uv run python src/leetcode_py/tools/check_test_cases.py "
            f"--threshold={threshold} --max={max}"
        )

    @command("gen-all-problems", help="Delete all problems and regenerate from JSON templates")
    def gen_all_problems(self, force: force_option = False):
        console.echo("This will DELETE all existing problems and regenerate from JSON templates.")

        if not self.ci and not typer.confirm("Are you sure?"):
            raise typer.Exit(0)

        console.echo("Deleting existing problems...")

        if Path("leetcode").exists():
            shutil.rmtree(Path("leetcode"))

        console.echo("Generating all problems...")
        force_flag = "--force" if force else ""
        self.ctx.run(f"uv run lcpy gen --all -o leetcode {force_flag}".strip())

    # leetcode/ is generated from JSON templates via `lcpy gen --all`:
    #   src/leetcode_py/cli/resources/leetcode/json/problems/*.json (source of truth)
    #   + src/.../leetcode/{{cookiecutter.problem_name}}/ (cookiecutter template)
    #   → leetcode/<problem_name>/{solution.py, test_solution.py, helpers.py, ...}
    #
    # To fix drift: edit the JSON file in src/.../json/problems/, NOT the generated file.
    @command("check-consistency", help="Check leetcode/ consistency with JSON source of truth")
    def check_consistency(
        self,
        backup_dir: Annotated[
            str | None,
            typer.Option("-b", "--backup", help="Path to backup directory (auto if omitted)"),
        ] = None,
    ):
        leetcode_path = Path("leetcode")

        if not leetcode_path.exists():
            console.error("leetcode/ directory not found")
            raise typer.Exit(1)

        if backup_dir is not None:
            backup_path = Path(backup_dir)
            if not backup_path.exists():
                console.error(f"Backup directory not found: {backup_dir}")
                raise typer.Exit(1)
            self._run_consistency_check(leetcode_path, backup_path)
            return

        # Fixed workdir: cleaned before use and removed after, so it never grows.
        # The working tree is swapped out by RENAME (no copytree) and restored the
        # same way; only the diff window ever holds the regenerated tree.
        workdir = Path(".cache/check-consistency")
        backup_path = workdir / "backup"
        gen_path = workdir / "generated"

        if backup_path.exists():
            console.error(
                ".cache/check-consistency/backup exists from an earlier interrupted run. "
                "Restore it with `mv .cache/check-consistency/backup leetcode` "
                "(after removing the stub leetcode/), or delete it, then re-run."
            )
            raise typer.Exit(1)

        shutil.rmtree(workdir, ignore_errors=True)
        workdir.mkdir(parents=True)

        problems_json_dir = Path("src/leetcode_py/cli/resources/leetcode/json/problems")
        problems = sorted(p.stem for p in problems_json_dir.glob("*.json"))
        self._parallel_gen(problems, gen_path)

        leetcode_path.rename(backup_path)
        gen_path.rename(leetcode_path)
        try:
            console.echo("Converting notebooks to .py...")
            self._convert_notebooks_to_python(leetcode_path)
            console.echo("Formatting generated files...")
            # lint() runs `ruff format --exit-non-zero-on-format`, so the fresh
            # tree must already be ruff-clean before lint starts. ty is skipped
            # here because lint's own ty pass covers it (was 2 passes before).
            batch_format_and_check([leetcode_path], run_ty=False)
            console.echo("Linting generated files...")
            self.lint(exclude=DOCS_GEN_STEPS)
            self._run_consistency_check(leetcode_path, backup_path)
        finally:
            console.echo("Restoring original leetcode/...")
            shutil.rmtree(leetcode_path)
            backup_path.rename(leetcode_path)
            shutil.rmtree(workdir)
            # the lint above skips the docs generators, which would have read stub solutions
            self.ctx.run("uv run python scripts/gen_problems.py")
            self.ctx.run("uv run python scripts/gen_catalog.py")

    def _parallel_gen(self, problems: list[str], output_dir: Path, workers: int = 8) -> None:
        """Generate problems in concurrent `lcpy gen` chunks. cookiecutter is not
        thread-safe, so the parallelism comes from subprocesses, not threads."""
        chunk_size = -(-len(problems) // workers)
        chunks = [problems[i : i + chunk_size] for i in range(0, len(problems), chunk_size)]
        console.echo(f"Generating {len(problems)} problems in {len(chunks)} parallel chunks...")

        def run_chunk(chunk: list[str]) -> subprocess.CompletedProcess[str]:
            cmd = ["uv", "run", "lcpy", "gen"]
            for slug in chunk:
                cmd += ["-s", slug]
            cmd += ["-o", str(output_dir), "--force", "--no-check"]
            return subprocess.run(cmd, capture_output=True, text=True)

        with ThreadPoolExecutor(max_workers=len(chunks)) as pool:
            results = list(pool.map(run_chunk, chunks))

        failed = [r for r in results if r.returncode != 0]
        for r in failed:
            output = r.stderr.strip() or r.stdout.strip()
            console.error(f"gen chunk failed:\n{output[-2000:]}")
        if failed:
            # Abort BEFORE the swap so the working tree is never touched.
            raise typer.Exit(1)

    def _run_consistency_check(self, leetcode_path: Path, backup_path: Path) -> None:
        files_to_check = [
            "README.md",
            "__init__.py",
            "helpers.py",
            "test_solution.py",
            "playground.py",
        ]
        drifted_files: list[str] = []
        drifted_problems: set[str] = set()

        for problem_dir in sorted(leetcode_path.iterdir()):
            if not problem_dir.is_dir():
                continue

            problem_name = problem_dir.name
            backup_problem = backup_path / problem_name

            if not backup_problem.exists():
                console.echo(f"  New problem (not in backup): {problem_name}")
                continue

            for filename in files_to_check:
                current_file = problem_dir / filename
                backup_file = backup_problem / filename

                if not current_file.exists() and not backup_file.exists():
                    continue

                if current_file.exists() != backup_file.exists():
                    relative = f"leetcode/{problem_name}/{filename}"
                    drifted_files.append(relative)
                    drifted_problems.add(problem_name)
                    status = "missing in backup" if backup_file.exists() else "missing in generated"
                    console.error(f"  Drift: {relative} ({status})")
                    continue

                current_text = current_file.read_text(encoding="utf-8")
                backup_text = backup_file.read_text(encoding="utf-8")

                if filename == "playground.py":
                    current_text = self._strip_jupytext_metadata(current_text)
                    backup_text = self._strip_jupytext_metadata(backup_text)

                if current_text != backup_text:
                    relative = f"leetcode/{problem_name}/{filename}"
                    drifted_files.append(relative)
                    drifted_problems.add(problem_name)
                    diff = difflib.unified_diff(
                        backup_text.splitlines(),
                        current_text.splitlines(),
                        fromfile=f"committed/{relative}",
                        tofile=f"generated/{relative}",
                        lineterm="",
                    )
                    diff_text = "\n".join(diff)
                    syntax = Syntax(diff_text, "diff", theme="monokai")
                    console.err.print(
                        Panel(
                            syntax,
                            title=f"[bold red]Drift:[/] {relative}",
                            border_style="red",
                            padding=(0, 1),
                        )
                    )

        if drifted_files:
            console.echo("")
            console.error(
                f"Consistency check FAILED: {len(drifted_problems)} problem(s) "
                f"have drift across {len(drifted_files)} file(s)"
            )
            fix_text = Text.from_markup(
                "[bold]Fix:[/] update JSON or generated file so they stay consistent.\n\n"
                "[dim]JSON:[/]     "
                "src/leetcode_py/cli/resources/leetcode/json/problems/<problem>.json\n"
                "[dim]Template:[/] "
                "src/leetcode_py/cli/resources/leetcode/{{cookiecutter.problem_name}}/"
            )
            console.err.print(Panel(fix_text, border_style="yellow", padding=(0, 2)))
            raise typer.Exit(1)

        console.success("Consistency check PASSED: all files match JSON source of truth")

    @staticmethod
    def _strip_jupytext_metadata(text: str) -> str:
        return re.sub(r"^# ---\n#.*?\n# ---\n", "", text, count=1, flags=re.DOTALL)


bakebook = MyBakebook()
