import pytest
from gen_problems import render_problem_page

from leetcode_py.cli.utils.resources import get_problems_json_path
from leetcode_py.tools.generator import load_json_data


@pytest.mark.parametrize("names, has_heading", [([], False), (["two_sum"], True)])
def test_a_page_has_a_tags_heading_only_with_tags(names: list[str], has_heading: bool) -> None:
    data = load_json_data(get_problems_json_path() / "two_sum.json")

    page = render_problem_page("two_sum", data, {"grind-75": names}, "", "Two Sum", set())

    assert ("\n## Tags\n" in page) is has_heading
