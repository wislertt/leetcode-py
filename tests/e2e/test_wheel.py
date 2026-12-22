import os
import shutil
import subprocess
import sys
import tomllib
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
# every case of this starter fails: it returns [], and each case expects two numbers
PROBLEM = "two_sum"
ASSERTION_FAILURES = ("AssertionError", "assert ")


def _oldest_supported_python() -> str:
    pyproject = tomllib.loads((REPO / "pyproject.toml").read_text(encoding="utf-8"))
    return pyproject["project"]["requires-python"].removeprefix(">=")


def _user_environment() -> dict[str, str]:
    hidden = {"VIRTUAL_ENV", "PYTHONPATH", "PYTHONHOME", "PYTHONIOENCODING"}
    env = {name: value for name, value in os.environ.items() if name not in hidden}
    return env | {"PYTHONUTF8": "0"}


def _run(command: list[str | Path], cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        command,
        cwd=cwd,
        env=_user_environment(),
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        timeout=300,
    )


def _run_ok(command: list[str | Path], cwd: Path) -> str:
    result = _run(command, cwd)
    assert result.returncode == 0, (
        f"{command} exited {result.returncode}\n{result.stdout}\n{result.stderr}"
    )
    return result.stdout


@dataclass(frozen=True)
class CleanEnvironment:
    bin: Path
    folder: Path

    def lcpy(self, *args: str) -> str:
        return _run_ok([self.bin / "lcpy", *args], self.folder)

    def pytest(self) -> tuple[int, list[str], str]:
        """Return the number of cases, the message of each one that did not pass, and the output."""
        report = self.folder / "report.xml"
        command = [self.bin / "python", "-m", "pytest", PROBLEM, f"--junitxml={report}"]
        result = _run(command, self.folder)
        output = f"{result.stdout}\n{result.stderr}"
        assert report.exists(), output
        cases = list(ET.parse(report).iter("testcase"))
        problems = [
            f"{outcome.tag}: {outcome.get('message')}"
            for case in cases
            for outcome in case
            if outcome.tag in {"failure", "error", "skipped"}
        ]
        return len(cases), problems, output


@pytest.fixture(scope="module")
def clean_environment(tmp_path_factory: pytest.TempPathFactory) -> CleanEnvironment:
    root = tmp_path_factory.mktemp("wheel")
    folder = root / "practice"
    folder.mkdir()
    _run_ok(["uv", "build", "--wheel", "--out-dir", root / "dist"], REPO)
    (wheel,) = (root / "dist").glob("*.whl")

    venv = root / "venv"
    _run_ok(["uv", "venv", "--python", _oldest_supported_python(), venv], root)
    bin_folder = venv / ("Scripts" if sys.platform == "win32" else "bin")
    python = bin_folder / "python"
    _run_ok(["uv", "pip", "install", "--python", python, wheel, "pytest"], root)
    return CleanEnvironment(bin=bin_folder, folder=folder)


def test_lcpy_list_shows_the_problem(clean_environment: CleanEnvironment) -> None:
    assert "Two Sum" in clean_environment.lcpy("list")


def test_a_generated_starter_fails_until_it_is_solved(clean_environment: CleanEnvironment) -> None:
    clean_environment.lcpy("gen", "-s", PROBLEM, "-o", ".")

    starter_cases, starter_problems, output = clean_environment.pytest()
    assert starter_cases > 0, output
    assert len(starter_problems) == starter_cases, output
    not_assertions = [
        problem
        for problem in starter_problems
        if not problem.removeprefix("failure: ").startswith(ASSERTION_FAILURES)
    ]
    assert not_assertions == [], output

    solution = REPO / "leetcode" / PROBLEM / "solution.py"
    shutil.copyfile(solution, clean_environment.folder / PROBLEM / "solution.py")

    solved_cases, solved_problems, output = clean_environment.pytest()
    assert solved_problems == [], output
    assert solved_cases == starter_cases
