"""Keep the state of one problem batch, so it can stop and resume at any step.

Usage: uv run python scripts/problem_creation/batch.py <command> --help

The state is in .scratch/batch at the root of the worktree. Each attempt at a problem has its own
file there, so workers that finish at the same moment never write to the same one.
"""

import argparse
import json
import os
import re
import secrets
import shutil
import subprocess
import sys
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path

from next_problem import FALLBACK_MAX_PROBLEM, get_next_problems

from leetcode_py.tools.scraper import LeetCodeScraper, PremiumProblemError

BATCH = Path(".scratch/batch")
MANIFEST = BATCH / "manifest.txt"
ATTEMPTS = BATCH / "attempts"
RESUMED = BATCH / "resumed"
BACKUPS = BATCH / "backups"

PROBLEMS = Path("src/leetcode_py/cli/resources/leetcode/json/problems")
FOLDERS = Path("leetcode")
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
    return subprocess.run(
        ["git", *args], input=stdin, stdout=subprocess.PIPE, check=True, encoding="utf-8"
    ).stdout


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
    attempts: dict[int, list[Attempt]] = {}
    for path in ATTEMPTS.glob("*.json"):
        attempt = Attempt(**json.loads(path.read_text(encoding="utf-8")))
        attempts.setdefault(attempt.number, []).append(attempt)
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


def claim(resume: bool) -> None:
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


def manifest(count: int | None) -> None:
    """Fill the manifest up to `count` problems, or with the whole unscrapable queue."""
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
    print(f"{sum(not problem.skipped for problem in problems.values())} problems in the manifest")


def spawn(numbers: list[int]) -> None:
    problems, _ = _read_manifest()
    attempts = _read_attempts()
    for number in numbers:
        state = (
            _state(problems[number], attempts.get(number, []))
            if number in problems
            else "not in the manifest"
        )
        if state != "waiting":
            sys.exit(f"#{number} is {state}, so nothing was spawned")
    ATTEMPTS.mkdir(exist_ok=True)
    by_number = _names_by_number()
    for number in numbers:
        problem, tries = problems[number], attempts.get(number, [])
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


def status(full: bool) -> None:
    problems, _ = _read_manifest()
    attempts = _read_attempts()
    by_state: dict[str, list[Problem]] = {}
    for number, problem in sorted(problems.items()):
        tries = attempts.get(number, [])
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
        fails = sum(attempt.result == "FAIL" for attempt in attempts.get(problem.number, []))
        waiting.setdefault(fails, []).append(problem.number)
    for fails, numbers in sorted(waiting.items()):
        print(f"waiting, failed {fails} times:", *numbers)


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
    size = sub.add_mutually_exclusive_group(required=True)
    size.add_argument("count", type=int, nargs="?")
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
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = _parse_args(argv)
    os.chdir(_git("rev-parse", "--show-toplevel").strip())
    if args.command != "claim" and not BATCH.is_dir():
        sys.exit("no batch in this worktree: run `claim` first")
    match args.command:
        case "claim":
            claim(args.resume)
        case "manifest":
            manifest(None if args.unscrapable else args.count)
        case "status":
            status(args.list)
        case "spawn":
            spawn(args.numbers)
        case "finish":
            finish(args.token, args.result)


if __name__ == "__main__":
    main()
