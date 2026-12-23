"""Keep the state of one problem batch, so it can stop and resume at any step.

Usage: uv run python scripts/problem_creation/batch.py <command> --help

The state is in .scratch/batch at the root of the worktree. Each attempt at a problem has its own
file there, so workers that finish at the same moment never write to the same one.
"""

import argparse
import io
import json
import os
import re
import secrets
import shutil
import subprocess
import sys
import time
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, field
from pathlib import Path

from next_problem import FALLBACK_MAX_PROBLEM, get_next_problems

from leetcode_py.tools.scraper import LeetCodeScraper, PremiumProblemError

BATCH = Path(".scratch/batch")
MANIFEST = BATCH / "manifest.txt"
TARGET = BATCH / "target.json"
ATTEMPTS = BATCH / "attempts"
RESUMED = BATCH / "resumed"
BACKUPS = BATCH / "backups"

PROBLEMS = Path("src/leetcode_py/cli/resources/leetcode/json/problems")
FOLDERS = Path("leetcode")
PAGES = Path("docs/site/problems")
CATALOG = Path("docs/site/catalog")
# hand-written files in which scripts/gen_catalog.py updates only the count
COUNT_FILES = ("README.md", "docs/site/index.mdx", "docs/site/getting-started/why-leetcode-py.mdx")
COUNT = re.compile(r"(?<=problem-count:start).*?(?=problem-count:end)", re.DOTALL)
STUB = "# TODO: Implement"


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
    start: float
    end: float | None = None
    result: str = "RUNNING"
    name: str = ""
    # names this number already had before the batch first worked on it
    existed: list[str] = field(default_factory=list)

    @property
    def path(self) -> Path:
        return _attempt_path(self.number, self.index)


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


def _names_of(problem: Problem, by_number: dict[int, set[str]]) -> set[str]:
    """Return every name this problem has on disk, finished or not."""
    names = by_number.get(problem.number, set())
    guess = problem.name.replace("-", "_")
    claimed = any(guess in others for others in by_number.values())
    paths = (PROBLEMS / f"{guess}.json", FOLDERS / guess, _backup_of(guess))
    if not claimed and any(path.exists() for path in paths):
        return names | {guess}
    return names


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


def _defect(name: str) -> str | None:
    folder = FOLDERS / name
    if not re.fullmatch(r"[a-z][a-z0-9_]*", name):
        return f"{name} is not a snake_case name"
    if _is_stub(folder / "solution.py"):
        return f"{folder}/solution.py is missing or a stub"
    missing = [
        p for p in (PROBLEMS / f"{name}.json", folder / "test_solution.py") if not p.exists()
    ]
    return f"{missing[0]} is missing" if missing else None


def _refuse_running(problems: list[Problem], attempts: dict[int, list[Attempt]]) -> None:
    for problem in problems:
        tries = attempts[problem.number]
        if _state(problem, tries) == "running":
            sys.exit(f"{tries[-1].token} still runs: finish it as LOST first")


def _made_by_batch(chosen: list[Problem], attempts: dict[int, list[Attempt]]) -> list[Path]:
    """Return the files to remove for these problems, a JSON file last because it has the name."""
    kept = {name for tries in attempts.values() for tried in tries for name in tried.existed}
    others = attempts.keys() - {problem.number for problem in chosen}
    kept |= {tried.name for number in others for tried in attempts[number]}
    by_number = _names_by_number()
    paths: list[Path] = []
    for problem in chosen:
        # with no attempt, whatever is there predates the batch
        names = _names_of(problem, by_number) - kept if attempts[problem.number] else set()
        for name in sorted(names):
            folders = [_backup_of(name), FOLDERS / name]
            paths += [_page_of(name), *folders, PROBLEMS / f"{name}.json"]
    return [path for path in paths if path.exists() and not _is_tracked(path)]


def _is_tracked(path: Path) -> bool:
    return bool(_git("--icase-pathspecs", "ls-files", "--", path.as_posix()))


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
        for tries in _read_attempts().values():
            if tries[-1].result == "RUNNING":
                _write_result(tries[-1], "LOST")
        status(full=False)
        return
    if resume:
        BATCH.rmdir()
        sys.exit("no batch to resume")
    print(f"NEW BATCH in {BATCH.resolve()}")


def _scrape(number: int) -> tuple[str, str]:
    """Save the statement of a usable problem. Return its status and its name or the error."""
    scraper = LeetCodeScraper()
    slug = ""
    try:
        problem = scraper.get_problem_by_number(number)
        if not problem:
            return "NOT_FOUND", "LeetCode has no problem with this number"
        slug = problem["titleSlug"]
        statement = scraper.format_problem_info(problem)
    except PremiumProblemError:
        return "PREMIUM", slug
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
    ATTEMPTS.mkdir(exist_ok=True)
    by_number = _names_by_number()
    for number in numbers:
        problem, tries = problems[number], attempts[number]
        names = _names_of(problem, by_number)
        existed = tries[0].existed if tries else sorted(names)
        left = sorted(names - set(existed))
        for name in left:
            _settle_backup(name)
        index = len(tries) + 1
        token = f"{number}-{index}-{secrets.token_hex(3)}"
        _write_attempt(Attempt(number, index, token, time.time(), existed=existed), new=True)
        kind = "md" if problem.source == "unscrapable" else "json"
        statement = (BATCH / f"scrape_{number}.{kind}").resolve()
        print(
            f"{number} attempt={token} tag={problem.tag} statement={statement} "
            f"left={','.join(left) or 'none'}"
        )


def _write_result(attempt: Attempt, result: str) -> None:
    attempt.result, attempt.end = result, time.time()
    _write_attempt(attempt)


def finish(token: str, result: str) -> None:
    number, _, rest = token.partition("-")
    index = rest.partition("-")[0]
    path = ATTEMPTS / f"{number}-{index}.json"
    attempt = Attempt(**json.loads(path.read_text(encoding="utf-8"))) if path.exists() else None
    if attempt is None or attempt.token != token:
        sys.exit(f"{token} is not an attempt of this batch, so nothing was logged")
    if _attempt_path(attempt.number, attempt.index + 1).exists():
        sys.exit(f"a newer attempt at #{number} replaced {token}: nothing was logged")
    if attempt.result == result:
        print(f"{token} is already {result}")
        return
    if attempt.result in ("PASS", "FAIL"):
        sys.exit(f"{token} is already {attempt.result}, so {result} was not logged")
    problem = _read_manifest()[0][attempt.number]
    if problem.skipped:
        sys.exit(f"#{number} was skipped, so nothing was logged")
    names = _names_of(problem, _names_by_number())
    if result == "PASS":
        # a problem the repo already had passes under its own name
        candidates = sorted(names - set(attempt.existed) or names)
        if len(candidates) != 1:
            found = ", ".join(candidates) or "nothing"
            sys.exit(f"#{number} needs one JSON file and folder, found {found}: not logged")
        attempt.name = candidates[0]
    if result != "LOST":
        for name in names - set(attempt.existed):
            _settle_backup(name)
    if result == "PASS" and (defect := _defect(attempt.name)):
        sys.exit(f"{defect}: fix it, then log PASS again")
    _write_result(attempt, result)
    print(f"{token} {result}")


def skip(number: int) -> None:
    problems, _ = _read_manifest()
    attempts = _read_attempts()
    if number not in problems:
        sys.exit(f"#{number} is not in the manifest")
    problem = problems[number]
    _refuse_running([problem], attempts)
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
    _remove(paths)
    # without its manifest, a half-removed state cannot make a passed problem look unfinished
    MANIFEST.unlink(missing_ok=True)
    _remove([BATCH])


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
    for number, problem in problems.items():
        state = _state(problem, attempts[number])
        if state == "skipped":
            continue
        if state != "done":
            sys.exit(f"#{number} is {state}, so nothing was staged")
        name = attempts[number][-1].name
        if defect := _defect(name):
            sys.exit(f"{defect}, so nothing was staged")
        paths += [FOLDERS / name, PROBLEMS / f"{name}.json", _page_of(name)]
    found = "\n".join(path.as_posix() for path in paths if path.exists())
    if found:
        _git("add", "--pathspec-from-file=-", stdin=found)
    for file in COUNT_FILES:
        if Path(file).exists():
            _stage_count(file)
    print(f"staged {len(paths) // 3} problems, the catalog and the problem counts")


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
        print(f"  {attempt.token} for {(time.time() - attempt.start) / 60:.0f} min")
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
        print("number", "attempt", "start", "end", "result", sep="\t")
        for row in rows:
            end = "" if row.end is None else round(row.end)
            print(row.number, row.index, round(row.start), end, row.result, sep="\t")
        return
    states = Counter(_state(problem, attempts[number]) for number, problem in problems.items())
    results = Counter(row.result for row in rows)
    print(f"problems passed: {states['done']}, skipped: {states['skipped']}")
    print(f"attempts failed: {results['FAIL']}, lost: {results['LOST']}")
    # a LOST attempt ends when somebody noticed, so its end says nothing about the speed
    judged = [row for row in rows if row.result in ("PASS", "FAIL")]
    end = max((row.end or 0 for row in judged), default=0)
    hours = (end - min((row.start for row in rows), default=0)) / 3600
    speed = f"{states['done'] / hours:.1f}" if judged and hours > 0 else "n/a"
    note = " (resumed, not comparable: idle time counts)" if RESUMED.exists() else ""
    print(f"problems per hour: {speed}{note}")
    first = {row.number: row.result for row in reversed(judged)}
    passed = list(first.values()).count("PASS")
    rate = f"{passed / len(first):.0%} ({passed} of {len(first)})" if first else "n/a"
    print(f"first-pass rate: {rate}")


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
    sub = command("spawn", "Start an attempt at each number and print its token.")
    sub.add_argument("numbers", type=int, nargs="+")
    sub = command("finish", "Log how an attempt ended. LOST means its worker died.")
    sub.add_argument("token")
    sub.add_argument("result", choices=["PASS", "FAIL", "LOST"])
    sub = command("skip", "Give up on a problem and remove the files the batch made for it.")
    sub.add_argument("number", type=int)
    sub = command("abandon", "Show what giving up on the batch would remove.")
    sub.add_argument(
        "--yes", action="store_true", help="remove the unfinished problems' files and the state"
    )
    command("stage", "Stage the batch's problems, their pages, the catalog and the counts.")
    sub = command("summary", "Show the speed and the results of the batch.")
    sub.add_argument("--tsv", action="store_true", help="print one row per attempt instead")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = _parse_args(argv)
    if isinstance(sys.stdout, io.TextIOWrapper):
        # Git Bash on Windows would read the \r of a CRLF as part of the last field
        sys.stdout.reconfigure(newline="\n")
    os.chdir(_git("rev-parse", "--show-toplevel").strip())
    if args.command != "claim" and not BATCH.is_dir():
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
        case "finish":
            finish(args.token, args.result)
        case "skip":
            skip(args.number)
        case "abandon":
            abandon(args.yes)
        case "stage":
            stage()
        case "summary":
            summary(args.tsv)


if __name__ == "__main__":
    main()
