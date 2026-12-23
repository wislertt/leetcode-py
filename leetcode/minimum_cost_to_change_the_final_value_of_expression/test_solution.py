import pytest

from leetcode_py import logged_test

from .helpers import assert_min_operations_to_flip, run_min_operations_to_flip
from .solution import Solution


class TestMinimumCostToChangeTheFinalValueOfExpression:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "expression, expected",
        [
            ("1&(0|1)", 1),
            ("(0&0)&(0&0&0)", 3),
            ("(0|(1|0&1))", 1),
            ("1", 1),
            ("0", 1),
            ("(((1))|(0))", 1),
            ("1|(0&(1))", 1),
            ("1|1|(0&0)&1", 1),
            ("1&1", 1),
            ("0|0", 1),
            ("1|1", 2),
            ("0&0", 2),
            ("1&0", 1),
            ("1|0&0", 1),
            ("(1|1)&(1|1)", 2),
            ("(0&0)|(0&0)", 2),
            ("1|1|1|1", 2),
            ("0&0&0&0", 2),
            ("0&1&(1&((1)|0))", 1),
            ("(1&(0&1&(0&0)))&0", 2),
            ("1|((1&0))|(1&(1|(0|0)))", 2),
            ("(1|0)&(0|0)|(1&(0|1&0))", 1),
        ],
    )
    def test_min_operations_to_flip(self, expression: str, expected: int):
        result = run_min_operations_to_flip(Solution, expression)
        assert_min_operations_to_flip(result, expected)

    @pytest.mark.parametrize(
        "expression, expected",
        [
            pytest.param("1" + "|1" * 49999, 2, id="or-ones"),
            pytest.param("0" + "&0" * 49999, 2, id="and-zeros"),
            pytest.param("(" * 49999 + "1" + ")" * 49999, 1, id="deep-parentheses"),
            pytest.param("(0&0)" + "&(0&0)" * 16000, 3, id="zero-groups"),
            pytest.param("1|(" * 24999 + "1" + ")" * 24999, 2, id="right-nested-or"),
        ],
    )
    def test_min_operations_to_flip_near_limits(self, expression: str, expected: int):
        result = run_min_operations_to_flip(Solution, expression)
        assert_min_operations_to_flip(result, expected)
