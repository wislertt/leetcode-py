import pytest

from leetcode_py import logged_test

from .helpers import assert_max_depth_after_split, run_max_depth_after_split
from .solution import Solution


class TestMaximumNestingDepthOfTwoValidParenthesesStrings:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "seq, expected_depth",
        [
            ("(()())", 1),
            ("()(())()", 1),
            ("()", 1),
            ("()()", 1),
            ("(())", 1),
            ("((()))", 2),
            ("(((())))", 2),
            ("((((()))))", 3),
            ("()()()()()", 1),
            ("()(()())", 1),
            ("(()(()))", 2),
            ("((())())", 2),
            ("()((()))(())", 2),
            ("(((()))((())))", 2),
            ("((((((((()))))))))", 5),
            ("((()(((()())))))", 3),
            ("()(())(((((((()())))))))", 4),
            ("()()((((())((((()))())((()))))))", 4),
            ("()((((((())()))()()))((()((()()(((((()))))))))))", 6),
            ("(()((((((((((((((((())()()(()((())(()))(()(())))))))))))))))))))", 10),
            ("()" * 5000, 1),
            ("(" * 5000 + ")" * 5000, 2500),
            ("(" * 4999 + ")" * 4999, 2500),
            ("((()))" * 1666, 2),
        ],
    )
    def test_max_depth_after_split(self, seq: str, expected_depth: int):
        result = run_max_depth_after_split(Solution, seq)
        assert_max_depth_after_split(result, seq, expected_depth)
