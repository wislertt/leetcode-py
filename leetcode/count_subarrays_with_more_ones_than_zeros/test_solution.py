import pytest

from leetcode_py import logged_test

from .helpers import (
    assert_subarrays_with_more_zeros_than_ones,
    run_subarrays_with_more_zeros_than_ones,
)
from .solution import Solution


class TestCountSubarraysWithMoreOnesThanZeros:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([0, 1, 1, 0, 1], 9),
            ([0], 0),
            ([1], 1),
            ([1, 1], 3),
            ([0, 0], 0),
            ([1, 0], 1),
            ([0, 1], 1),
            ([1, 1, 1, 1, 1], 15),
            ([0, 0, 0, 0], 0),
            ([1, 0, 1], 3),
            ([0, 1, 0], 1),
            ([1, 1, 0, 0], 4),
            ([0, 0, 1, 1], 4),
            ([1, 0, 1, 0, 1, 0], 6),
            ([0, 0, 0, 1, 1, 1, 1], 16),
            ([1, 1, 1, 0, 0, 0, 0], 9),
            ([0, 1, 1, 1, 1, 1, 0], 24),
            ([0, 1, 1, 1, 0, 0, 0, 1, 0, 1], 17),
            ([0, 1, 0, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0], 61),
            ([1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 1, 1, 0, 1, 0], 31),
        ],
    )
    def test_subarrays_with_more_zeros_than_ones(self, nums: list[int], expected: int):
        result = run_subarrays_with_more_zeros_than_ones(Solution, nums)
        assert_subarrays_with_more_zeros_than_ones(result, expected)

    @pytest.mark.parametrize(
        "nums, expected", [([1] * 100000, 49965), ([0] * 100000, 0), ([1, 0] * 50000, 250024993)]
    )
    def test_subarrays_with_more_zeros_than_ones_near_limits(self, nums: list[int], expected: int):
        result = run_subarrays_with_more_zeros_than_ones(Solution, nums)
        assert_subarrays_with_more_zeros_than_ones(result, expected)
