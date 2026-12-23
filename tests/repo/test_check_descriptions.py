import json
from pathlib import Path

import check_descriptions
import pytest
from gen_problems import mdx_escape, validate_mdx


def found_in(text: str) -> list[str]:
    return [error.split(": ")[0] for error in check_descriptions.find_errors(text)]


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
        "`a<b and c>d` and `while x<y or done>0`",
        "`List<byte>`, `List<short>`, `list<str>`, `Array<number>` and `List<integer>`",
        "`List<?> a`, `vector<string> b` and `Map<String, List<Integer>> c`",
        "<u>**Email address:**</u> *the* <code>i<sup>th</sup></code> *item*",
        "<code>snake_case * a<sub>i</sub></code>",
        "**[a<sub>i</sub>](https://x.com/a_b)** and <u>[b](https://x.com)</u>",
        "| a | b |\n|---|---|\n| 2<sup>1</sup> | `x < y` |",
        "- <code>|a<sub>1</sub>| + |a<sub>2</sub>|</code>",
        "- item\n\n    ```\n    a < b\n    ```",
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
    assert found_in(text) == found


@pytest.mark.parametrize(
    "text, found",
    [
        ("| <sup> | </sup> |", ["<sup>", "</sup>"]),
        ("a | b\n--- | ---\n<sup> | </sup>", ["<sup>", "</sup>"]),
        ("a | b\n--- | ---\n`x|<b>` | c", ["<b>", "`", "`"]),
        ("# a <sup>\nfoo</sup>", ["<sup>", "</sup>"]),
        ("**a<sup>** b</sup>", ["<sup>"]),
        ("_a<sup>b_ c</sup>", ["<sup>"]),
        ("*a <u>b*c*</u>", ["<u>"]),
        ("[<sup>](u) x</sup>", ["<sup>", "</sup>"]),
        ("<sup>[x</sup>](u)", ["</sup>", "<sup>"]),
        ("[x](https://x.com/<sup>a) b</sup>", ["<sup>", "</sup>"]),
        ("<sup>`x`_c</sup>_", ["<sup>"]),
        ("+*<u>*\\**</u>", ["<u>"]),
        ("<sup>x\n```\ny\n```\n</sup>", ["<sup>", "</sup>"]),
    ],
)
def test_a_tag_pair_that_leaves_its_line_cell_emphasis_or_link_is_refused(
    text: str, found: list[str]
) -> None:
    assert found_in(text) == found


@pytest.mark.parametrize(
    "text, found",
    [
        ('`<font face="monospace">n</font>`', ['<font face="monospace">', "</font>"]),
        ("```\n<var>n</var>\n```", ["<var>", "</var>"]),
        ("`<P>x</P>`", ["<P>", "</P>"]),
        ("a <!-- c --> b", ["<!-- c -->"]),
        ("`a <!-- c -->`", ["<!-- c -->"]),
        ("a &amp;lt; b", ["&lt;"]),
        ("``1 &lt;= n``", ["``", "``"]),
        ("~~~\n1 &lt;= n\n~~~", ["~~~", "~~~"]),
        ("see <https://x.com>", ["<https://x.com>"]),
        ("a \\< b and \\{c\\}", ["\\<", "\\{", "\\}"]),
        ("1 \\&lt;= n", ["\\&"]),
        ("see https://x.com/{id}", ["https://x.com/{"]),
        ("https://x.com/?a&amp;b", ["https://x.com/?a&amp;"]),
        ("```\n" + "\n" * 60 + "never closed", ["```"]),
        ("\\`<b>x\\`", ["<b>", "\\`", "\\`"]),
    ],
)
def test_code_and_prose_outside_the_accepted_forms_are_refused(text: str, found: list[str]) -> None:
    assert found_in(text) == found


def test_an_unknown_type_name_is_left_to_the_writer_not_to_the_script() -> None:
    [error] = check_descriptions.find_errors("`List<decimal>`")

    assert "reword it or name it in your report" in error


@pytest.mark.parametrize("text", ["| a | b |\n|---|---|\n| `x|y` | c |", "a `b\nc` d"])
def test_a_split_code_span_is_told_how_to_stay_whole(text: str) -> None:
    error = check_descriptions.find_errors(text)[0]

    assert "on one line" in error
    assert "in a table, write | inside code as \\|" in error


@pytest.mark.parametrize("word", ["import", "export"])
def test_a_line_that_mdx_would_run_as_javascript_is_refused(word: str) -> None:
    assert found_in(f"{word} the list") == [word]
    assert found_in(f"You {word} the list") == []


def test_a_problem_about_markup_may_show_tags_in_code() -> None:
    assert check_descriptions.find_errors("`<b>` and `&lt;`", about_markup=True) == []
    assert check_descriptions.find_errors("<b>x</b>", about_markup=True) != []


def test_the_check_names_the_problem_and_the_field(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    data = {
        "problem_name": "two_sum",
        "readme_description": "ok",
        "_readme_examples": {"list": [{"content": "ok"}, {"content": "<p>bad"}]},
        "readme_constraints": "ok",
    }
    (tmp_path / "two_sum.json").write_text(json.dumps(data), encoding="utf-8")
    monkeypatch.setattr(check_descriptions, "PROBLEMS_DIR", tmp_path)

    with pytest.raises(SystemExit) as exit_info:
        check_descriptions.main([])

    assert exit_info.value.code == 1
    assert "two_sum: example 2: <p>: " in capsys.readouterr().out
