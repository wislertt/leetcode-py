import pytest

from leetcode_py import logged_test

from .helpers import assert_get_folder_names, run_get_folder_names
from .solution import Solution


class TestMakingFileNamesUnique:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "names, expected",
        [
            (["pes", "fifa", "gta", "pes(2019)"], ["pes", "fifa", "gta", "pes(2019)"]),
            (["gta", "gta(1)", "gta", "avalon"], ["gta", "gta(1)", "gta(2)", "avalon"]),
            (
                ["onepiece", "onepiece(1)", "onepiece(2)", "onepiece(3)", "onepiece"],
                ["onepiece", "onepiece(1)", "onepiece(2)", "onepiece(3)", "onepiece(4)"],
            ),
            (["wano", "wano", "wano", "wano"], ["wano", "wano(1)", "wano(2)", "wano(3)"]),
            (["a"], ["a"]),
            (["a", "b", "c"], ["a", "b", "c"]),
            (
                ["kaido", "kaido(1)", "kaido", "kaido(1)"],
                ["kaido", "kaido(1)", "kaido(2)", "kaido(1)(1)"],
            ),
            (["a(1)", "a", "a", "a"], ["a(1)", "a", "a(2)", "a(3)"]),
            (["a", "a", "a(1)", "a(2)"], ["a", "a(1)", "a(1)(1)", "a(2)"]),
            (["a(1)", "a(1)", "a(1)(1)", "a(1)"], ["a(1)", "a(1)(1)", "a(1)(1)(1)", "a(1)(2)"]),
            (["a(2)", "a", "a", "a", "a(2)"], ["a(2)", "a", "a(1)", "a(3)", "a(2)(1)"]),
            (["()", "()", "(1)", "()"], ["()", "()(1)", "(1)", "()(2)"]),
            (
                ["xxxxxxxxxxxxxxxxxxxx", "xxxxxxxxxxxxxxxxxxxx"],
                ["xxxxxxxxxxxxxxxxxxxx", "xxxxxxxxxxxxxxxxxxxx(1)"],
            ),
            (
                ["b(1)", "b(1)", "a(1)", "a", "b", "a"],
                ["b(1)", "b(1)(1)", "a(1)", "a", "b", "a(2)"],
            ),
            (
                ["b", "a(2)", "b", "b(1)", "b", "a(1)"],
                ["b", "a(2)", "b(1)", "b(1)(1)", "b(2)", "a(1)"],
            ),
            (
                ["a(1)", "b(1)", "a", "a(1)", "b(1)", "b(1)", "b", "a(2)"],
                ["a(1)", "b(1)", "a", "a(1)(1)", "b(1)(1)", "b(1)(2)", "b", "a(2)"],
            ),
        ],
    )
    def test_get_folder_names(self, names: list[str], expected: list[str]):
        result = run_get_folder_names(Solution, names)
        assert_get_folder_names(result, expected)

    @pytest.mark.parametrize(
        "names, expected",
        [
            (["a"] * 50000, ["a"] + [f"a({k})" for k in range(1, 50000)]),
            ([f"f{i}" for i in range(50000)], [f"f{i}" for i in range(50000)]),
        ],
    )
    def test_get_folder_names_near_limits(self, names: list[str], expected: list[str]):
        result = run_get_folder_names(Solution, names)
        assert_get_folder_names(result, expected)
