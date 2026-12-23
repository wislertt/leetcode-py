import pytest

from leetcode_py import logged_test

from .helpers import assert_ways_to_split, run_ways_to_split
from .solution import Solution


class TestWaysToSplitArrayIntoThreeSubarrays:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([1, 1, 1], 1),
            ([1, 2, 2, 2, 5, 0], 3),
            ([3, 2, 1], 0),
            ([0, 0, 0], 1),
            ([0, 0, 0, 0], 3),
            ([1, 2, 3], 1),
            ([2, 1, 1], 0),
            ([1, 1, 2], 1),
            ([5, 0, 5, 0, 5], 4),
            ([0, 0, 1], 1),
            ([10000, 10000, 10000], 1),
            ([1, 2, 3, 4, 5, 6, 7, 8], 10),
            ([8, 7, 6, 5, 4, 3, 2, 1], 1),
            ([4, 1, 3, 2, 6, 0, 0, 9, 2], 9),
        ],
    )
    def test_ways_to_split(self, nums: list[int], expected: int):
        result = run_ways_to_split(Solution, nums)
        assert_ways_to_split(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([0] * 100000, 999849973),
            ([10000] * 100000, 833333333),
            ([10000] + [0] * 99999, 0),
            ([0] * 99999 + [10000], 999849973),
            (list(range(10001)) * 9, 747361712),
        ],
    )
    def test_ways_to_split_near_limits(self, nums: list[int], expected: int):
        result = run_ways_to_split(Solution, nums)
        assert_ways_to_split(result, expected)
