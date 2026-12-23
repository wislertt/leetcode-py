import pytest

from leetcode_py import logged_test

from .helpers import assert_remove_outer_parentheses, run_remove_outer_parentheses
from .solution import Solution


class TestRemoveOutermostParentheses:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("(()())(())", "()()()"),
            ("(()())(())(()(()))", "()()()()(())"),
            ("()()", ""),
            ("()", ""),
            ("(())", "()"),
            ("((()))", "(())"),
            ("()(())", "()"),
            ("(())()", "()"),
            ("(()(()))", "()(())"),
            ("()()()()()", ""),
            ("(((((())))))", "((((()))))"),
            ("(()()()())", "()()()()"),
            ("((())())(()(()))", "(())()()(())"),
            ("()()()()()()((((()))(())))", "(((()))(()))"),
            ("(((((((())))))(()((()())))))", "((((((())))))(()((()()))))"),
            ("((((()((((()(())))))))))", "(((()((((()(()))))))))"),
            ("()((()(())))", "(()(()))"),
            ("(())()((())(((()))))", "()(())(((())))"),
        ],
    )
    def test_remove_outer_parentheses(self, s: str, expected: str):
        result = run_remove_outer_parentheses(Solution, s)
        assert_remove_outer_parentheses(result, expected)
