import pytest

from leetcode_py import logged_test

from .helpers import assert_max_sum_after_operation, run_max_sum_after_operation
from .solution import Solution


class TestMaximumSubarraySumAfterOneOperation:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([2, -1, -4, -3], 17),
            ([1, -1, 1, 1, -1, -1, 1], 4),
            ([1], 1),
            ([-1], 1),
            ([0], 0),
            ([-10000], 100000000),
            ([10000], 100000000),
            ([0, 0, 0], 0),
            ([-3, -2, -1], 9),
            ([1, 2, 3, 4, 5], 35),
            ([5, -10, 5], 110),
            ([3, -1, 3], 11),
            ([-2, -2, 1, -2], 5),
            ([2, -3, -3, 8, -3, 4], 65),
            ([-5, 17, -9, 19, 19, -17, 17, 1], 389),
            ([58, 66, -36, -24, 47, 19, 9, 14, 39, -99], 9993),
        ],
    )
    def test_max_sum_after_operation(self, nums: list[int], expected: int):
        result = run_max_sum_after_operation(Solution, nums)
        assert_max_sum_after_operation(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            pytest.param([10000] * 100000, 1099990000, id="all-max"),
            pytest.param([-10000] * 100000, 100000000, id="all-min"),
        ],
    )
    def test_max_sum_after_operation_near_limits(self, nums: list[int], expected: int):
        result = run_max_sum_after_operation(Solution, nums)
        assert_max_sum_after_operation(result, expected)
