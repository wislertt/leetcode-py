import pytest

from leetcode_py import logged_test

from .helpers import assert_fixed_point, run_fixed_point
from .solution import Solution


class TestFixedPoint:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, expected",
        [
            ([-10, -5, 0, 3, 7], 3),
            ([0, 2, 5, 8, 17], 0),
            ([-10, -5, 3, 4, 7, 9], -1),
            ([0], 0),
            ([1], -1),
            ([-1], -1),
            ([0, 1], 0),
            ([-1, 1], 1),
            ([-2, 0], -1),
            ([0, 1, 2, 3, 4, 5], 0),
            ([-3, 1, 2, 3, 4, 9], 1),
            ([-5, -4, -3, -2, -1, 5], 5),
            ([-7, -6, -5, -4, -3, -2, -1], -1),
            ([1, 2, 3, 4, 5, 6], -1),
            ([-1000000000, 0, 2, 1000000000], 2),
            ([-1000000000, 1000000000], -1),
            ([-4, -2, 0, 1, 4, 5, 6, 20], 4),
            ([-8, -7, -5, -3, -2, 2, 6, 8, 10], 6),
            ([-11, -8, -7, -6, -4, -2, 0, 6, 10, 11, 16, 17], -1),
            ([-13, -10, -6, -4, 3, 6, 8, 12, 13, 14, 19, 20, 22, 23, 26], -1),
        ],
    )
    def test_fixed_point(self, arr: list[int], expected: int):
        result = run_fixed_point(Solution, arr)
        assert_fixed_point(result, expected)
