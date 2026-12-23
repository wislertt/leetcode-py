import pytest

from leetcode_py import logged_test

from .helpers import assert_min_start_value, run_min_start_value
from .solution import Solution


class TestMinimumValueToGetPositiveStepByStepSum:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([-3, 2, -3, 4, 2], 5),
            ([1, 2], 1),
            ([1, -2, -3], 5),
            ([1], 1),
            ([-1], 2),
            ([0], 1),
            ([100], 1),
            ([-100], 101),
            ([2, 3, 5, -5, -1], 1),
            ([-5, -2, 4, 4, -2], 8),
            ([5, -5, 5, -5], 1),
            ([-1, -1, -1], 4),
            ([4, 5, -7, 10], 1),
            ([4, -7, 0, -6, -1, -6, 2], 17),
            ([10, 8, 7, 0, 6, 4, -1, -9, 8, -5], 1),
        ],
    )
    def test_min_start_value(self, nums: list[int], expected: int):
        result = run_min_start_value(Solution, nums)
        assert_min_start_value(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([-100] * 100, 10001),
            ([100] * 100, 1),
            ([0] * 100, 1),
            ([100] * 50 + [-100] * 50, 1),
            ([-100] * 50 + [100] * 50, 5001),
        ],
    )
    def test_min_start_value_near_limits(self, nums: list[int], expected: int):
        result = run_min_start_value(Solution, nums)
        assert_min_start_value(result, expected)
