import json
from pathlib import Path

import check_descriptions
import pytest
from gen_problems import mdx_escape, validate_mdx


@pytest.mark.parametrize(
    "text",
    [
        "at most 10<sup>4</sup> calls",
        "the pair <code>[x<sub>i</sub>, y<sub>i</sub>]</code>",
        "the result is [<u>1</u>,2]",
    ],
)
def test_a_page_keeps_the_tags_that_markdown_has_no_form_for(text: str) -> None:
    page = mdx_escape(text)

    assert page == text
    validate_mdx(page)


@pytest.mark.parametrize(
    "text, expected",
    [
        ("1 <= n <= 10<sup>4</sup>", "1 &lt;= n &lt;= 10<sup>4</sup>"),
        ("<p>a {b}</p>", "&lt;p>a &#123;b&#125;&lt;/p>"),
        ('<sup class="x">2</sup>', '&lt;sup class="x">2</sup>'),
        ("`List<int>` and `<sup>`", "`List<int>` and `<sup>`"),
    ],
)
def test_a_page_escapes_what_mdx_would_read_as_jsx(text: str, expected: str) -> None:
    assert mdx_escape(text) == expected


@pytest.mark.parametrize(
    "text",
    [
        "1 <= n <= 10<sup>4</sup>",
        "- <code>0 <= a<sub>i</sub> < n</code>\n- `a < b`",
        "if i<j, and k>l, or a < b",
        "`Iterator<int> nums` and `List<String> input(char c)`",
        "`a<b && c>d` and `int &x;`",
        "```\npublic List<Node> neighbors;\n```",
        "`%<key>%` and `<TAG_NAME>`",
        "[<u>1</u>,2]",
        "Tom&#39;s 1 &lt;= n",
    ],
)
def test_text_that_shows_as_written_passes(text: str) -> None:
    assert check_descriptions.find_errors(text) == []


@pytest.mark.parametrize(
    "text, found",
    [
        ("<p>Given <strong>n</strong></p>", ["<p>", "<strong>", "</strong>", "</p>"]),
        ('<img alt="" src="https://x.com/a.png" />', ['<img alt="" src="https://x.com/a.png" />']),
        ("a List<int> outside code", ["<int>"]),
        ("the end.</p>", ["</p>"]),
        ("`x<sub>i</sub>`", ["<sub>", "</sub>"]),
        ("```\nAA<u>A</u>B\n```", ["<u>", "</u>"]),
        ("`1 &lt;= n`", ["&lt;"]),
        ("10<sup>4", ["<sup>"]),
        ("10</sup>", ["</sup>"]),
        ("<u>a<sub>b</u></sub>", ["</u>", "<u>"]),
        ("- <u>a\n- b</u>", ["<u>", "</u>"]),
        ("<code>nums</code>", ["<code>nums</code>"]),
    ],
)
def test_text_that_shows_a_literal_tag_or_entity_is_refused(text: str, found: list[str]) -> None:
    errors = check_descriptions.find_errors(text)

    assert [error.split(": ")[0] for error in errors] == found


def test_a_problem_about_markup_may_show_tags_in_code() -> None:
    assert check_descriptions.find_errors("`<b>` and `&lt;`", literal_markup=True) == []
    assert check_descriptions.find_errors("<b>x</b>", literal_markup=True) != []


def test_the_check_names_the_problem_and_the_field(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    data = {
        "problem_name": "two_sum",
        "readme_description": "ok",
        "_readme_examples": {"list": [{"content": "ok"}, {"content": "<p>bad"}]},
        "readme_constraints": "ok",
    }
    (tmp_path / "two_sum.json").write_text(json.dumps(data))
    monkeypatch.setattr(check_descriptions, "PROBLEMS_DIR", tmp_path)

    with pytest.raises(SystemExit) as exit_info:
        check_descriptions.main([])

    assert exit_info.value.code == 1
    assert "two_sum: example 2: <p>: " in capsys.readouterr().out
