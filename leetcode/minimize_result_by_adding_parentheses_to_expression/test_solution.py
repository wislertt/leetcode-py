import pytest

from leetcode_py import logged_test

from .helpers import assert_minimize_result, run_minimize_result
from .solution import Solution


class TestMinimizeResultByAddingParenthesesToExpression:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "expression, expected",
        [
            ("247+38", "2(47+38)"),
            ("12+34", "1(2+3)4"),
            ("999+999", "(999+999)"),
            ("1+1", "(1+1)"),
            ("9+9", "(9+9)"),
            ("1+9999", "(1+999)9"),
            ("9999+1", "9(999+1)"),
            ("11111+1111", "1(1111+111)1"),
            ("99999999+9", "9(9999999+9)"),
            ("9+99999999", "(9+9999999)9"),
            ("99999+9999", "(99999+9999)"),
            ("123456+789", "1(23456+789)"),
            ("9+5", "(9+5)"),
            ("7885+624", "(7885+624)"),
            ("74+7", "7(4+7)"),
            ("616+97671", "(616+9767)1"),
            ("778726+534", "7(78726+534)"),
            ("7+34", "(7+3)4"),
            ("2648+4", "2(648+4)"),
        ],
    )
    def test_minimize_result(self, expression: str, expected: str):
        result = run_minimize_result(Solution, expression)
        assert_minimize_result(result, expected)
