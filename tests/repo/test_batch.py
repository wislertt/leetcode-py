import io
import json
import multiprocessing
import os
import shutil
import subprocess
from collections.abc import Callable
from multiprocessing.synchronize import Barrier
from pathlib import Path

import batch
import pytest

PROBLEMS = Path("src/leetcode_py/cli/resources/leetcode/json/problems")
PAGES = Path("docs/site/problems")
STUB = "class Solution:\n    # TODO: Implement run\n    pass\n"
Run = Callable[..., str]


class FakeScraper:
    def get_problem_by_number(self, number: int) -> dict[str, str]:
        return {"titleSlug": f"problem-{number}"}

    def format_problem_info(self, problem: dict[str, str]) -> dict[str, str]:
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
    return run("spawn", number).split("attempt=")[1].split()[0]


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
    run("finish", token, "PASS")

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


def test_a_passed_problem_leaves_the_queue(run: Run) -> None:
    _start(run, 2)
    token = _spawn(run, 7)
    _write(7)

    run("finish", token, "PASS")

    assert _states(run) == {7: "done", 8: "waiting"}


def test_a_late_worker_neither_ends_nor_counts_as_the_newer_attempt(run: Run) -> None:
    _start(run)
    late = _spawn(run, 7)
    run("finish", late, "LOST")
    retry = _spawn(run, 7)
    _write(7)

    for result in ("FAIL", "PASS"):
        with pytest.raises(SystemExit, match="newer attempt"):
            run("finish", late, result)
        assert _states(run) == {7: "running"}

    run("finish", retry, "PASS")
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

    assert "left=problem_7" in run("spawn", 7)

    assert not backup.exists()
    assert (folder / "solution.py").read_text(encoding="utf-8") == kept
    saved = Path(".scratch/batch/backups").glob("*/solution.py")
    assert [path.read_text(encoding="utf-8") for path in saved] == ["old"]


def test_a_pass_clears_the_backup_of_its_own_worker(run: Run) -> None:
    _start(run)
    token = _spawn(run, 7)
    folder = _write(7, STUB)
    backup = _write(7, "solved", folder="problem_7_backup")

    run("finish", token, "PASS")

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
        run("finish", late, "PASS")

    assert backup.exists()


def test_a_number_given_twice_starts_one_attempt(run: Run) -> None:
    _start(run, 2)

    assert run("spawn", 7, 7, 8).count("attempt=") == 2


def test_a_lost_worker_is_no_failure(run: Run) -> None:
    _start(run)
    run("finish", _spawn(run, 7), "LOST")
    assert "failed 0 times: 7" in run("status")

    run("finish", _spawn(run, 7), "FAIL")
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
        run("finish", token, "PASS")

    assert _states(run) == {7: "running"}


def test_a_pass_records_the_folder_name_when_it_differs_from_the_slug(
    run: Run, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(
        FakeScraper, "get_problem_by_number", lambda _self, _number: {"titleSlug": "7-sum"}
    )
    _start(run)
    token = _spawn(run, 7)
    _write(7)

    run("finish", token, "PASS")

    assert run("status", "--list").split() == ["7", "none", "new", "done", "problem_7"]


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
        run("finish", token, "FAIL")

    run("skip", 7)

    assert _states(run) == {7: "skipped", 8: "waiting"}
    assert _files() == {
        "problem_8",
        "problem_8.json",
        "problem-8.mdx",
        "problem_99",
        "problem_99.json",
    }


@pytest.mark.parametrize("spawned", [True, False])
def test_a_skip_keeps_a_problem_that_predates_the_batch(run: Run, spawned: bool) -> None:
    _start(run, existing=(7,))
    if spawned:
        run("finish", _spawn(run, 7), "FAIL")

    run("skip", 7)

    assert _files() == {"problem_7", "problem_7.json"}


def _start_mixed_batch(run: Run, monkeypatch: pytest.MonkeyPatch) -> None:
    """Leave 7 passed, 8 failed, 9 failed but tracked, and 10 failed but older than the batch."""
    _offer(monkeypatch, 7, 8, 9, 10)
    _start(run, 4, existing=(10,))
    for number, result in ((7, "FAIL"), (7, "PASS"), (8, "FAIL"), (9, "FAIL"), (10, "FAIL")):
        token = _spawn(run, number)
        _write(number)
        run("finish", token, result)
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
    run("finish", token, "PASS")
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


def test_a_stage_needs_every_problem_finished_and_solved(run: Run) -> None:
    _start(run, 2)
    for number in (7, 8):
        with pytest.raises(SystemExit, match=f"#{number} is waiting"):
            run("stage")
        token = _spawn(run, number)
        _write(number)
        run("finish", token, "PASS")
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
        _write(number)
        monkeypatch.setattr("time.time", lambda start=start: 1_000_600 + start)
        run("finish", token, result)
    run("skip", 9)


def test_a_summary_leaves_lost_attempts_out_of_the_first_pass_rate(
    run: Run, monkeypatch: pytest.MonkeyPatch
) -> None:
    _run_timed_batch(run, monkeypatch)

    assert run("summary").splitlines() == [
        "problems passed: 2, skipped: 1",
        "attempts failed: 1, lost: 1",
        "problems per hour: 4.0",
        "first-pass rate: 67% (2 of 3)",
    ]
    run("claim", "--resume")
    assert "4.0 (resumed, not comparable: idle time counts)" in run("summary")


def test_a_summary_of_a_fresh_batch_has_no_rates(run: Run) -> None:
    _start(run)
    _spawn(run, 7)

    assert run("summary").count("n/a") == 2


def test_a_summary_lists_the_attempts_as_tsv(run: Run, monkeypatch: pytest.MonkeyPatch) -> None:
    _run_timed_batch(run, monkeypatch)

    assert run("summary", "--tsv").splitlines() == [
        "number\tattempt\tstart\tend\tresult",
        "7\t1\t1000000\t1000600\tPASS",
        "8\t1\t1000000\t1000600\tLOST",
        "8\t2\t1000600\t1001200\tPASS",
        "9\t1\t1001200\t1001800\tFAIL",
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
    run("finish", token, "PASS")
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
    run("finish", token, "PASS")

    run("abandon", "--yes")

    assert _files() == {"problem_7", "problem_7.json"}


def test_an_abandon_keeps_a_passed_problem_that_another_worker_wrote_into(run: Run) -> None:
    _start(run, 2)
    passed, failed = _spawn(run, 7), _spawn(run, 8)
    _write(7)
    run("finish", passed, "PASS")
    statement = PROBLEMS / "problem_7.json"
    statement.write_text(json.dumps({"problem_number": "8"}), encoding="utf-8")
    run("finish", failed, "FAIL")

    run("abandon", "--yes")

    assert _files() == {"problem_7", "problem_7.json"}
