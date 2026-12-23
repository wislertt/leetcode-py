import json

import pytest

from leetcode_py.cli.utils.resources import get_problems_json_path


@pytest.mark.parametrize(
    "path", sorted(get_problems_json_path().glob("*.json")), ids=lambda p: p.stem
)
def test_every_problem_json_has_tags(path) -> None:
    assert isinstance(json.loads(path.read_text(encoding="utf-8"))["_tags"]["list"], list)
