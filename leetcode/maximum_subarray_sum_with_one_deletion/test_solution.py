import pytest

from leetcode_py import logged_test

from .helpers import assert_maximum_sum, run_maximum_sum
from .solution import Solution


class TestMaximumSubarraySumWithOneDeletion:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, expected",
        [
            ([1, -2, 0, 3], 4),
            ([1, -2, -2, 3], 3),
            ([-1, -1, -1, -1], -1),
            ([5], 5),
            ([-5], -5),
            ([0], 0),
            ([-3, 4], 4),
            ([4, -3], 4),
            ([-10000, 10000], 10000),
            ([-2, -1], -1),
            ([1, 2, 3, 4, 5], 15),
            ([5, -1, 5, -1, 5], 14),
            ([8, -1, 6, -7, -4, 5, -4, 7, -6], 17),
            ([2, 1, -2, -5, -2], 3),
            ([-7, 6, 1, 2, 1, 4, -1], 14),
            ([10, -20, 10, -5, 10], 25),
            ([0, -1, 0, -1, 0], 0),
            ([3, -100, 4, -100, 5], 9),
            ([-4, -15, -11, -6, -2, -13, 10, -3], 10),
            ([-12, 10, -6, -13, -15, -3, 14, 9, -10, 3, 1], 27),
            ([8, 5, -14, -1, 0, 5, 14, -2, 4, -9, 8, 5, -11, -5], 37),
        ],
    )
    def test_maximum_sum(self, arr: list[int], expected: int):
        result = run_maximum_sum(Solution, arr)
        assert_maximum_sum(result, expected)

    @pytest.mark.parametrize(
        "arr, expected",
        [
            ([10000] * 100000, 1000000000),
            ([-10000] * 100000, -10000),
            ([10000] * 50000 + [-10000] + [10000] * 49999, 999990000),
            ([3, -2] * 50000, 50004),
        ],
    )
    def test_maximum_sum_near_limits(self, arr: list[int], expected: int):
        result = run_maximum_sum(Solution, arr)
        assert_maximum_sum(result, expected)
