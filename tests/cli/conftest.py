import pytest


@pytest.fixture
def easy_only_tag(tmp_path_factory, monkeypatch) -> str:
    tags = tmp_path_factory.mktemp("tags") / "tags.json5"
    tags.write_text('{"easy-only": ["two_sum"]}', encoding="utf-8")
    monkeypatch.setattr("leetcode_py.cli.utils.problem_finder.get_tags_path", lambda: tags)
    return "easy-only"
