import pytest

from leetcode_py import logged_test

from .helpers import assert_maximum_difference, run_maximum_difference
from .solution import Solution


class TestMaximumDifferenceBetweenIncreasingElements:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([7, 1, 5, 4], 4),
            ([9, 4, 3, 2], -1),
            ([1, 5, 2, 10], 9),
            ([1, 2], 1),
            ([2, 1], -1),
            ([5, 5], -1),
            ([3, 3, 3, 3], -1),
            ([1, 1000000000], 999999999),
            ([1000000000, 1], -1),
            ([1, 2, 3, 4, 5], 4),
            ([2, 10, 1, 3], 8),
            ([8, 9, 1, 7], 6),
            ([4, 3, 2, 1, 2], 1),
            ([10, 1, 2, 1, 9, 3], 8),
            ([999, 1, 1000, 2], 999),
            ([71, 33, 88, 91, 11, 38, 17, 10, 63], 58),
            ([13, 39, 18, 20, 42, 27, 45, 27, 31], 32),
            ([64, 58, 91, 41], 33),
            ([94, 81, 72], -1),
            ([35, 78, 99, 85, 5], 64),
        ],
    )
    def test_maximum_difference(self, nums: list[int], expected: int):
        result = run_maximum_difference(Solution, nums)
        assert_maximum_difference(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            (list(range(1, 1001)), 999),
            (list(range(1000, 0, -1)), -1),
            ([1] * 999 + [1000000000], 999999999),
        ],
    )
    def test_maximum_difference_near_limits(self, nums: list[int], expected: int):
        result = run_maximum_difference(Solution, nums)
        assert_maximum_difference(result, expected)
