import pytest

from leetcode_py import logged_test

from .helpers import assert_sub_array_ranges, run_sub_array_ranges
from .solution import Solution


class TestSumOfSubarrayRanges:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([1, 2, 3], 4),
            ([1, 3, 3], 4),
            ([4, -2, -3, 4, 1], 59),
            ([5], 0),
            ([-1000000000], 0),
            ([-1000000000, 1000000000], 2000000000),
            ([7, 7, 7, 7], 0),
            ([1, 2, 3, 4, 5], 20),
            ([5, 4, 3, 2, 1], 20),
            ([2, 1, 2, 1, 2], 10),
            ([3, -1, 3, -1], 24),
            ([-5, -2, -8, -2, -5], 54),
            ([0, 10, 0], 30),
            ([-9, 13, -7, 11, 5, 2], 262),
            ([15, 15, -9, 7, -11, -10, 2, 11], 550),
            ([-1, -20, 7, -14, -16, 8, -3, -6, -4, 17], 1049),
        ],
    )
    def test_sub_array_ranges(self, nums: list[int], expected: int):
        result = run_sub_array_ranges(Solution, nums)
        assert_sub_array_ranges(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            (list(range(1000)), 166666500),
            ([1000000000, -1000000000] * 500, 999000000000000),
            ([-1000000000] * 1000, 0),
        ],
    )
    def test_sub_array_ranges_near_limits(self, nums: list[int], expected: int):
        result = run_sub_array_ranges(Solution, nums)
        assert_sub_array_ranges(result, expected)
