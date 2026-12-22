import json
import subprocess
from collections.abc import Callable
from pathlib import Path

import batch
import pytest

PROBLEMS = Path("src/leetcode_py/cli/resources/leetcode/json/problems")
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
    for folder in (PROBLEMS, Path("leetcode")):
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


def _start(run: Run, count: int = 1) -> None:
    run("claim")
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


def _states(run: Run) -> dict[int, str]:
    lines = [line.split() for line in run("status", "--list").splitlines()]
    return {int(number): state for number, _tag, _source, state, _name in lines}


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
