import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from leetcode_py.tools import check_test_cases

LCPY = shutil.which("lcpy", path=str(Path(sys.executable).parent)) or "lcpy"
SYSTEM_ENCODING = {"PYTHONUTF8": "0", "PYTHONCOERCECLOCALE": "0", "LC_ALL": "C"}
CALLER_SETTINGS = {"FORCE_COLOR", "PYTHONIOENCODING", "PYTHONUTF8"}
CP1252_OUTPUT = {"PYTHONIOENCODING": "cp1252"}


def run(command: list[str], settings: dict[str, str]) -> subprocess.CompletedProcess[str]:
    env = {k: v for k, v in os.environ.items() if k not in CALLER_SETTINGS}
    return subprocess.run(
        command,
        env={**env, "COLUMNS": "300", **settings},
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )


def test_list_reads_every_problem() -> None:
    result = run([LCPY, "list"], SYSTEM_ENCODING)

    assert result.returncode == 0, result.stderr
    row = next(line for line in result.stdout.splitlines() if "| 169 " in line)
    assert "Majority Element" in row
    assert "Easy" in row


@pytest.mark.parametrize(
    ("settings", "selection"),
    [
        (SYSTEM_ENCODING, ["-n", "169", "-d", "Easy"]),
        (CP1252_OUTPUT, ["-s", "majority_element"]),
    ],
    ids=["system-encoding", "cp1252-output"],
)
def test_gen_writes_utf8(settings: dict[str, str], selection: list[str], tmp_path: Path) -> None:
    result = run([LCPY, "gen", *selection, "-o", str(tmp_path)], settings)

    assert result.returncode == 0, result.stderr
    assert "1 successful, 0 failed" in result.stdout
    folder = tmp_path / "majority_element"
    assert "⌊n / 2⌋" in (folder / "README.md").read_text(encoding="utf-8")
    for file in folder.iterdir():
        file.read_bytes().decode("utf-8")


@pytest.mark.parametrize(
    "settings", [SYSTEM_ENCODING, CP1252_OUTPUT], ids=["system-encoding", "cp1252-output"]
)
def test_check_test_cases_reads_every_problem(settings: dict[str, str]) -> None:
    result = run([sys.executable, check_test_cases.__file__, "--threshold", "0"], settings)

    assert result.returncode == 0, result.stdout + result.stderr
    assert "0 test cases (0 total)" in result.stdout


def test_a_script_prints_to_cp1252_output() -> None:
    result = run([sys.executable, "scripts/sort_tags.py"], CP1252_OUTPUT)

    assert result.returncode == 0, result.stderr
    assert "? All problem lists are sorted!" in result.stdout
