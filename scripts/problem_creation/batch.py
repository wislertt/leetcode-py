"""Keep the state of one problem batch, so it can stop and resume at any step.

Usage: uv run python scripts/problem_creation/batch.py <command> --help

The state is in .scratch/batch at the root of the worktree. Each attempt at a problem has its own
file there, so workers that finish at the same moment never write to the same one.
"""

import argparse
import ast
import filecmp
import io
import json
import os
import re
import secrets
import shutil
import subprocess
import sys
import tempfile
import time
from collections import Counter, defaultdict
from collections.abc import Iterable
from dataclasses import asdict, dataclass, field
from pathlib import Path
from string import Template

import typer
from insert_tag import insert_tag
from next_problem import FALLBACK_MAX_PROBLEM, get_next_problems
from ruff.__main__ import find_ruff_bin

from leetcode_py.cli.utils.resources import get_template_path
from leetcode_py.tools.generator import batch_format_and_check, generate_problem
from leetcode_py.tools.scraper import LeetCodeScraper, PremiumProblemError

BATCH = Path(".scratch/batch")
MANIFEST = BATCH / "manifest.txt"
TARGET = BATCH / "target.json"
ATTEMPTS = BATCH / "attempts"
RESUMED = BATCH / "resumed"
BACKUPS = BATCH / "backups"
PROMPTS = BATCH / "prompts"
REPORTS = BATCH / "reports"
PROMPT = Path(__file__).parents[2] / ".agents/skills/batch-problem-creation/agent-prompt.md"

PROBLEMS = Path("src/leetcode_py/cli/resources/leetcode/json/problems")
FOLDERS = Path("leetcode")
BAKEFILE = Path("bakefile.py")
UNSCRAPABLE = Path("scripts/problem_creation/problem_lists/unscrapable.py")
PAGES = Path("docs/site/problems")
CATALOG = Path("docs/site/catalog")
COUNT_FILES = ("README.md", "docs/site/index.mdx", "docs/site/getting-started/why-leetcode-py.mdx")
COUNT = re.compile(r"(?<=problem-count:start).*?(?=problem-count:end)", re.DOTALL)
STUB = "# TODO: Implement"
# An odd run of backslashes escapes the bracket; the lookaheads require all four parts of a word
SPELLED_CLASS = re.compile(
    r"(?<!\\)(?:\\\\)*"
    r"\[\^?(?:0-9|(?=[^]]*a-z)(?=[^]]*A-Z)(?=[^]]*0-9)(?=[^]]*_)(?:a-z|A-Z|0-9|_){4})\]"
)
TAKES_PATTERN = frozenset(
    ["compile", "search", "match", "fullmatch", "split", "findall", "finditer", "sub", "subn"]
)
STATUS_LINE = re.compile(r"^\W*status\W+(PASS|FAIL)\b", re.MULTILINE)
FACTS = re.compile(r"^\W*facts\b\W*?:[ *]*(.*)", re.MULTILINE | re.DOTALL)
EXAMPLES = re.compile(r"^\W*examples\b\W*?:[ *]*(.*)", re.MULTILINE)
ALL_INCLUDED = re.compile(r"all( \d+| two| three)?( official)?( examples)?( are)? included", re.I)


@dataclass
class Problem:
    number: int
    tag: str
    source: str
    name: str
    skipped: bool = False


@dataclass
class Attempt:
    number: int
    index: int
    token: str
    spawned: float
    start: float | None = None
    end: float | None = None
    result: str = "RUNNING"
    name: str = ""
    existed: list[str] = field(default_factory=list)
    old_backups: list[str] = field(default_factory=list)

    @property
    def path(self) -> Path:
        return _attempt_path(self.number, self.index)

    @property
    def prompt(self) -> Path:
        return PROMPTS / f"{self.token}.md"

    @property
    def report(self) -> Path:
        return REPORTS / f"{self.token}.md"

    def read_report(self) -> str:
        return self.report.read_text(encoding="utf-8") if self.report.exists() else ""

    def reported_result(self) -> str | None:
        """Return the result of a complete report, and None without one."""
        text = self.read_report()
        logged = STATUS_LINE.search(text)
        return logged[1] if logged and FACTS.search(text) else None


def _attempt_path(number: int, index: int) -> Path:
    return ATTEMPTS / f"{number}-{index}.json"


def _git(*args: str, stdin: str | None = None) -> str:
    # bytes, because text mode would rewrite line endings on Windows
    data = None if stdin is None else stdin.encode()
    return subprocess.run(
        ["git", *args], input=data, stdout=subprocess.PIPE, check=True
    ).stdout.decode()


def _record(line: str) -> None:
    with MANIFEST.open("a", encoding="utf-8") as file:
        file.write(f"{line}\n")


def _read_manifest() -> tuple[dict[int, Problem], set[int]]:
    """Return the problems by number, and the numbers LeetCode does not have."""
    problems: dict[int, Problem] = {}
    not_found: set[int] = set()
    lines = MANIFEST.read_text(encoding="utf-8").splitlines() if MANIFEST.exists() else []
    for line in lines:
        kind, number, *rest = line.split(maxsplit=4)
        if kind == "QUEUE":
            tag, source, name = rest
            problems[int(number)] = Problem(int(number), tag, source, name)
        elif kind == "SKIP":
            problems[int(number)].skipped = True
        else:
            not_found.add(int(number))
    return problems, not_found


def _write_attempt(attempt: Attempt, *, new: bool = False) -> None:
    """Write through a temporary file, so no reader sees half a file."""
    draft = attempt.path.with_suffix(f".{secrets.token_hex(4)}")
    draft.write_text(json.dumps(asdict(attempt)), encoding="utf-8")
    if not new:
        draft.replace(attempt.path)
        return
    try:
        os.link(draft, attempt.path)
    except FileExistsError:
        sys.exit(f"#{attempt.number} was spawned at the same moment by another command")
    finally:
        draft.unlink()


def _read_attempts() -> dict[int, list[Attempt]]:
    attempts: dict[int, list[Attempt]] = defaultdict(list)
    for path in ATTEMPTS.glob("*.json"):
        attempt = Attempt(**json.loads(path.read_text(encoding="utf-8")))
        attempts[attempt.number].append(attempt)
    for tries in attempts.values():
        tries.sort(key=lambda attempt: attempt.index)
    return attempts


def _state(problem: Problem, tries: list[Attempt]) -> str:
    """Only the newest attempt decides, so an older one can never end it."""
    if problem.skipped:
        return "skipped"
    result = tries[-1].result if tries else ""
    return {"RUNNING": "running", "PASS": "done"}.get(result, "waiting")


def _backup_of(name: str) -> Path:
    return FOLDERS / f"{name}_backup"


def _page_of(name: str) -> Path:
    return PAGES / f"{name.replace('_', '-')}.mdx"


def _names_by_number() -> dict[int, set[str]]:
    """Read the numbers as text, because a worker can die halfway through a JSON file."""
    names: dict[int, set[str]] = {}
    for path in PROBLEMS.glob("*.json"):
        text = path.read_text(encoding="utf-8", errors="replace")
        if match := re.search(r'"problem_number"\s*:\s*"?(\d+)', text):
            names.setdefault(int(match[1]), set()).add(path.stem)
    return names


def _is_no_folder(path: Path) -> bool:
    return path.is_symlink() or path.is_file()


def _has_files(folder: Path) -> bool:
    """Return False for a folder that a branch switch left with nothing but its __pycache__."""
    if _is_no_folder(folder):
        return True
    return folder.exists() and any(path.name != "__pycache__" for path in folder.iterdir())


def _names_of(problem: Problem, by_number: dict[int, set[str]]) -> set[str]:
    """Return every name this problem has on disk, finished or not."""
    names = by_number.get(problem.number, set())
    guess = problem.name.replace("-", "_")
    claimed = any(guess in others for others in by_number.values())
    folders = (FOLDERS / guess, _backup_of(guess))
    found = (PROBLEMS / f"{guess}.json").exists() or any(map(_has_files, folders))
    if not claimed and found:
        return names | {guess}
    return names


def _clear_leftover(folder: Path) -> None:
    """Remove a folder without files, which `bake p-gen` would refuse as an existing problem."""
    if folder.exists() and not _has_files(folder):
        shutil.rmtree(folder)


def _is_stub(solution: Path) -> bool:
    text = solution.read_text(encoding="utf-8") if solution.exists() else ""
    return not text.strip() or STUB in text


def _settle_backup(name: str) -> None:
    """Move a backup out of the way. It is older than any real solution in the folder."""
    folder, backup = FOLDERS / name, _backup_of(name)
    if not backup.exists():
        return
    if _is_stub(folder / "solution.py") and not _is_stub(backup / "solution.py"):
        folder.mkdir(exist_ok=True)
        shutil.copy(backup / "solution.py", folder / "solution.py")
    BACKUPS.mkdir(exist_ok=True)
    shutil.move(backup, BACKUPS / f"{name}-{time.time_ns()}")


def _settle_backups(names: Iterable[str], old_backups: list[str]) -> None:
    """Leave the backup of a name in old_backups: it is older than the batch, not a worker's."""
    for name in names:
        if name not in old_backups:
            _settle_backup(name)


def _test_command(name: str) -> str:
    return f"bake p-test -p {name} > .scratch/batch/{name}_test.log 2>&1"


def _defect(name: str) -> str | None:
    folder = FOLDERS / name
    if not re.fullmatch(r"[a-z][a-z0-9_]*", name):
        return f"{name} is not a snake_case name"
    if _is_stub(folder / "solution.py"):
        return f"{folder}/solution.py is missing or a stub"
    missing = [
        p for p in (PROBLEMS / f"{name}.json", folder / "test_solution.py") if not p.exists()
    ]
    if missing:
        return f"{missing[0]} is missing"
    return _sonar_defect(folder / "solution.py")


def _sonar_defect(solution: Path) -> str | None:
    """Refuse what SonarCloud flags and `bake lint` lets through, because stubs would fail it."""
    check = [find_ruff_bin(), "check", "--isolated", "--preview", "--select", "ARG,FURB113"]
    found = subprocess.run(
        [*check, "--quiet", "--output-format", "concise", solution],
        capture_output=True,
        encoding="utf-8",
        check=False,
    )
    if not found.returncode:
        return _regex_defect(solution)
    return (
        f"{found.stdout}{found.stderr}{solution.as_posix()} needs a `del` for each unused "
        "parameter and one `extend` for consecutive `append` calls. When an `append` reads what "
        "the one before it added, do not merge them: compute its value into a name between the "
        "two calls"
    )


def _regex_defect(solution: Path) -> str | None:
    """Refuse a spelled-out digit or word class in a `re` pattern (SonarCloud S6353)."""
    for node in ast.walk(ast.parse(solution.read_bytes())):
        match node:
            case ast.Call(
                func=ast.Attribute(value=ast.Name(id="re"), attr=function),
                args=[ast.Constant(value=str(pattern)), *_],
            ) if function in TAKES_PATTERN and SPELLED_CLASS.search(pattern):
                return (
                    f"{solution.as_posix()}:{node.lineno}: write `\\d` for `[0-9]` and `\\w` "
                    "for `[A-Za-z0-9_]` (`\\D` and `\\W` for the negated ones). `\\d` and `\\w` "
                    "also match non-ASCII characters, so input not limited to ASCII needs "
                    "`flags=re.ASCII`"
                )
    return None


def _refuse_running(problems: list[Problem], attempts: dict[int, list[Attempt]]) -> None:
    for problem in problems:
        tries = attempts[problem.number]
        if _state(problem, tries) == "running":
            sys.exit(f"{tries[-1].token} still runs: finish it as LOST first")


def _made_by_batch(chosen: list[Problem], attempts: dict[int, list[Attempt]]) -> list[Path]:
    """Return the files to remove for these problems."""
    paths = _paths_of_batch(chosen, attempts)
    return [path for path in paths if path.exists() and not _is_tracked(path)]


def _paths_of_batch(chosen: list[Problem], attempts: dict[int, list[Attempt]]) -> list[Path]:
    """Return where the batch writes these problems, a JSON file last because it has the name."""
    kept = {name for tries in attempts.values() for tried in tries for name in tried.existed}
    others = attempts.keys() - {problem.number for problem in chosen}
    kept |= {tried.name for number in others for tried in attempts[number]}
    by_number = _names_by_number()
    paths: list[Path] = []
    for problem in chosen:
        names = _names_of(problem, by_number) - kept if attempts[problem.number] else set()
        for name in sorted(names):
            folders = [_backup_of(name), FOLDERS / name]
            paths += [_page_of(name), *folders, PROBLEMS / f"{name}.json"]
    return paths


def _is_tracked(path: Path) -> bool:
    return bool(_git("--icase-pathspecs", "ls-files", "--", path.as_posix()))


def _is_newly_staged(path: Path) -> bool:
    added = ("diff", "--cached", "--name-only", "--no-renames", "--diff-filter=A")
    return bool(_git("--icase-pathspecs", *added, "--", path.as_posix()))


def _remove(paths: list[Path]) -> None:
    for path in paths:
        shutil.rmtree(path) if path.is_dir() else path.unlink()
        print(f"removed {path.as_posix()}")


def _refuse_uncommitted() -> None:
    changes = _git("status", "--porcelain", "--untracked-files=normal")
    if changes:
        sys.exit(
            f"UNCOMMITTED CHANGES, so no batch was started:\n{changes}"
            "A batch rewrites and stages whole files. Commit or stash these first."
        )


def claim(resume: bool) -> None:
    if not resume and not BATCH.exists():
        _refuse_uncommitted()
    BATCH.parent.mkdir(exist_ok=True)
    try:
        BATCH.mkdir()
    except FileExistsError:
        if not resume:
            status(full=False)
            sys.exit(f"BATCH EXISTS in {BATCH.resolve()}")
        RESUMED.touch()
        stopped = [t[-1] for t in _read_attempts().values() if t[-1].result == "RUNNING"]
        for attempt in stopped:
            _write_result(attempt, "LOST")
        status(full=False)
        for attempt in stopped:
            if result := attempt.reported_result():
                print(
                    f"{attempt.token} left a finished report: run `finish {attempt.token} "
                    f"{result}` before you spawn #{attempt.number} again"
                )
        return
    if resume:
        BATCH.rmdir()
        sys.exit("no batch to resume")
    print(f"NEW BATCH in {BATCH.resolve()}")


def _scrape(number: int) -> tuple[str, str]:
    """Save the statement of a usable problem. Return its status and its name or the error."""
    scraper = LeetCodeScraper()
    slug = ""
    topics: set[str] = set()
    try:
        problem = scraper.get_problem_by_number(number)
        if not problem:
            return "NOT_FOUND", "LeetCode has no problem with this number"
        slug = problem["titleSlug"]
        topics = {tag["name"] for tag in problem["topicTags"]}
        statement = scraper.format_problem_info(problem)
    except PremiumProblemError:
        return "NON_PYTHON" if topics & {"Database", "Shell"} else "PREMIUM", slug
    except Exception as error:
        return "FAILED", " ".join(str(error).split())[:200]
    if not statement["python_code"]:
        return "NON_PYTHON", slug
    path = BATCH / f"scrape_{number}.json"
    path.write_text(json.dumps(statement, indent=2), encoding="utf-8")
    return "QUEUE", slug


def _target(count: int | None, unscrapable: bool) -> int | None:
    """Save what the user asked for, or read it back. None is the whole unscrapable queue."""
    if count is None and not unscrapable:
        if not TARGET.exists():
            sys.exit("this batch has no saved count: give COUNT or --unscrapable")
        return json.loads(TARGET.read_text(encoding="utf-8"))
    TARGET.write_text(json.dumps(count), encoding="utf-8")
    return count


def _file_unusable(number: int, name: str, kind: str) -> None:
    """Add the problem to its list in unscrapable.py, unless a list already has its number."""
    data = UNSCRAPABLE.read_bytes()
    lists = _lists(data)
    filed = ("UNSCRAPABLE_HANDLED", "UNSCRAPABLE_QUEUE", "NON_PYTHON_PROBLEMS")
    if missing := set(filed) - lists.keys():
        sys.exit(f"{UNSCRAPABLE} has no list {', '.join(sorted(missing))}: #{number} was not filed")
    if any(ast.literal_eval(entry)[0] == number for key in filed for entry in lists[key].elts):
        return
    target = lists["NON_PYTHON_PROBLEMS" if kind == "NON_PYTHON" else "UNSCRAPABLE_QUEUE"]
    entry = f"({number}, {json.dumps(name)})".encode()
    start, end, new = _append(data, target, [entry])
    UNSCRAPABLE.write_bytes(data[:start] + new + data[end:])


def manifest(count: int | None, unscrapable: bool) -> None:
    """Fill the manifest up to the target."""
    count = _target(count, unscrapable)
    problems, not_found = _read_manifest()
    picks = get_next_problems(FALLBACK_MAX_PROBLEM)
    if count is None:
        picks = [pick for pick in picks if pick["source"] == "unscrapable"]
        slots = len(picks)
    else:
        slots = count - sum(not problem.skipped for problem in problems.values())
    for pick in picks:
        number, tag, source = pick["problem_number"], pick["tag_name"], pick["source"]
        if slots <= 0:
            break
        if number in problems or number in not_found:
            continue
        kind, name = ("QUEUE", pick["problem_name"]) if source == "unscrapable" else _scrape(number)
        if kind in ("NON_PYTHON", "PREMIUM"):
            _file_unusable(number, name, kind)
        if kind == "QUEUE":
            _record(f"QUEUE {number} {tag} {source} {name}")
        elif kind == "NOT_FOUND":
            _record(f"NOT_FOUND {number}")
        slots -= kind != "NOT_FOUND"
        print(kind, number, name)
    problems, _ = _read_manifest()
    total = sum(not problem.skipped for problem in problems.values())
    target = "the unscrapable queue" if count is None else count
    print(f"{total} problems in the manifest, target: {target}")


def spawn(numbers: list[int]) -> None:
    numbers = list(dict.fromkeys(numbers))
    problems, _ = _read_manifest()
    attempts = _read_attempts()
    for number in numbers:
        state = (
            _state(problems[number], attempts[number])
            if number in problems
            else "not in the manifest"
        )
        if state != "waiting":
            sys.exit(f"#{number} is {state}, so nothing was spawned")
        folder = FOLDERS / problems[number].name.replace("-", "_")
        if _is_no_folder(folder):
            sys.exit(f"{folder.as_posix()} is not a folder, so nothing was spawned: move it away")
    for folder in (ATTEMPTS, PROMPTS, REPORTS):
        folder.mkdir(exist_ok=True)
    by_number = _names_by_number()
    for number in numbers:
        problem, tries = problems[number], attempts[number]
        names = _names_of(problem, by_number)
        for name in names | {problem.name.replace("-", "_")}:
            _clear_leftover(FOLDERS / name)
        existed = tries[0].existed if tries else sorted(names)
        backups = [name for name in existed if _backup_of(name).exists()]
        old_backups = tries[0].old_backups if tries else backups
        _settle_backups(names, old_backups)
        index = len(tries) + 1
        token = f"{number}-{index}-{secrets.token_hex(3)}"
        attempt = Attempt(
            number, index, token, time.time(), existed=existed, old_backups=old_backups
        )
        attempt.prompt.write_text(_fill_prompt(attempt, problem, names, tries), encoding="utf-8")
        _write_attempt(attempt, new=True)
        print(
            "Run this command and follow the prompt it prints: "
            f'uv run --directory "{Path.cwd().as_posix()}" '
            f"python scripts/problem_creation/batch.py start {token}"
        )


def _fill_prompt(attempt: Attempt, problem: Problem, names: set[str], tries: list[Attempt]) -> str:
    kind = "md" if problem.source == "unscrapable" else "json"
    reports = [text for tried in reversed(tries) if (text := tried.read_report().strip())]
    return Template(PROMPT.read_text(encoding="utf-8")).substitute(
        number=attempt.number,
        token=attempt.token,
        worktree=Path.cwd().as_posix(),
        statement=(BATCH / f"scrape_{attempt.number}.{kind}").as_posix(),
        tags=json.dumps([] if problem.tag == "none" else [problem.tag]),
        existed=", ".join(attempt.existed) or "none",
        left=", ".join(sorted(names - set(attempt.existed))) or "none",
        report=attempt.report.as_posix(),
        earlier_report=reports[0] if reports else "none",
    )


def _newest_attempt(token: str) -> Attempt:
    number, _, rest = token.partition("-")
    path = ATTEMPTS / f"{number}-{rest.partition('-')[0]}.json"
    attempt = Attempt(**json.loads(path.read_text(encoding="utf-8"))) if path.exists() else None
    if attempt is None or attempt.token != token:
        sys.exit(f"{token} is not an attempt of this batch, so nothing was logged")
    if _attempt_path(attempt.number, attempt.index + 1).exists():
        sys.exit(f"a newer attempt at #{number} replaced {token}: nothing was logged")
    return attempt


def start(token: str) -> None:
    """Start the clock on the first call only, so an agent can print its prompt again."""
    attempt = _newest_attempt(token)
    if attempt.result != "RUNNING":
        sys.exit(f"{token} is already {attempt.result}: stop here and change nothing")
    if attempt.start is None:
        attempt.start = time.time()
        _write_attempt(attempt)
    print(attempt.prompt.read_text(encoding="utf-8"))


def _write_result(attempt: Attempt, result: str) -> None:
    attempt.result, attempt.end = result, time.time()
    _write_attempt(attempt)


def _check_report(attempt: Attempt, result: str) -> None:
    if attempt.reported_result() != result:
        sys.exit(
            f"{attempt.report.as_posix()} needs the lines `- status: {result}` and `- facts: ...`: "
            f"write it, then log {result} again"
        )


def finish(token: str, result: str) -> None:
    attempt = _newest_attempt(token)
    if attempt.result == result:
        print(f"{token} is already {result}")
        return
    if attempt.result in ("PASS", "FAIL"):
        sys.exit(f"{token} is already {attempt.result}, so {result} was not logged")
    problem = _read_manifest()[0][attempt.number]
    if problem.skipped:
        sys.exit(f"#{attempt.number} was skipped, so nothing was logged")
    if result != "LOST":
        _check_report(attempt, result)
    names = _names_of(problem, _names_by_number())
    if result == "PASS":
        candidates = sorted(names - set(attempt.existed) or names)
        if len(candidates) != 1:
            found = ", ".join(candidates) or "nothing"
            sys.exit(f"#{attempt.number} needs one JSON file and folder, found {found}: not logged")
        attempt.name = candidates[0]
    if result != "LOST":
        _settle_backups(names, attempt.old_backups)
    if result == "PASS" and (defect := _defect(attempt.name)):
        sys.exit(
            f"{defect}. Fix the file, rerun its tests with `{_test_command(attempt.name)}`, "
            "and once they pass, log PASS again"
        )
    _write_result(attempt, result)
    print(f"{token} {result}")


def _restore_kept(chosen: list[Problem], attempts: dict[int, list[Attempt]]) -> None:
    """Give a passed or older problem its solution back from a worker's backup."""
    for problem in chosen:
        if tries := attempts[problem.number]:
            passed = {tries[-1].name} - {""}
            _settle_backups(passed.union(tries[0].existed), tries[0].old_backups)


def _refuse_lost_solutions(problems: list[Problem], attempts: dict[int, list[Attempt]]) -> None:
    """Keep the state while a problem that stays has no solution: a copy in it may be the only one.

    An older problem may have been a stub all along, so it counts only when the state has a copy.
    """
    for problem in problems:
        tries = attempts[problem.number]
        names = {name for name in tries[0].existed if _has_saved_solution(name)} if tries else set()
        if _state(problem, tries) == "done":
            names.add(tries[-1].name)
        for name in sorted(names):
            solution = (FOLDERS / name / "solution.py").as_posix()
            if name in tries[0].existed:
                way_out = f"`git restore {solution}` brings back the one from before this batch"
            else:
                way_out = f"or run `skip {problem.number}` to give up on the problem"
            if _is_stub(Path(solution)):
                sys.exit(
                    f"{solution} is missing or a stub, so nothing was removed: restore it "
                    f"(look for a copy in {BATCH.as_posix()}), {way_out}"
                )


def _has_saved_solution(name: str) -> bool:
    return any(not _is_stub(path) for path in BACKUPS.glob(f"{name}-*/solution.py"))


def skip(number: int) -> None:
    problems, _ = _read_manifest()
    attempts = _read_attempts()
    if number not in problems:
        sys.exit(f"#{number} is not in the manifest")
    problem = problems[number]
    _refuse_running([problem], attempts)
    paths = _paths_of_batch([problem], attempts)
    if staged := " ".join(path.as_posix() for path in paths if _is_newly_staged(path)):
        sys.exit(
            f"#{number} has staged files, so nothing was removed: "
            f"run `git restore --staged -- {staged}`, then `skip {number}` again"
        )
    _restore_kept([problem], attempts)
    _remove(_made_by_batch([problem], attempts))
    if not problem.skipped:
        _record(f"SKIP {number}")
    print(f"#{number} is skipped")


def abandon(confirmed: bool) -> None:
    problems, _ = _read_manifest()
    attempts = _read_attempts()
    _refuse_running(list(problems.values()), attempts)
    unfinished = [p for p in problems.values() if _state(p, attempts[p.number]) != "done"]
    paths = _made_by_batch(unfinished, attempts)
    if not confirmed:
        print(*(f"would remove {path.as_posix()}" for path in [*paths, BATCH]), sep="\n")
        print("nothing was removed: run `abandon --yes` to do it")
        return
    _restore_kept(list(problems.values()), attempts)
    _refuse_lost_solutions(list(problems.values()), attempts)
    _remove(paths)
    MANIFEST.unlink(missing_ok=True)
    _remove([BATCH])


def _build(name: str, output: Path) -> None:
    statement = PROBLEMS / f"{name}.json"
    try:
        generate_problem(statement, get_template_path(), output)
    except typer.Exit:
        sys.exit(f"{name} was not generated, so nothing was changed")
    if not (output / name).is_dir():
        sys.exit(f"{statement.as_posix()} has another problem_name, so nothing was changed")
    batch_format_and_check([output / name], run_ty=False)
    parsed = subprocess.run(
        [find_ruff_bin(), "format", "--check", "--quiet", output / name],
        stdout=subprocess.PIPE,
        encoding="utf-8",
        check=False,
    )
    # 1 means that a file needs formatting, which leaves it valid
    if parsed.returncode not in (0, 1):
        sys.exit(
            f"{statement.as_posix()} generates Python that does not parse, so nothing was "
            f"changed:\n{parsed.stdout}"
        )
    for path in (output / name).glob("*.py"):
        try:
            compile(path.read_bytes(), path.name, "exec")
        except SyntaxError as error:
            sys.exit(
                f"{statement.as_posix()} generates Python that does not compile, so nothing was "
                f"changed:\n{error}"
            )


def _uncommitted(built: Path, folder: Path) -> list[str]:
    """Return the files whose uncommitted changes the built ones would replace."""
    replaced = [
        path.name
        for path in built.iterdir()
        if path.name != "solution.py"
        and (folder / path.name).exists()
        and not filecmp.cmp(path, folder / path.name, shallow=False)
    ]
    if (folder / "playground.py").exists() and "playground.py" not in replaced:
        replaced.append("playground.py")
    status = ("--icase-pathspecs", "status", "--porcelain", "--ignored", "--")
    return sorted(name for name in replaced if _git(*status, (folder / name).as_posix()))


def _install(built: Path, folder: Path) -> None:
    """Copy the built files over the folder's, all or none, and never its solution."""
    names = [path.name for path in built.iterdir() if path.name != "solution.py"]
    uncommitted = _uncommitted(built, folder)
    saved = BATCH.parent / f"{folder.name}-{time.time_ns()}"
    saved.mkdir()
    for name in {*names, *uncommitted}:
        if (folder / name).exists():
            shutil.copy2(folder / name, saved / name)
    try:
        shutil.copytree(
            built, folder, ignore=shutil.ignore_patterns("solution.py"), dirs_exist_ok=True
        )
    except BaseException:
        try:
            _put_back(names, folder, saved)
        except OSError as error:
            sys.exit(
                f"{error}, so the files of {folder.as_posix()} are half regenerated. Its "
                f"solution.py was not touched. Copy the others back from {saved.as_posix()}"
            )
        shutil.rmtree(saved)
        raise
    if not uncommitted:
        shutil.rmtree(saved)
        return
    for path in saved.iterdir():
        if path.name not in uncommitted:
            path.unlink()
    print(f"{', '.join(uncommitted)} had uncommitted changes: a copy is in {saved.as_posix()}")


def _put_back(names: list[str], folder: Path, saved: Path) -> None:
    for name in names:
        if (saved / name).exists():
            # a move needs no space, so it works on a full disk
            (saved / name).replace(folder / name)
        else:
            (folder / name).unlink(missing_ok=True)


def regenerate(name: str) -> None:
    """Build the files beside the solution first, so no moment leaves a stub in its place."""
    solution = FOLDERS / name / "solution.py"
    if not solution.exists():
        sys.exit(
            f"{solution.as_posix()} is missing, so nothing was generated: check the name, or "
            "restore the solution first"
        )
    BATCH.parent.mkdir(exist_ok=True)
    scratch = BATCH if BATCH.is_dir() else BATCH.parent
    with tempfile.TemporaryDirectory(prefix="regenerate-", dir=scratch) as temp:
        built = Path(temp)
        try:
            _build(name, built)
            _install(built / name, FOLDERS / name)
        except BaseException as error:
            if not isinstance(error, SystemExit):
                print(f"{name} was not regenerated: its files are as before", file=sys.stderr)
            raise
    print(f"regenerated {(FOLDERS / name).as_posix()} and kept its solution.py")


def register() -> None:
    """Record the passed problems in the tags, bakefile.py and the unscrapable lists."""
    problems, _ = _read_manifest()
    attempts = _read_attempts()
    done = [
        (problem, attempts[number][-1].name)
        for number, problem in problems.items()
        if _state(problem, attempts[number]) == "done"
    ]
    if not done:
        sys.exit("no problem has passed, so nothing was registered")
    premium = {problem.number for problem, _ in done if problem.source == "unscrapable"}
    lists, moved = "", 0
    if premium:
        lists, moved = _move_to_handled(UNSCRAPABLE.read_text(encoding="utf-8"), premium)
    for problem, name in done:
        if problem.tag != "none":
            insert_tag(problem.tag, name)
    highest = max(done, key=lambda passed: passed[0].number)[1]
    default = f'problem: str = "{highest}"'
    text, found = re.subn(r'problem: str = "\w*"', default, BAKEFILE.read_text(encoding="utf-8"))
    if found != 1:
        sys.exit(f"{BAKEFILE} needs one `problem: str` default, found {found}")
    BAKEFILE.write_text(text, encoding="utf-8")
    if premium:
        UNSCRAPABLE.write_text(lists, encoding="utf-8")
    print(f"{BAKEFILE}: {default}")
    print(f"moved {moved} entries to UNSCRAPABLE_HANDLED")


def _line_starts(data: bytes) -> list[int]:
    return [0, *(newline.end() for newline in re.finditer(b"\n", data))]


def _lists(data: bytes) -> dict[str, ast.List]:
    return {
        target.id: node.value
        for node in ast.parse(data).body
        if isinstance(node, ast.Assign | ast.AnnAssign) and isinstance(node.value, ast.List)
        for target in (node.targets if isinstance(node, ast.Assign) else [node.target])
        if isinstance(target, ast.Name)
    }


def _append(data: bytes, node: ast.List, entries: list[bytes]) -> tuple[int, int, bytes]:
    """Return the edit that adds these entries at the end of the list: start, end and new text."""
    starts = _line_starts(data)
    close = starts[(node.end_lineno or 0) - 1] + (node.end_col_offset or 0) - 1
    if node.elts:
        last = node.elts[-1]
        after = starts[(last.end_lineno or 0) - 1] + (last.end_col_offset or 0)
    else:
        after = starts[node.lineno - 1] + node.col_offset + 1
    tail = data[after:close].rstrip()
    if node.elts and not tail.startswith(b","):
        tail = b"," + tail
    added = b"".join(b"\n    " + entry + b"," for entry in entries)
    return after, close, tail + added + b"\n"


def _move_to_handled(text: str, numbers: set[int]) -> tuple[str, int]:
    """Return the file with these entries moved to UNSCRAPABLE_HANDLED, and how many moved."""
    # bytes, because ast counts columns in them
    data = text.encode()
    starts = _line_starts(data)
    lists = _lists(data)
    if missing := {"UNSCRAPABLE_HANDLED", "UNSCRAPABLE_QUEUE"} - lists.keys():
        sys.exit(f"{UNSCRAPABLE} has no list {', '.join(sorted(missing))}: nothing was registered")
    handled, queue = lists["UNSCRAPABLE_HANDLED"], lists["UNSCRAPABLE_QUEUE"]
    known = {ast.literal_eval(entry)[0] for entry in handled.elts}
    found: set[int] = set()
    moved: list[bytes] = []
    edits: list[tuple[int, int, bytes]] = []
    for entry in queue.elts:
        number = ast.literal_eval(entry)[0]
        if number not in numbers:
            continue
        start = starts[entry.lineno - 1] + entry.col_offset
        end = starts[(entry.end_lineno or 0) - 1] + (entry.end_col_offset or 0)
        if number not in known | found:
            moved.append(data[start:end])
        found.add(number)
        end = len(data) - len(data[end:].removeprefix(b",").lstrip(b" \t"))
        line = starts[entry.lineno - 1]
        if not data[line:start].strip() and data[end : end + 1] == b"\n":
            start, end = line, end + 1
        edits.append((start, end, b""))
    if unfiled := numbers - known - found:
        sys.exit(
            f"{UNSCRAPABLE} has {', '.join(f'#{n}' for n in sorted(unfiled))} in neither "
            "UNSCRAPABLE_QUEUE nor UNSCRAPABLE_HANDLED, so nothing was registered: file each "
            "in the queue and run register again"
        )
    if moved:
        edits.append(_append(data, handled, moved))
    for start, end, new in sorted(edits, reverse=True):
        data = data[:start] + new + data[end:]
    return data.decode(), len(moved)


def _stage_count(file: str) -> None:
    """Stage the new count without the other edits in the file."""
    count = COUNT.search(Path(file).read_text(encoding="utf-8"))
    if not count:
        sys.exit(f"{file} has no problem-count markers")
    text = COUNT.sub(lambda _: count[0], _git("show", f":{file}"))
    blob = _git("hash-object", "-w", "--stdin", stdin=text).strip()
    _git("update-index", "--cacheinfo", f"100644,{blob},{file}")


def stage() -> None:
    problems, _ = _read_manifest()
    attempts = _read_attempts()
    paths = [CATALOG]
    _restore_kept(list(problems.values()), attempts)
    for number, problem in problems.items():
        state = _state(problem, attempts[number])
        if state == "skipped":
            continue
        if state != "done":
            sys.exit(f"#{number} is {state}, so nothing was staged")
        name = attempts[number][-1].name
        if defect := _defect(name):
            sys.exit(
                f"{defect}. Nothing was staged. Fix the file, rerun its tests with "
                f"`{_test_command(name)}`, and once they pass, run `stage` again"
            )
        paths += [FOLDERS / name, PROBLEMS / f"{name}.json", _page_of(name)]
    solved = len(paths) // 3
    paths += map(Path, _git("ls-files", "--modified", "--", PAGES.as_posix()).splitlines())
    found = "\n".join(path.as_posix() for path in paths if path.exists())
    if found:
        _git("add", "--pathspec-from-file=-", stdin=found)
    for file in COUNT_FILES:
        if Path(file).exists():
            _stage_count(file)
    print(f"staged {solved} problems, the catalog and the problem counts")


def status(full: bool) -> None:
    problems, _ = _read_manifest()
    attempts = _read_attempts()
    by_state: dict[str, list[Problem]] = {}
    for number, problem in sorted(problems.items()):
        tries = attempts[number]
        state = _state(problem, tries)
        by_state.setdefault(state, []).append(problem)
        if full:
            name = tries[-1].name if state == "done" else problem.name
            print(number, problem.tag, problem.source, state, name)
    if full:
        return
    counts = {state: len(by_state.get(state, [])) for state in ("done", "skipped", "running")}
    print(*(f"{state}: {count}" for state, count in counts.items()), sep=", ")
    for problem in by_state.get("running", []):
        attempt = attempts[problem.number][-1]
        since = attempt.start or attempt.spawned
        minutes = f"{(time.time() - since) / 60:.0f} min"
        line = f"for {minutes}" if attempt.start else f"not started, spawned {minutes} ago"
        print(f"  {attempt.token} {line}{', report written' if attempt.reported_result() else ''}")
    waiting: dict[int, list[int]] = {}
    for problem in by_state.get("waiting", []):
        fails = sum(attempt.result == "FAIL" for attempt in attempts[problem.number])
        waiting.setdefault(fails, []).append(problem.number)
    for fails, numbers in sorted(waiting.items()):
        print(f"waiting, failed {fails} times:", *numbers)


def summary(tsv: bool) -> None:
    problems, _ = _read_manifest()
    attempts = _read_attempts()
    rows = [attempt for _, tries in sorted(attempts.items()) for attempt in tries]
    if tsv:
        print("number", "attempt", "spawned", "start", "end", "result", sep="\t")
        for row in rows:
            times = ["" if at is None else round(at) for at in (row.spawned, row.start, row.end)]
            print(row.number, row.index, *times, row.result, sep="\t")
        return
    states = Counter(_state(problem, attempts[number]) for number, problem in problems.items())
    results = Counter(row.result for row in rows)
    print(f"problems passed: {states['done']}, skipped: {states['skipped']}")
    print(f"attempts failed: {results['FAIL']}, lost: {results['LOST']}")
    judged = [row for row in rows if row.result in ("PASS", "FAIL")]
    end = max((row.end or 0 for row in judged), default=0)
    hours = (end - min((row.spawned for row in rows), default=0)) / 3600
    speed = f"{states['done'] / hours:.1f}" if judged and hours > 0 else "n/a"
    note = " (resumed, not comparable: idle time counts)" if RESUMED.exists() else ""
    print(f"problems per hour: {speed}{note}")
    seconds = [(row.end or 0) - row.spawned for row in judged]
    mean = f"{sum(seconds) / len(seconds):.0f}" if seconds else "n/a"
    print(f"mean subagent seconds: {mean}{note}")
    in_flight = f"{sum(seconds) / (hours * 3600):.1f}" if judged and hours > 0 else "n/a"
    print(f"mean attempts in flight: {in_flight}{note}")
    first = {row.number: row.result for row in reversed(judged)}
    passed = list(first.values()).count("PASS")
    rate = f"{passed / len(first):.0%} ({passed} of {len(first)})" if first else "n/a"
    print(f"first-pass rate: {rate}")


def facts() -> None:
    """Print what the reports say was wrong or missing, a lost attempt's report included.

    An official example that a problem's last report leaves out of its tests is printed too.
    """
    for _, tries in sorted(_read_attempts().items()):
        for tried in tries:
            found = FACTS.search(tried.read_report())
            if found and found[1].strip(' \n.`"').lower() not in ("", "none"):
                print(f"#{tried.number} attempt {tried.index}: {found[1].rstrip()}")
        left_out = EXAMPLES.search(tries[-1].read_report()) if tries else None
        if left_out and not ALL_INCLUDED.fullmatch(left_out[1].strip(" *.`")):
            print(f"#{tries[-1].number} example left out: {left_out[1].rstrip()}")


def _parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Keep the state of one problem batch.")
    commands = parser.add_subparsers(dest="command", required=True)

    def command(name: str, text: str) -> argparse.ArgumentParser:
        return commands.add_parser(name, help=text, description=text)

    sub = command("claim", "Start a batch, unless this worktree already has one.")
    sub.add_argument(
        "--resume", action="store_true", help="go on with it, and log every running attempt as LOST"
    )
    sub = command("manifest", "Pick and scrape problems until the manifest holds COUNT.")
    size = sub.add_mutually_exclusive_group()
    size.add_argument("count", type=int, nargs="?", help="default: the one this batch saved")
    size.add_argument("--unscrapable", action="store_true", help="take that whole queue instead")
    sub = command("status", "Show what runs and what waits.")
    sub.add_argument(
        "--list", action="store_true", help="print 'NUMBER TAG SOURCE STATE NAME' per problem"
    )
    sub = command("spawn", "Open an attempt at each number and print the line for its agent.")
    sub.add_argument("numbers", type=int, nargs="+")
    sub = command("start", "Start the clock of an attempt and print its prompt.")
    sub.add_argument("token")
    sub = command("finish", "Log how an attempt ended. LOST means its worker died.")
    sub.add_argument("token")
    sub.add_argument("result", choices=["PASS", "FAIL", "LOST"])
    sub = command("skip", "Give up on a problem and remove the files the batch made for it.")
    sub.add_argument("number", type=int)
    sub = command("abandon", "Show what giving up on the batch would remove.")
    sub.add_argument(
        "--yes", action="store_true", help="remove the unfinished problems' files and the state"
    )
    sub = command(
        "regenerate",
        "Rebuild a problem's files from its JSON and keep its solution.py. It needs no batch.",
    )
    sub.add_argument("name", help="the problem_name in the JSON")
    command("register", "Add the passed problems to tags, bakefile.py and unscrapable.py.")
    command("stage", "Stage the batch's problems, their pages, the catalog and the counts.")
    sub = command("summary", "Show the speed and the results of the batch.")
    sub.add_argument("--tsv", action="store_true", help="print one row per attempt instead")
    command("facts", "Print the facts of every report, and the official examples left out.")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = _parse_args(argv)
    if isinstance(sys.stdout, io.TextIOWrapper):
        # Git Bash on Windows would read the \r of a CRLF as part of the last field
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    os.chdir(_git("rev-parse", "--show-toplevel").strip())
    if args.command not in ("claim", "regenerate") and not BATCH.is_dir():
        sys.exit("no batch in this worktree: run `claim` first")
    match args.command:
        case "claim":
            claim(args.resume)
        case "manifest":
            manifest(args.count, args.unscrapable)
        case "status":
            status(args.list)
        case "spawn":
            spawn(args.numbers)
        case "start":
            start(args.token)
        case "finish":
            finish(args.token, args.result)
        case "skip":
            skip(args.number)
        case "abandon":
            abandon(args.yes)
        case "regenerate":
            regenerate(args.name)
        case "register":
            register()
        case "stage":
            stage()
        case "summary":
            summary(args.tsv)
        case "facts":
            facts()


if __name__ == "__main__":
    main()
