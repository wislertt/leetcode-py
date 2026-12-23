import pytest

from leetcode_py import logged_test

from .helpers import assert_max_non_overlapping, run_max_non_overlapping
from .solution import Solution


class TestMaximumNumberOfNonOverlappingSubarraysWithSumEqualsTarget:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, target, expected",
        [
            ([1, 1, 1, 1, 1], 2, 2),
            ([-1, 3, 5, 1, 4, 2, -9], 6, 2),
            ([-2, 6, 6, 3, 5, 4, 1, 2, 8], 10, 3),
            ([0, 0, 0], 0, 3),
            ([5], 5, 1),
            ([5], 4, 0),
            ([-10000], 0, 0),
            ([10000, 10000, 10000], 1000000, 0),
            ([1, -1, 1, -1], 0, 2),
            ([1, 2, 3, 4, 5], 9, 1),
            ([2, 2, 2, 2], 4, 2),
            ([3, -1, -2, 3, -3], 0, 2),
            ([1, 0, 1, 1, 3, -3, -2, 2, -1, -2], 4, 1),
            ([2, 1, 3, 1, -2, 4, 0, 5, -5, -4, 2], 2, 3),
            ([-1, 4, -5, 0, -2, 4, 2, -3, -2, -1], 5, 0),
            ([-3, 0, -1, 4, 2, 4, 1, 1], 3, 1),
            ([-1, -2, -5, 0, 2, 5, 3, -5, -2, 0, -5, -5, 2, 3, -3], 5, 2),
        ],
    )
    def test_max_non_overlapping(self, nums: list[int], target: int, expected: int):
        result = run_max_non_overlapping(Solution, nums, target)
        assert_max_non_overlapping(result, expected)

    @pytest.mark.parametrize(
        "nums, target, expected",
        [
            ([0] * 100000, 0, 100000),
            ([10000, -10000] * 50000, 0, 50000),
            ([10000] * 100000, 1000000, 1000),
        ],
    )
    def test_max_non_overlapping_near_limits(self, nums: list[int], target: int, expected: int):
        result = run_max_non_overlapping(Solution, nums, target)
        assert_max_non_overlapping(result, expected)
