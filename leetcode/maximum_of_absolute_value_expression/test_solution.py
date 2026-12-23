import pytest

from leetcode_py import logged_test

from .helpers import assert_max_abs_val_expr, run_max_abs_val_expr
from .solution import Solution


class TestMaximumOfAbsoluteValueExpression:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr1, arr2, expected",
        [
            ([1, 2, 3, 4], [-1, 4, 5, 6], 13),
            ([1, -2, -5, 0, 10], [0, -2, -1, -7, -4], 20),
            ([0, 0], [0, 0], 1),
            ([5, 5, 5, 5, 5], [5, 5, 5, 5, 5], 4),
            ([-1000000, 1000000], [-1000000, 1000000], 4000001),
            ([-1000000, 1000000], [1000000, -1000000], 4000001),
            ([1000000, 0, -1000000], [1000000, 0, -1000000], 4000002),
            ([1, 2], [2, 1], 3),
            ([4, 3, 2, 1], [1, 2, 3, 4], 9),
            ([4, 3, 2, 1], [6, 5, 4, -1], 13),
            ([0, 100, 0, 0], [0, -100, 0, 0], 202),
            ([0, 9, -9, 0, 0, 0], [0, 9, -9, 0, 0, 0], 37),
            ([-3, 1, -3, -1, 1, 0], [-3, -3, -3, 2, -2, 0], 11),
            ([6, -4, 5, -2, -1, 0, 2], [-3, 3, 2, -9, -9, -9, 8], 24),
            ([1, 16, 4, -4, -3, 17, -19, 11], [9, -2, 1, 3, -17, -14, 9, -9], 60),
            ([15, -21, -16, 9, -35, -10, 34, 50, 22], [-22, -13, 32, -4, -7, 47, 24, -10, 19], 119),
            (
                [96, -6, -14, -86, 20, -64, 9, 92, -2, -3],
                [60, -22, 36, 78, 36, -1, -54, -47, 18, 91],
                307,
            ),
            (
                [1, -1, 1, -5, 5, 3, -4, 5, 5, 4, -5, -1],
                [-2, -1, 1, -1, -3, 2, 3, -2, -5, -2, -2, -3],
                19,
            ),
        ],
    )
    def test_max_abs_val_expr(self, arr1: list[int], arr2: list[int], expected: int):
        result = run_max_abs_val_expr(Solution, arr1, arr2)
        assert_max_abs_val_expr(result, expected)
