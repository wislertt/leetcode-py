import pytest

from leetcode_py import logged_test

from .helpers import assert_min_insertions, run_min_insertions
from .solution import Solution


class TestMinimumInsertionsToBalanceAParenthesesString:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("(()))", 1),
            ("())", 0),
            ("))())(", 3),
            ("(", 2),
            (")", 2),
            ("()", 1),
            ("))", 1),
            ("((", 4),
            (")))", 3),
            ("()()", 2),
            ("(()))(()))()())))", 4),
            ("(((())))))))", 0),
            ("())())())", 0),
            ("))((", 5),
            (")()()(", 6),
            ("()))", 2),
        ],
    )
    def test_min_insertions(self, s: str, expected: int):
        result = run_min_insertions(Solution, s)
        assert_min_insertions(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("(" * 100000, 200000, id="all-open"),
            pytest.param(")" * 100000, 50000, id="all-close"),
            pytest.param("())" * 33333, 0, id="balanced-flat"),
            pytest.param("(" * 33333 + "))" * 33333, 0, id="balanced-nested"),
            pytest.param("()" * 50000, 50000, id="alternating"),
        ],
    )
    def test_min_insertions_near_limits(self, s: str, expected: int):
        result = run_min_insertions(Solution, s)
        assert_min_insertions(result, expected)
