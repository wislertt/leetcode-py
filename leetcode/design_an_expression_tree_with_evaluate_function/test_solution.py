import pytest

from leetcode_py import logged_test

from .helpers import assert_build_tree, run_build_tree
from .solution import TreeBuilder


class TestDesignAnExpressionTreeWithEvaluateFunction:
    @logged_test
    @pytest.mark.parametrize(
        "postfix, expected",
        [
            (["3", "4", "+", "2", "*", "7", "/"], 2),
            (["4", "5", "2", "7", "+", "-", "*"], -16),
            (["4", "5", "7", "2", "+", "-", "*"], -16),
            (["7"], 7),
            (["0"], 0),
            (["100000"], 100000),
            (["2", "3", "-"], -1),
            (["8", "3", "-", "2", "-"], 3),
            (["8", "3", "2", "-", "-"], 7),
            (["7", "2", "/"], 3),
            (["8", "4", "/", "2", "/"], 1),
            (["8", "4", "2", "/", "/"], 4),
            (["0", "5", "3", "-", "/"], 0),
            (["0", "6", "-", "3", "/"], -2),
            (["9", "0", "8", "-", "4", "/", "*"], -18),
            (["10000", "100000", "*"], 1000000000),
            (["0", "10000", "100000", "*", "-"], -1000000000),
            (["5", "1", "2", "+", "4", "*", "+", "3", "-"], 14),
            (["12", "34", "+", "56", "7", "/", "*", "89", "-"], 279),
            (["1", "2", "+", "3", "4", "+", "*", "5", "6", "+", "-"], 10),
        ],
    )
    def test_build_tree(self, postfix: list[str], expected: int):
        result = run_build_tree(TreeBuilder, postfix)
        assert_build_tree(result, expected)

    @pytest.mark.parametrize(
        "postfix, expected",
        [
            (["1"] + ["1", "+"] * 49, 50),
            (["1"] * 50 + ["+"] * 49, 50),
            (["100000"] + ["1", "*"] * 49, 100000),
            (["2"] * 50 + ["-"] * 49, 0),
        ],
    )
    def test_build_tree_near_limits(self, postfix: list[str], expected: int):
        result = run_build_tree(TreeBuilder, postfix)
        assert_build_tree(result, expected)
