import io
import json
import multiprocessing
import os
import runpy
import shutil
import subprocess
import sys
from collections.abc import Callable
from multiprocessing.synchronize import Barrier
from pathlib import Path
from typing import Any

import batch
import pytest
from ruff.__main__ import find_ruff_bin

from leetcode_py.tools.scraper import LeetCodeScraper

PROBLEMS = Path("src/leetcode_py/cli/resources/leetcode/json/problems")
PAGES = Path("docs/site/problems")
LISTS = Path("scripts/problem_creation/problem_lists/unscrapable.py")
HANDLED = 'UNSCRAPABLE_HANDLED = [\n    (1, "a"),\n]\n\n'
MOVED = 'UNSCRAPABLE_HANDLED = [\n    (1, "a"),\n    (7, "problem-7"),\n]\n\n'
OTHERS = 'NON_PYTHON_PROBLEMS = [\n    (595, "c"),\n]\n'
STUB = "class Solution:\n    # TODO: Implement run\n    pass\n"
Run = Callable[..., str]


class FakeScraper:
    def get_problem_by_number(self, number: int) -> dict[str, Any]:
        return {"titleSlug": f"problem-{number}", "topicTags": []}

    def format_problem_info(self, problem: dict[str, Any]) -> dict[str, str]:
        return {"slug": problem["titleSlug"], "python_code": "class Solution:"}


@pytest.fixture
def run(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> Run:
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    monkeypatch.chdir(tmp_path)
    for folder in (PROBLEMS, PAGES, Path("leetcode")):
        folder.mkdir(parents=True)
    monkeypatch.setattr(batch, "LeetCodeScraper", FakeScraper)
    _offer(monkeypatch, 7, 8, 9)

    def run(*args: str | int) -> str:
        capsys.readouterr()
        batch.main([str(arg) for arg in args])
        return capsys.readouterr().out

    return run


def _offer(monkeypatch: pytest.MonkeyPatch, *numbers: int) -> None:
    picks = [
        {"problem_number": n, "problem_name": None, "tag_name": "none", "source": "new"}
        for n in numbers
    ]
    monkeypatch.setattr(batch, "get_next_problems", lambda _count: picks)


def _start(run: Run, count: int = 1, existing: tuple[int, ...] = ()) -> None:
    """Write the existing problems between the claim and the first attempt, not tracked by git."""
    run("claim")
    for number in existing:
        _write(number)
    run("manifest", count)


def _spawn(run: Run, number: int) -> str:
    return _tokens(run("spawn", number))[0]


def _tokens(lines: str) -> list[str]:
    return [line.split()[-1] for line in lines.splitlines()]


def _finish(run: Run, token: str, result: str, facts: str = "none") -> str:
    if result != "LOST":
        _write_report(token, result, facts)
    return run("finish", token, result)


def _write_report(token: str, result: str, facts: str = "none") -> Path:
    report = Path(f".scratch/batch/reports/{token}.md")
    report.write_text(f"- status: {result}\n- facts: {facts}\n", encoding="utf-8")
    return report


def _write(number: int, solution: str = "new", folder: str | None = None) -> Path:
    name = f"problem_{number}"
    (PROBLEMS / f"{name}.json").write_text(
        json.dumps({"problem_name": name, "problem_number": str(number)}), encoding="utf-8"
    )
    path = Path("leetcode", folder or name)
    path.mkdir(exist_ok=True)
    (path / "solution.py").write_text(solution, encoding="utf-8")
    (path / "test_solution.py").write_text("", encoding="utf-8")
    return path


def _write_page(number: int) -> Path:
    page = PAGES / f"problem-{number}.mdx"
    page.write_text("", encoding="utf-8")
    return page


def _states(run: Run) -> dict[int, str]:
    lines = [line.split() for line in run("status", "--list").splitlines()]
    return {int(number): state for number, _tag, _source, state, _name in lines}


@pytest.mark.parametrize("tracked", [True, False])
def test_a_new_batch_refuses_uncommitted_work_and_changes_nothing(run: Run, tracked: bool) -> None:
    draft = Path("draft.py")
    draft.write_text("mine", encoding="utf-8")
    if tracked:
        _track(draft)

    with pytest.raises(SystemExit, match=r"draft\.py"):
        run("claim")

    assert draft.read_text(encoding="utf-8") == "mine"
    assert not Path(".scratch").exists()


def test_a_resume_accepts_the_uncommitted_files_of_its_batch(run: Run) -> None:
    _start(run, 2)
    token = _spawn(run, 7)
    _write(7)
    _finish(run, token, "PASS")

    run("claim", "--resume")

    assert _states(run) == {7: "done", 8: "waiting"}


def test_a_resumed_manifest_keeps_the_count_of_the_batch(
    run: Run, monkeypatch: pytest.MonkeyPatch
) -> None:
    _offer(monkeypatch, 7)
    _start(run, 2)
    run("claim", "--resume")
    _offer(monkeypatch, 7, 8, 9)

    assert "2 problems in the manifest, target: 2" in run("manifest")

    assert _states(run) == {7: "waiting", 8: "waiting"}


def test_a_resumed_manifest_keeps_to_the_unscrapable_queue(
    run: Run, monkeypatch: pytest.MonkeyPatch
) -> None:
    run("claim")
    run("manifest", "--unscrapable")
    run("claim", "--resume")
    picks = [
        {"problem_number": n, "problem_name": f"problem-{n}", "tag_name": "none", "source": source}
        for n, source in ((7, "unscrapable"), (8, "new"))
    ]
    monkeypatch.setattr(batch, "get_next_problems", lambda _count: picks)

    run("manifest")

    assert _states(run) == {7: "waiting"}


def test_a_manifest_with_no_saved_count_asks_for_one(run: Run) -> None:
    run("claim")

    with pytest.raises(SystemExit, match="no saved count"):
        run("manifest")

    assert _states(run) == {}


def test_a_list_has_no_carriage_return_on_windows(
    run: Run, monkeypatch: pytest.MonkeyPatch
) -> None:
    _start(run)
    printed = io.BytesIO()
    windows_stdout = io.TextIOWrapper(printed, encoding="utf-8", newline="\r\n")

    with monkeypatch.context() as patch:
        patch.setattr("sys.stdout", windows_stdout)
        batch.main(["status", "--list"])
        windows_stdout.flush()

    assert printed.getvalue() == b"7 none new waiting problem-7\n"


def test_a_prompt_and_the_facts_keep_their_characters_when_the_pipe_is_cp1252(run: Run) -> None:
    _start(run)
    _finish(run, _spawn(run, 7), "FAIL", facts="1 ≤ n → wrong")
    token = _spawn(run, 7)

    for command in (["start", token], ["facts"]):
        printed = subprocess.run(
            [sys.executable, batch.__file__, *command],
            env={**os.environ, "PYTHONIOENCODING": "cp1252"},
            stdout=subprocess.PIPE,
            check=True,
        ).stdout.decode("utf-8")
        assert "1 ≤ n → wrong" in printed


def test_a_passed_problem_leaves_the_queue(run: Run) -> None:
    _start(run, 2)
    token = _spawn(run, 7)
    _write(7)

    _finish(run, token, "PASS")

    assert _states(run) == {7: "done", 8: "waiting"}


def test_a_late_worker_neither_ends_nor_counts_as_the_newer_attempt(run: Run) -> None:
    _start(run)
    late = _spawn(run, 7)
    run("finish", late, "LOST")
    retry = _spawn(run, 7)
    _write(7)

    for result in ("FAIL", "PASS"):
        with pytest.raises(SystemExit, match="newer attempt"):
            _finish(run, late, result)
        assert _states(run) == {7: "running"}

    _finish(run, retry, "PASS")
    assert _states(run) == {7: "done"}


@pytest.mark.parametrize(
    ("left_in_folder", "kept"), [("newest", "newest"), (STUB, "old"), ("", "old")]
)
def test_a_retry_clears_the_backup_and_keeps_the_newest_solution(
    run: Run, left_in_folder: str, kept: str
) -> None:
    _start(run)
    token = _spawn(run, 7)
    folder = _write(7, left_in_folder)
    backup = _write(7, "old", folder="problem_7_backup")
    run("finish", token, "LOST")

    retry = _spawn(run, 7)

    assert "Left by an earlier attempt: problem_7." in run("start", retry)

    assert not backup.exists()
    assert (folder / "solution.py").read_text(encoding="utf-8") == kept
    saved = Path(".scratch/batch/backups").glob("*/solution.py")
    assert [path.read_text(encoding="utf-8") for path in saved] == ["old"]


def test_a_refused_abandon_says_how_to_restore_a_problem_from_before_the_batch(run: Run) -> None:
    solution = _write(7, "old") / "solution.py"
    _commit_all()
    _start(run)
    _pass(run, 7)
    solution.unlink()

    with pytest.raises(SystemExit, match=r"`git restore leetcode/problem_7/solution\.py`"):
        run("abandon", "--yes")


def test_a_pass_clears_the_backup_of_its_own_worker(run: Run) -> None:
    _start(run)
    token = _spawn(run, 7)
    folder = _write(7, STUB)
    backup = _write(7, "solved", folder="problem_7_backup")

    _finish(run, token, "PASS")

    assert not backup.exists()
    assert (folder / "solution.py").read_text(encoding="utf-8") == "solved"


def test_a_late_worker_leaves_the_backup_of_the_newer_attempt(run: Run) -> None:
    _start(run)
    late = _spawn(run, 7)
    run("finish", late, "LOST")
    _spawn(run, 7)
    _write(7, STUB)
    backup = _write(7, "solved", folder="problem_7_backup")

    with pytest.raises(SystemExit):
        _finish(run, late, "PASS")

    assert backup.exists()


@pytest.mark.parametrize("leftover", ["leetcode/problem_7", "leetcode/problem_7/__pycache__"])
def test_a_spawn_clears_a_folder_that_a_branch_switch_left_without_files(
    run: Run, leftover: str
) -> None:
    _start(run)
    Path(leftover).mkdir(parents=True)
    if leftover.endswith("__pycache__"):
        Path(leftover, "solution.cpython-313.pyc").write_bytes(b"")

    prompt = run("start", _spawn(run, 7))

    assert "In the repo before this batch: none." in prompt
    assert _files() == set()


def test_a_spawn_keeps_a_folder_with_a_file_beside_its_cache(run: Run) -> None:
    _start(run)
    cache = Path("leetcode/problem_7/__pycache__")
    cache.mkdir(parents=True)
    (cache.parent / "README.md").write_text("mine", encoding="utf-8")

    prompt = run("start", _spawn(run, 7))

    assert "In the repo before this batch: problem_7." in prompt
    assert (cache.parent / "README.md").read_text(encoding="utf-8") == "mine"


def test_a_number_given_twice_starts_one_attempt(run: Run) -> None:
    _start(run, 2)

    assert len(_tokens(run("spawn", 7, 7, 8))) == 2


def test_a_lost_worker_is_no_failure(run: Run) -> None:
    _start(run)
    run("finish", _spawn(run, 7), "LOST")
    assert "failed 0 times: 7" in run("status")

    _finish(run, _spawn(run, 7), "FAIL")
    assert "failed 1 times: 7" in run("status")


def test_a_resume_logs_running_attempts_as_lost(run: Run) -> None:
    _start(run)
    _spawn(run, 7)
    with pytest.raises(SystemExit, match="BATCH EXISTS"):
        run("claim")
    assert _states(run) == {7: "running"}

    assert "failed 0 times: 7" in run("claim", "--resume")


@pytest.mark.parametrize("missing", ["solution.py", "test_solution.py", "json"])
def test_a_pass_needs_a_finished_problem(run: Run, missing: str) -> None:
    _start(run)
    token = _spawn(run, 7)
    folder = _write(7)
    (PROBLEMS / "problem_7.json" if missing == "json" else folder / missing).unlink()

    with pytest.raises(SystemExit):
        _finish(run, token, "PASS")

    assert _states(run) == {7: "running"}


def test_a_pass_records_the_folder_name_when_it_differs_from_the_slug(
    run: Run, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(
        FakeScraper,
        "get_problem_by_number",
        lambda _self, _number: {"titleSlug": "7-sum", "topicTags": []},
    )
    _start(run)
    token = _spawn(run, 7)
    _write(7)

    _finish(run, token, "PASS")

    assert run("status", "--list").split() == ["7", "none", "new", "done", "problem_7"]


@pytest.mark.parametrize("kind", ["file", "link"])
def test_a_spawn_refuses_a_problem_path_that_is_no_folder(run: Run, kind: str) -> None:
    _start(run, 2)
    path = Path("leetcode/problem_8")
    if kind == "file":
        path.write_text("mine", encoding="utf-8")
    else:
        Path("empty").mkdir()
        try:
            path.symlink_to(Path("empty").resolve(), target_is_directory=True)
        except OSError:
            pytest.skip("this system makes no symlink")

    with pytest.raises(SystemExit, match="leetcode/problem_8 is not a folder"):
        run("spawn", 7, 8)

    assert _states(run) == {7: "waiting", 8: "waiting"}
    assert _files() == {"problem_8"}


@pytest.mark.parametrize(
    ("topic", "kind"), [("Database", "NON_PYTHON"), ("Shell", "NON_PYTHON"), ("Math", "PREMIUM")]
)
def test_a_manifest_tells_a_premium_sql_problem_from_a_python_one(
    run: Run, monkeypatch: pytest.MonkeyPatch, topic: str, kind: str
) -> None:
    premium = {
        "questionFrontendId": "7",
        "titleSlug": "problem-7",
        "isPaidOnly": True,
        "topicTags": [{"name": topic}],
    }
    monkeypatch.setattr(batch, "LeetCodeScraper", LeetCodeScraper)
    monkeypatch.setattr(LeetCodeScraper, "get_problem_by_number", lambda _self, _number: premium)
    _write_lists(f"{HANDLED}UNSCRAPABLE_QUEUE: list = []\n{OTHERS}")
    run("claim")

    assert f"{kind} 7 problem-7" in run("manifest", 1).splitlines()


def _write_lists(text: str) -> None:
    LISTS.parent.mkdir(parents=True)
    LISTS.write_text(text, encoding="utf-8")
    _commit_all()


@pytest.mark.parametrize(
    "topic, filed",
    [
        (
            "Database",
            'UNSCRAPABLE_QUEUE: list = []\nNON_PYTHON_PROBLEMS = [\n    (595, "c"),\n'
            '    (7, "problem-7"),\n]\n',
        ),
        ("Array", f'UNSCRAPABLE_QUEUE: list = [\n    (7, "problem-7"),\n]\n{OTHERS}'),
    ],
)
def test_a_manifest_files_a_problem_it_cannot_build_once(
    run: Run, monkeypatch: pytest.MonkeyPatch, topic: str, filed: str
) -> None:
    premium = {
        "questionFrontendId": "7",
        "titleSlug": "problem-7",
        "isPaidOnly": True,
        "topicTags": [{"name": topic}],
    }
    monkeypatch.setattr(batch, "LeetCodeScraper", LeetCodeScraper)
    monkeypatch.setattr(LeetCodeScraper, "get_problem_by_number", lambda _self, _number: premium)
    _offer(monkeypatch, 7)
    _write_lists(f"{HANDLED}UNSCRAPABLE_QUEUE: list = []\n{OTHERS}")
    run("claim")

    run("manifest", 1)
    run("manifest", 2)

    assert LISTS.read_text(encoding="utf-8") == f"{HANDLED}{filed}"


def _track(*paths: Path) -> None:
    subprocess.run(["git", "add", "--", *map(str, paths)], check=True)


def _commit_all() -> None:
    _track(Path())
    identity = ["-c", "user.name=test", "-c", "user.email=test@example.com"]
    subprocess.run(
        ["git", *identity, "commit", "-q", "-m", "batch"],
        check=True,
        env={**os.environ, "GIT_CONFIG_GLOBAL": os.devnull},
    )


def _files() -> set[str]:
    """Return the name of each problem's JSON file, folder and page on disk."""
    found = [*PROBLEMS.iterdir(), *Path("leetcode").iterdir(), *PAGES.glob("*")]
    return {path.name for path in found}


def test_a_skip_removes_only_what_the_batch_made_for_that_problem(run: Run) -> None:
    _start(run, 2, existing=(99,))
    tokens = [_spawn(run, 7), _spawn(run, 8)]
    for number in (7, 8):
        _write(number)
        _write_page(number)
    _write(7, folder="problem_7_backup")
    with pytest.raises(SystemExit, match="LOST"):
        run("skip", 7)
    for token in tokens:
        _finish(run, token, "FAIL")

    run("skip", 7)

    assert _states(run) == {7: "skipped", 8: "waiting"}
    assert _files() == {
        "problem_8",
        "problem_8.json",
        "problem-8.mdx",
        "problem_99",
        "problem_99.json",
    }


def test_a_skip_refuses_staged_files_until_they_are_unstaged(run: Run) -> None:
    older = _write_page(1).name
    _commit_all()
    _start(run)
    token = _spawn(run, 7)
    _write(7)
    _write_page(7)
    _finish(run, token, "PASS")
    run("stage")
    staged = _staged()

    with pytest.raises(SystemExit) as refused:
        run("skip", 7)

    assert _states(run) == {7: "done"}
    assert _staged() == staged
    assert _files() == {older, "problem_7", "problem_7.json", "problem-7.mdx"}
    unstage = str(refused.value).split("`")[1]
    assert unstage.startswith("git restore --staged -- ")
    subprocess.run(unstage.split(), check=True)
    run("skip", 7)
    assert _states(run) == {7: "skipped"}
    assert _files() == {older}


@pytest.mark.parametrize("spawned", [True, False])
def test_a_skip_keeps_a_problem_that_predates_the_batch(run: Run, spawned: bool) -> None:
    _start(run, existing=(7,))
    if spawned:
        _finish(run, _spawn(run, 7), "FAIL")

    run("skip", 7)

    assert _files() == {"problem_7", "problem_7.json"}


def _start_mixed_batch(run: Run, monkeypatch: pytest.MonkeyPatch) -> None:
    """Leave 7 passed, 8 failed, 9 failed but tracked, and 10 failed but older than the batch."""
    _offer(monkeypatch, 7, 8, 9, 10)
    _start(run, 4, existing=(10,))
    for number, result in ((7, "FAIL"), (7, "PASS"), (8, "FAIL"), (9, "FAIL"), (10, "FAIL")):
        token = _spawn(run, number)
        _write(number)
        _finish(run, token, result)
    _track(Path("leetcode/problem_9"), PROBLEMS / "problem_9.json")


KEPT = {f"problem_{n}{suffix}" for n in (7, 9, 10) for suffix in ("", ".json")}


def test_an_abandon_only_shows_what_it_would_remove(
    run: Run, monkeypatch: pytest.MonkeyPatch
) -> None:
    _start_mixed_batch(run, monkeypatch)

    shown = run("abandon")

    assert "leetcode/problem_8\n" in shown
    assert not any(f"problem_{number}" in shown for number in (7, 9, 10))
    assert _files() == KEPT | {"problem_8", "problem_8.json"}
    assert _states(run) == {7: "done", 8: "waiting", 9: "waiting", 10: "waiting"}


def test_an_abandon_removes_unfinished_problems_and_the_state(
    run: Run, monkeypatch: pytest.MonkeyPatch
) -> None:
    _start_mixed_batch(run, monkeypatch)

    run("abandon", "--yes")

    assert _files() == KEPT
    _commit_all()
    assert "NEW BATCH" in run("claim")


def test_an_abandon_waits_for_a_running_attempt(run: Run) -> None:
    _start(run)
    token = _spawn(run, 7)
    _write(7)

    with pytest.raises(SystemExit, match=token):
        run("abandon", "--yes")

    assert _files() == {"problem_7", "problem_7.json"}
    run("finish", token, "LOST")
    run("abandon", "--yes")
    assert _files() == set()


@pytest.mark.parametrize(
    "last_removed", ["leetcode/problem_8/solution.py", ".scratch/batch/attempts/7-2.json"]
)
def test_an_interrupted_abandon_can_be_repeated(
    run: Run, monkeypatch: pytest.MonkeyPatch, last_removed: str
) -> None:
    _start_mixed_batch(run, monkeypatch)
    last = Path(last_removed)
    remove_folder = shutil.rmtree

    def interrupted(folder: Path) -> None:
        if folder in last.parents:
            last.unlink()
            raise KeyboardInterrupt
        remove_folder(folder)

    with monkeypatch.context() as patch:
        patch.setattr(shutil, "rmtree", interrupted)
        with pytest.raises(KeyboardInterrupt):
            run("abandon", "--yes")

    run("abandon", "--yes")

    assert _files() == KEPT
    _commit_all()
    assert "NEW BATCH" in run("claim")


def _staged() -> set[str]:
    diff = ["git", "diff", "--cached", "--name-only"]
    return set(subprocess.run(diff, check=True, stdout=subprocess.PIPE, text=True).stdout.split())


def test_a_stage_leaves_the_edits_of_a_contributor_alone(run: Run) -> None:
    _start(run, 2)
    token = _spawn(run, 7)
    _write(7)
    _write_page(7)
    _finish(run, token, "PASS")
    run("skip", 8)
    _write(99)
    _write_page(99)
    catalog = Path("docs/site/catalog/topics/array.mdx")
    catalog.parent.mkdir(parents=True)
    catalog.write_text("", encoding="utf-8")
    readme = Path("README.md")
    count = "<!-- problem-count:start -->{}<!-- problem-count:end --> café\n"
    readme.write_text(count.format(1), encoding="utf-8", newline="\n")
    _track(readme)
    readme.write_text(count.format(2) + "a draft\n", encoding="utf-8", newline="\n")

    run("stage")

    assert _staged() == {
        "README.md",
        "docs/site/catalog/topics/array.mdx",
        "docs/site/problems/problem-7.mdx",
        "leetcode/problem_7/solution.py",
        "leetcode/problem_7/test_solution.py",
        (PROBLEMS / "problem_7.json").as_posix(),
    }
    staged = subprocess.run(["git", "show", ":README.md"], check=True, stdout=subprocess.PIPE)
    assert staged.stdout.decode() == count.format(2)


def test_a_stage_takes_the_older_pages_that_the_batch_changed(run: Run) -> None:
    older = _write_page(1)
    _commit_all()
    _start(run)
    token = _spawn(run, 7)
    _write(7)
    _write_page(7)
    _finish(run, token, "PASS")
    older.write_text("a link to the new topic page", encoding="utf-8")

    run("stage")

    assert older.as_posix() in _staged()


def test_a_stage_needs_every_problem_finished_and_solved(run: Run) -> None:
    _start(run, 2)
    for number in (7, 8):
        with pytest.raises(SystemExit, match=f"#{number} is waiting"):
            run("stage")
        token = _spawn(run, number)
        _write(number)
        _finish(run, token, "PASS")
    _write(7, STUB)

    with pytest.raises(SystemExit, match="stub"):
        run("stage")

    assert _staged() == set()


def _run_timed_batch(run: Run, monkeypatch: pytest.MonkeyPatch) -> None:
    """Pass 7 at once and 8 after a lost worker, and skip 9 after a failure, in 30 minutes."""
    _start(run, 3)
    timeline = [
        (0, 7, "PASS"),
        (0, 8, "LOST"),
        (600, 8, "PASS"),
        (1200, 9, "FAIL"),
    ]
    for start, number, result in timeline:
        monkeypatch.setattr("time.time", lambda start=start: 1_000_000 + start)
        token = _spawn(run, number)
        monkeypatch.setattr("time.time", lambda start=start: 1_000_060 + start)
        run("start", token)
        _write(number)
        monkeypatch.setattr("time.time", lambda start=start: 1_000_600 + start)
        _finish(run, token, result)
    run("skip", 9)


def test_a_summary_leaves_lost_attempts_out_of_the_first_pass_rate(
    run: Run, monkeypatch: pytest.MonkeyPatch
) -> None:
    _run_timed_batch(run, monkeypatch)

    assert run("summary").splitlines() == [
        "problems passed: 2, skipped: 1",
        "attempts failed: 1, lost: 1",
        "problems per hour: 4.0",
        "mean subagent seconds: 600",
        "mean attempts in flight: 1.0",
        "first-pass rate: 67% (2 of 3)",
    ]
    run("claim", "--resume")
    note = "(resumed, not comparable: idle time counts)"
    resumed = run("summary").splitlines()
    assert f"problems per hour: 4.0 {note}" in resumed
    assert f"mean subagent seconds: 600 {note}" in resumed
    assert f"mean attempts in flight: 1.0 {note}" in resumed


def test_a_summary_of_a_fresh_batch_has_no_rates(run: Run) -> None:
    _start(run)
    _spawn(run, 7)

    assert run("summary").count("n/a") == 4


def test_a_summary_counts_the_attempts_that_overlap(
    run: Run, monkeypatch: pytest.MonkeyPatch
) -> None:
    _start(run, 2)
    monkeypatch.setattr("time.time", lambda: 1_000_000)
    tokens = _tokens(run("spawn", 7, 8))
    for number, token, end in ((7, tokens[0], 100), (8, tokens[1], 300)):
        monkeypatch.setattr("time.time", lambda end=end: 1_000_000 + end)
        _write(number)
        _finish(run, token, "PASS")

    printed = run("summary").splitlines()

    assert "mean subagent seconds: 200" in printed
    assert "mean attempts in flight: 1.3" in printed


def test_a_summary_lists_the_attempts_as_tsv(run: Run, monkeypatch: pytest.MonkeyPatch) -> None:
    _run_timed_batch(run, monkeypatch)

    assert run("summary", "--tsv").splitlines() == [
        "number\tattempt\tspawned\tstart\tend\tresult",
        "7\t1\t1000000\t1000060\t1000600\tPASS",
        "8\t1\t1000000\t1000060\t1000600\tLOST",
        "8\t2\t1000600\t1000660\t1001200\tPASS",
        "9\t1\t1001200\t1001260\t1001800\tFAIL",
    ]


def _finish_at_once(barrier: Barrier, token: str) -> None:
    barrier.wait(timeout=60)
    batch.main(["finish", token, "PASS"])


def test_workers_that_finish_at_the_same_moment_all_count(
    run: Run, monkeypatch: pytest.MonkeyPatch
) -> None:
    numbers = range(1, 9)
    _offer(monkeypatch, *numbers)
    _start(run, 8)
    context = multiprocessing.get_context("spawn")
    barrier = context.Barrier(8)
    workers = []
    for number in numbers:
        token = _spawn(run, number)
        _write(number)
        _write_report(token, "PASS")
        workers.append(context.Process(target=_finish_at_once, args=(barrier, token)))
    for worker in workers:
        worker.start()
    for worker in workers:
        worker.join(timeout=120)

    assert [worker.exitcode for worker in workers] == [0] * 8
    assert _states(run) == dict.fromkeys(numbers, "done")


def test_a_batch_ends_with_its_passed_problems_staged_and_no_state(run: Run) -> None:
    """The docs pages come later, from the lint that runs on the staged files."""
    _start(run, 2)
    run("skip", 8)
    token = _spawn(run, 7)
    _write(7)
    _finish(run, token, "PASS")
    assert "passed: 1, skipped: 1" in run("summary")

    run("stage")
    staged = _staged()
    shown = run("abandon")
    run("abandon", "--yes")

    assert "leetcode/problem_7/solution.py" in staged
    assert "problem_" not in shown
    assert _files() == {"problem_7", "problem_7.json"}
    assert _staged() == staged
    _commit_all()
    assert "NEW BATCH" in run("claim")


def test_an_abandon_keeps_passed_problems_that_were_never_staged(run: Run) -> None:
    _start(run)
    token = _spawn(run, 7)
    _write(7)
    _finish(run, token, "PASS")

    run("abandon", "--yes")

    assert _files() == {"problem_7", "problem_7.json"}


def test_an_abandon_keeps_a_passed_problem_that_another_worker_wrote_into(run: Run) -> None:
    _start(run, 2)
    passed, failed = _spawn(run, 7), _spawn(run, 8)
    _write(7)
    _finish(run, passed, "PASS")
    statement = PROBLEMS / "problem_7.json"
    statement.write_text(json.dumps({"problem_number": "8"}), encoding="utf-8")
    _finish(run, failed, "FAIL")

    run("abandon", "--yes")

    assert _files() == {"problem_7", "problem_7.json"}


def test_a_spawned_line_leads_to_a_prompt_with_nothing_left_to_fill(
    run: Run, monkeypatch: pytest.MonkeyPatch
) -> None:
    picks = [
        {"problem_number": 7, "problem_name": None, "tag_name": "none", "source": "new"},
        {"problem_number": 8, "problem_name": None, "tag_name": "blind-75", "source": "tag"},
    ]
    monkeypatch.setattr(batch, "get_next_problems", lambda _count: picks)
    _start(run, 2)
    worktree = Path.cwd().as_posix()

    lines = run("spawn", 7, 8).splitlines()

    assert all(f'--directory "{worktree}"' in line for line in lines)
    untagged, tagged = (run("start", token) for token in _tokens("\n".join(lines)))
    assert '`_tags` is `{ "list": [] }`' in untagged
    assert '`_tags` is `{ "list": ["blind-75"] }`' in tagged
    for prompt in (untagged, tagged):
        assert worktree in prompt
        assert "$" not in prompt


def test_a_retry_gets_the_newest_report_of_the_attempts_before(run: Run) -> None:
    _start(run)
    first = _spawn(run, 7)
    assert "the sum overflows" not in run("start", first)
    _finish(run, first, "FAIL", facts="the sum overflows, $5 and {x}")
    run("finish", _spawn(run, 7), "LOST")

    assert "the sum overflows, $5 and {x}" in run("start", _spawn(run, 7))


def test_the_clock_starts_once_when_the_agent_does(
    run: Run, monkeypatch: pytest.MonkeyPatch
) -> None:
    _start(run)
    monkeypatch.setattr("time.time", lambda: 1000)
    token = _spawn(run, 7)
    assert "not started" in run("status")

    for now in (1060, 1120):
        monkeypatch.setattr("time.time", lambda now=now: now)
        assert token in run("start", token)

    assert "not started" not in run("status")
    assert run("summary", "--tsv").splitlines()[1] == "7\t1\t1000\t1060\t\tRUNNING"


def test_a_lost_attempt_cannot_start(run: Run) -> None:
    _start(run)
    late = _spawn(run, 7)
    run("claim", "--resume")

    with pytest.raises(SystemExit, match="already LOST"):
        run("start", late)
    _spawn(run, 7)
    with pytest.raises(SystemExit, match="newer attempt"):
        run("start", late)


@pytest.mark.parametrize("result", ["PASS", "FAIL"])
@pytest.mark.parametrize("report", [None, "", "- facts: none", "- status: {}", "- status: LOST"])
def test_a_result_needs_a_report_that_agrees_with_it(
    run: Run, result: str, report: str | None
) -> None:
    _start(run)
    token = _spawn(run, 7)
    _write(7)
    path = _write_report(token, result)
    if report is None:
        path.unlink()
    else:
        path.write_text(report.format(result), encoding="utf-8")

    with pytest.raises(SystemExit, match=path.name):
        run("finish", token, result)

    assert _states(run) == {7: "running"}


def test_the_facts_of_every_attempt_survive_a_resume(run: Run) -> None:
    _start(run, 3)
    _finish(run, _spawn(run, 7), "FAIL", facts="a.md is wrong,\n  on two lines")
    for number, facts in ((7, "b.md is missing"), (8, '"none"')):
        token = _spawn(run, number)
        _write(number)
        _finish(run, token, "PASS", facts=facts)
    stopped = _spawn(run, 9)
    _write_report(stopped, "PASS", facts="c.md is old")
    assert f"{stopped} not started, spawned 0 min ago, report written" in run("status")
    run("claim", "--resume")

    assert run("facts").splitlines() == [
        "#7 attempt 1: a.md is wrong,",
        "  on two lines",
        "#7 attempt 2: b.md is missing",
        "#9 attempt 1: c.md is old",
    ]


def test_a_resume_names_the_command_for_an_attempt_that_only_lacked_its_finish(run: Run) -> None:
    _start(run, 2)
    token = _spawn(run, 7)
    _spawn(run, 8)
    _write(7)
    _write_report(token, "PASS")

    shown = run("claim", "--resume")

    assert [line for line in shown.splitlines() if "finish" in line] == [
        f"{token} left a finished report: run `finish {token} PASS` before you spawn #7 again"
    ]
    run("finish", token, "PASS")
    assert _states(run) == {7: "done", 8: "waiting"}


def _leave_a_backup_in_an_existing_problem(run: Run) -> tuple[str, Path, Path]:
    """Stop where a worker has put a stub over the old solution and not yet restored it."""
    _start(run, existing=(7,))
    token = _spawn(run, 7)
    backup = _write(7, "old", folder="problem_7_backup")
    return token, _write(7, STUB) / "solution.py", backup


@pytest.mark.parametrize("ending", ["PASS", "FAIL", "retry", "skip", "abandon"])
def test_an_existing_problem_gets_its_solution_back_from_the_backup(run: Run, ending: str) -> None:
    token, solution, backup = _leave_a_backup_in_an_existing_problem(run)

    if ending in ("PASS", "FAIL"):
        _finish(run, token, ending)
    else:
        run("finish", token, "LOST")
        run(*{"retry": ("spawn", 7), "skip": ("skip", 7)}.get(ending, ("abandon", "--yes")))

    assert not backup.exists()
    assert solution.read_text(encoding="utf-8") == "old"


def test_a_stage_clears_the_backup_a_lost_worker_left_after_the_pass(run: Run) -> None:
    token, solution, backup = _leave_a_backup_in_an_existing_problem(run)
    _finish(run, token, "PASS")
    _write(7, "old", folder="problem_7_backup")
    _write(7, STUB)

    run("stage")

    assert not backup.exists()
    assert solution.read_text(encoding="utf-8") == "old"


def test_a_backup_older_than_the_batch_stays(run: Run) -> None:
    run("claim")
    _write(7)
    backup = _write(7, "mine", folder="problem_7_backup")
    run("manifest", 1)

    _finish(run, _spawn(run, 7), "PASS")
    run("stage")

    assert (backup / "solution.py").read_text(encoding="utf-8") == "mine"


def _pass(run: Run, number: int) -> Path:
    token = _spawn(run, number)
    solution = _write(number, "solved") / "solution.py"
    _finish(run, token, "PASS")
    return solution


def test_an_abandon_keeps_the_state_while_a_passed_problem_holds_a_stub(run: Run) -> None:
    _start(run)
    solution = _pass(run, 7)
    saved = Path(".scratch/batch/regen/problem_7.py")
    saved.parent.mkdir()
    shutil.move(solution, saved)
    solution.write_text(STUB, encoding="utf-8")

    with pytest.raises(SystemExit, match="nothing was removed"):
        run("abandon", "--yes")

    assert saved.read_text(encoding="utf-8") == "solved"
    shutil.move(saved, solution)
    run("abandon", "--yes")
    assert solution.read_text(encoding="utf-8") == "solved"


def test_a_skip_lets_the_batch_go_when_a_passed_problem_holds_a_stub(run: Run) -> None:
    _start(run)
    _pass(run, 7).write_text(STUB, encoding="utf-8")

    run("skip", 7)
    run("abandon", "--yes")

    assert _files() == set()


def test_an_abandon_restores_a_passed_problem_from_a_backup(run: Run) -> None:
    _start(run)
    solution = _pass(run, 7)
    backup = _write(7, "solved", folder="problem_7_backup")
    _write(7, STUB)

    run("abandon", "--yes")

    assert not backup.exists()
    assert solution.read_text(encoding="utf-8") == "solved"


def test_an_abandon_keeps_the_saved_solution_of_an_existing_problem(run: Run) -> None:
    _start(run, existing=(7,))
    token = _spawn(run, 7)
    _write(7, "old", folder="problem_7_backup")
    run("finish", token, "LOST")
    _finish(run, _spawn(run, 7), "FAIL")
    _write(7, STUB)

    with pytest.raises(SystemExit, match="nothing was removed"):
        run("abandon", "--yes")

    saved = Path(".scratch/batch/backups").glob("*/solution.py")
    assert [path.read_text(encoding="utf-8") for path in saved] == ["old"]


def _write_two_sum() -> Path:
    """Write a real statement, which the generator can build, beside a solved folder."""
    root = Path(batch.__file__).parents[2]
    shutil.copy(root / PROBLEMS / "two_sum.json", PROBLEMS)
    folder = Path("leetcode/two_sum")
    folder.mkdir()
    (folder / "solution.py").write_text("solved", encoding="utf-8")
    (folder / "test_solution.py").write_text("old tests", encoding="utf-8")
    return folder


@pytest.fixture(params=["in a batch", "with no batch"])
def two_sum(request: pytest.FixtureRequest, run: Run) -> Path:
    if request.param == "in a batch":
        _start(run)
    return _write_two_sum()


def _contents(folder: Path) -> dict[str, str]:
    return {path.name: path.read_text(encoding="utf-8") for path in folder.iterdir()}


def test_a_regenerate_rewrites_every_file_but_the_solution(run: Run, two_sum: Path) -> None:
    had_batch = Path(".scratch/batch").exists()

    run("regenerate", "two_sum")

    assert (two_sum / "solution.py").read_text(encoding="utf-8") == "solved"
    assert "class TestTwoSum" in (two_sum / "test_solution.py").read_text(encoding="utf-8")
    assert (two_sum / "helpers.py").exists()
    assert Path(".scratch/batch").exists() == had_batch


def _kept_copies() -> list[dict[str, str]]:
    return [_contents(path) for path in sorted(Path(".scratch").glob("two_sum-*"))]


@pytest.mark.parametrize("name", ["two_sum", "Two_Sum"])
@pytest.mark.parametrize("state", ["unstaged", "staged", "untracked", "ignored"])
def test_a_regenerate_keeps_a_copy_of_uncommitted_changes(
    run: Run, two_sum: Path, state: str, name: str
) -> None:
    if not Path("leetcode", name).exists():
        pytest.skip("this file system is case-sensitive")
    if state in ("unstaged", "staged"):
        _commit_all()
    if state == "ignored":
        Path(".gitignore").write_text("test_solution.py", encoding="utf-8")
    (two_sum / "test_solution.py").write_text("mine", encoding="utf-8")
    if state == "staged":
        _track(two_sum / "test_solution.py")

    printed = run("regenerate", name)

    (copy,) = [path for path in Path(".scratch").iterdir() if path.name != "batch"]
    assert _contents(copy) == {"test_solution.py": "mine"}
    assert copy.as_posix() in printed
    assert "test_solution.py" in printed


def test_a_regenerate_of_committed_files_keeps_no_copy(run: Run, two_sum: Path) -> None:
    _commit_all()

    printed = run("regenerate", two_sum.name)

    assert _kept_copies() == []
    assert "uncommitted" not in printed


def test_a_regenerate_keeps_the_python_playground_that_the_notebook_replaces(
    run: Run, two_sum: Path
) -> None:
    playground = two_sum / "playground.py"
    playground.write_text("committed", encoding="utf-8")
    _commit_all()
    playground.write_text("mine", encoding="utf-8")

    assert "playground.py" in run("regenerate", "two_sum")

    assert _kept_copies() == [{"playground.py": "mine"}]
    assert playground.read_text(encoding="utf-8") == "mine"


def test_a_regenerate_runs_again_after_each_edit_of_the_statement(run: Run, two_sum: Path) -> None:
    _commit_all()
    run("regenerate", "two_sum")
    first = (two_sum / "README.md").read_text(encoding="utf-8")
    statement = PROBLEMS / "two_sum.json"
    data = json.loads(statement.read_text(encoding="utf-8")) | {"problem_title": "Renamed"}
    statement.write_text(json.dumps(data), encoding="utf-8")

    run("regenerate", "two_sum")
    run("regenerate", "two_sum")

    assert "Renamed" in (two_sum / "README.md").read_text(encoding="utf-8")
    assert _kept_copies() == [{"README.md": first}]


def test_a_regenerate_refuses_python_that_fails_only_when_compiled(run: Run, two_sum: Path) -> None:
    before = _contents(two_sum)
    statement = PROBLEMS / "two_sum.json"
    data = json.loads(statement.read_text(encoding="utf-8"))
    data["helpers_run_signature"] = "(solution_class: type, nums: list[int], nums: int)"
    statement.write_text(json.dumps(data), encoding="utf-8")

    with pytest.raises(
        SystemExit, match=r"(?s)nothing was changed.*duplicate (argument|parameter)"
    ):
        run("regenerate", "two_sum")

    assert _contents(two_sum) == before


@pytest.mark.parametrize("file", ["test_solution.py", "playground.ipynb"])
def test_a_regenerate_never_installs_python_that_does_not_parse(
    run: Run, two_sum: Path, file: str
) -> None:
    before = _contents(two_sum)
    statement = PROBLEMS / "two_sum.json"
    data = json.loads(statement.read_text(encoding="utf-8"))
    if file == "playground.ipynb":
        data["playground_setup"] = "nums = ("
    else:
        methods = data["_test_methods"]["list"]
        methods[0]["test_cases"]["list"][0] = "([2, 7], 9, (0, 1]"
    statement.write_text(json.dumps(data), encoding="utf-8")

    with pytest.raises(SystemExit, match=rf"(?s)nothing was changed.*{file}"):
        run("regenerate", "two_sum")

    assert _contents(two_sum) == before
    assert _kept_copies() == []


def test_a_regenerate_leaves_files_that_pass_the_formatter(run: Run, two_sum: Path) -> None:
    run("regenerate", "two_sum")

    generated = [str(path) for path in two_sum.iterdir() if path.suffix in (".py", ".ipynb")]
    generated.remove(str(two_sum / "solution.py"))
    subprocess.run([find_ruff_bin(), "format", "--check", *generated], check=True)


def test_a_regenerate_leaves_an_older_backup_alone(run: Run, two_sum: Path) -> None:
    backup = Path("leetcode/two_sum_backup")
    backup.mkdir()
    (backup / "solution.py").write_text("older", encoding="utf-8")

    run("regenerate", "two_sum")

    assert _contents(backup) == {"solution.py": "older"}
    assert (two_sum / "solution.py").read_text(encoding="utf-8") == "solved"


@pytest.mark.parametrize("failing", ["generate_problem", "copytree"])
def test_a_regenerate_that_stops_puts_every_file_back(
    run: Run,
    two_sum: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    failing: str,
) -> None:
    before = _contents(two_sum)
    owner = batch if failing == "generate_problem" else shutil
    real = getattr(owner, failing)

    def interrupted(*args: object, **kwargs: object) -> None:
        real(*args, **kwargs)
        if failing == "generate_problem" or args[1] == two_sum:
            raise KeyboardInterrupt

    with monkeypatch.context() as patch:
        patch.setattr(owner, failing, interrupted)
        with pytest.raises(KeyboardInterrupt):
            run("regenerate", "two_sum")

    assert _contents(two_sum) == before
    assert "two_sum was not regenerated: its files are as before" in capsys.readouterr().err


def test_a_regenerate_that_cannot_put_a_file_back_says_where_the_copies_are(
    run: Run, two_sum: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    real = shutil.copytree

    def fails(*args: Any, **kwargs: Any) -> None:
        real(*args, **kwargs)
        if args[1] == two_sum:
            monkeypatch.setattr(Path, "replace", locked)
            raise OSError("disk error")

    def locked(_self: Path, target: Path) -> None:
        raise PermissionError(target)

    monkeypatch.setattr(shutil, "copytree", fails)
    with pytest.raises(SystemExit, match="are half regenerated") as stopped:
        run("regenerate", "two_sum")

    saved = Path(str(stopped.value).split()[-1])
    assert _contents(saved) == {"test_solution.py": "old tests"}
    assert (two_sum / "solution.py").read_text(encoding="utf-8") == "solved"
    assert "as before" not in capsys.readouterr().err


def test_a_regenerate_of_a_statement_with_another_name_changes_nothing(
    run: Run, two_sum: Path
) -> None:
    before = _contents(two_sum)
    statement = PROBLEMS / "two_sum.json"
    data = json.loads(statement.read_text(encoding="utf-8")) | {"problem_name": "other"}
    statement.write_text(json.dumps(data), encoding="utf-8")

    with pytest.raises(SystemExit, match="nothing was changed"):
        run("regenerate", "two_sum")

    assert _contents(two_sum) == before


def test_a_regenerate_with_a_broken_statement_changes_nothing(run: Run, two_sum: Path) -> None:
    (PROBLEMS / "two_sum.json").write_text("{", encoding="utf-8")

    with pytest.raises(SystemExit, match="nothing was changed"):
        run("regenerate", "two_sum")

    assert (two_sum / "test_solution.py").read_text(encoding="utf-8") == "old tests"


def test_a_regenerate_without_a_solution_creates_nothing(run: Run, two_sum: Path) -> None:
    (two_sum / "solution.py").unlink()
    before = _files()

    with pytest.raises(SystemExit, match=r"solution\.py is missing, so nothing was generated"):
        run("regenerate", "two_sum")

    assert _files() == before


def test_the_batch_and_the_catalog_count_problems_in_the_same_files() -> None:
    script = Path(batch.__file__).parents[1] / "gen_catalog.py"

    assert set(batch.COUNT_FILES) == set(runpy.run_path(str(script))["COUNT_FILES"])


@pytest.mark.parametrize(
    "solution, code",
    [
        ("def run(n: int) -> int:\n    return 0\n", "unused-function-parameter"),
        ("out: list[int] = []\nout.append(1)\nout.append(2)\n", "repeated-append"),
        ('import re\n\nre.findall(r"[0-9]+", "a1")\n', r"solution\.py:3: write"),
        ('import re\n\nre.sub("[^a-zA-Z0-9_]", "", "a!")\n', r"solution\.py:3: write"),
        ('import re\n\nre.compile("[^0-9]")\n', r"solution\.py:3: write"),
        ('import re\n\nre.split(r"[_0-9A-Za-z]+", "a")\n', r"solution\.py:3: write"),
        ('import re\n\nre.search(r"\\\\[0-9]", "a")\n', r"solution\.py:3: write"),
        ('import re\n\nre.match(r"\\[0-9][0-9]", "a")\n', r"solution\.py:3: write"),
        ('import re\n\nre.fullmatch("[0-9]", "1")\n', "needs `flags=re.ASCII`"),
    ],
)
def test_a_pass_refuses_what_sonar_flags(run: Run, solution: str, code: str) -> None:
    _start(run)
    token = _spawn(run, 7)
    _write(7, solution)

    with pytest.raises(SystemExit, match=code) as refused:
        _finish(run, token, "PASS")

    assert str(refused.value).endswith(
        "Fix the file, rerun its tests with "
        "`bake p-test -p problem_7 > .scratch/batch/problem_7_test.log 2>&1`, "
        "and once they pass, log PASS again"
    )


@pytest.mark.parametrize(
    "call",
    [
        're.findall("[0-9a-f]+", "[0-9]")',
        're.escape("[0-9]")',
        r're.findall(r"\[0-9]", "[0-9]")',
        r're.findall(r"\\\[0-9]", "a")',
        're.findall("[a-zA-Z__]", "a")',
    ],
)
def test_a_pass_accepts_what_only_looks_like_a_spelled_out_class(run: Run, call: str) -> None:
    _start(run)
    token = _spawn(run, 7)
    _write(7, f"import re\n\n{call}\n")

    assert _finish(run, token, "PASS") == f"{token} PASS\n"


TAGS = Path("src/leetcode_py/cli/resources/leetcode/json/tags.json5")
NO_TAGS = "{\n    demo: [\n    ],\n}\n"


def _pass_premium(run: Run, monkeypatch: pytest.MonkeyPatch, lists: str) -> None:
    pick = {"problem_number": 7, "problem_name": "problem-7", "tag_name": "demo"}
    monkeypatch.setattr(
        batch, "get_next_problems", lambda _count: [pick | {"source": "unscrapable"}]
    )
    TAGS.write_text(NO_TAGS, encoding="utf-8")
    Path("bakefile.py").write_text('    problem: str = "old"\n', encoding="utf-8")
    _write_lists(lists)
    _start(run)
    token = _spawn(run, 7)
    _write(7)
    _finish(run, token, "PASS")


@pytest.mark.parametrize(
    "queue, left",
    [
        ('[\n    (7, "problem-7"),\n    (77, "b"),\n]', '[\n    (77, "b"),\n]'),
        ('[(7, "problem-7")]', "[]"),
        ('[(7, "problem-7"), (77, "b")]', '[(77, "b")]'),
    ],
)
def test_a_register_records_the_passed_problems(
    run: Run, monkeypatch: pytest.MonkeyPatch, queue: str, left: str
) -> None:
    _pass_premium(run, monkeypatch, f"{HANDLED}UNSCRAPABLE_QUEUE: list = {queue}\n{OTHERS}")

    assert "moved 1 " in run("register")
    assert "moved 0 " in run("register")

    assert '"problem_7"' in TAGS.read_text(encoding="utf-8")
    assert Path("bakefile.py").read_text(encoding="utf-8") == '    problem: str = "problem_7"\n'
    assert LISTS.read_text(encoding="utf-8") == f"{MOVED}UNSCRAPABLE_QUEUE: list = {left}\n{OTHERS}"


def test_a_register_writes_nothing_when_a_premium_number_is_not_filed(
    run: Run, monkeypatch: pytest.MonkeyPatch
) -> None:
    lists = f'{HANDLED}UNSCRAPABLE_QUEUE: list = [(77, "b")]\n'
    _pass_premium(run, monkeypatch, lists)

    with pytest.raises(SystemExit, match="#7 in neither"):
        run("register")

    assert TAGS.read_text(encoding="utf-8") == NO_TAGS
    assert Path("bakefile.py").read_text(encoding="utf-8") == '    problem: str = "old"\n'
    assert LISTS.read_text(encoding="utf-8") == lists


def test_a_register_makes_the_highest_number_the_default(
    run: Run, monkeypatch: pytest.MonkeyPatch
) -> None:
    _offer(monkeypatch, 9, 8)
    LISTS.parent.mkdir(parents=True)
    LISTS.write_text(f"{HANDLED}UNSCRAPABLE_QUEUE: list = []\n", encoding="utf-8")
    Path("bakefile.py").write_text('    problem: str = "old"\n', encoding="utf-8")
    _commit_all()
    _start(run, 2)
    for number in (9, 8):
        token = _spawn(run, number)
        _write(number)
        _finish(run, token, "PASS")

    run("register")

    assert Path("bakefile.py").read_text(encoding="utf-8") == '    problem: str = "problem_9"\n'


@pytest.mark.parametrize(
    "examples, printed",
    [
        ("all official examples included", False),
        ("**All official examples included.**", False),
        ("`all included`", False),
        ("2 is not: too long", True),
        ("all but example 3", True),
        ("all official examples except 2", True),
        ("all official examples included except 2", True),
    ],
)
def test_the_facts_list_the_examples_left_out(run: Run, examples: str, printed: bool) -> None:
    _start(run)
    token = _spawn(run, 7)
    _write(7)
    _write_report(token, "PASS").write_text(
        f"- status: PASS\n- examples: {examples}\n- facts: none\n", encoding="utf-8"
    )
    run("finish", token, "PASS")

    assert run("facts").startswith("#7 example left out: ") is printed
