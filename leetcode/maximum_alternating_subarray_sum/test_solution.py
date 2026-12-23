import pytest

from leetcode_py import logged_test

from .helpers import assert_maximum_alternating_subarray_sum, run_maximum_alternating_subarray_sum
from .solution import Solution


class TestMaximumAlternatingSubarraySum:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([3, -1, 1, 2], 5),
            ([2, 2, 2, 2, 2], 2),
            ([1], 1),
            ([0], 0),
            ([-5], -5),
            ([-3, -2, -1], -1),
            ([1, 2, 3, 4, 5], 5),
            ([5, 4, 3, 2, 1], 5),
            ([1, -2, 3, -4, 5], 15),
            ([-1, 2, -3, 4, -5], 14),
            ([4, 5], 5),
            ([-100000, 100000], 100000),
            ([100000, -100000, 100000], 300000),
            ([0, 0, 0, 0], 0),
            ([2, -1, -1, 2, -1], 3),
            ([-10, -4, 3, -4, 12, 0], 19),
            ([20, 16, 4, -9, -17, 12, -1, -9, -12], 36),
            ([-20, 6, 2, -15, 20, -12, -9, 16, 6, 11, 14, -2], 49),
        ],
    )
    def test_maximum_alternating_subarray_sum(self, nums: list[int], expected: int):
        result = run_maximum_alternating_subarray_sum(Solution, nums)
        assert_maximum_alternating_subarray_sum(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([100000] * 100000, 100000),
            ([-100000] * 100000, 0),
            ([100000, -100000] * 50000, 10000000000),
            ([-100000, 100000] * 50000, 9999900000),
            ([(i * 7919) % 200001 - 100000 for i in range(100000)], 2493848),
        ],
    )
    def test_maximum_alternating_subarray_sum_near_limits(self, nums: list[int], expected: int):
        result = run_maximum_alternating_subarray_sum(Solution, nums)
        assert_maximum_alternating_subarray_sum(result, expected)
