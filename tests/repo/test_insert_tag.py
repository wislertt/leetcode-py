import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "problem_creation" / "insert_tag.py"
TAGS_PATH = "src/leetcode_py/cli/resources/leetcode/json/tags.json5"


def test_a_second_insert_leaves_the_tag_unchanged(tmp_path: Path) -> None:
    tags = tmp_path / TAGS_PATH
    tags.parent.mkdir(parents=True)
    tags.write_text(
        '{\n    demo: [\n        "add_binary",\n        "word_break",\n    ],\n}\n',
        encoding="utf-8",
    )
    command = [sys.executable, str(SCRIPT), "demo", "two_sum"]

    subprocess.run(command, cwd=tmp_path, check=True)
    first = tags.read_text(encoding="utf-8")
    subprocess.run(command, cwd=tmp_path, check=True)

    assert first.count('"two_sum"') == 1
    assert tags.read_text(encoding="utf-8") == first


@pytest.mark.parametrize("last", ['"word_break",', '"word_break"'])
def test_a_name_that_sorts_last_goes_into_a_tag_with_a_hyphen(tmp_path: Path, last: str) -> None:
    tags = tmp_path / TAGS_PATH
    tags.parent.mkdir(parents=True)
    tags.write_text(
        f'{{\n    "demo-75": [\n        "add_binary",\n        {last}\n    ],\n}}\n',
        encoding="utf-8",
    )

    subprocess.run([sys.executable, str(SCRIPT), "demo-75", "zigzag"], cwd=tmp_path, check=True)

    assert tags.read_text(encoding="utf-8") == (
        '{\n    "demo-75": [\n        "add_binary",\n        "word_break",\n'
        '        "zigzag",\n    ],\n}\n'
    )
