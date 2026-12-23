import pytest

from leetcode_py import logged_test

from .helpers import assert_min_elements, run_min_elements
from .solution import Solution


class TestMinimumElementsToAddToFormAGivenSum:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, limit, goal, expected",
        [
            ([1, -1, 1], 3, -4, 2),
            ([1, -10, 9, 1], 100, 0, 1),
            ([1], 1, 1, 0),
            ([1], 1, -1, 2),
            ([2, 2, 2], 2, 6, 0),
            ([2, 2, 2], 2, 7, 1),
            ([2, 2, 2], 2, 8, 1),
            ([2, 2, 2], 2, 9, 2),
            ([-3, -3], 3, 3, 3),
            ([5], 7, -10, 3),
            ([0], 1000000, 1000000000, 1000),
            ([0], 1, -1000000000, 1000000000),
            ([1000000], 1000000, -1000000000, 1001),
            ([-8, -12, 3], 19, -101, 5),
            ([7, -2], 11, 2, 1),
            ([-2, -1, 1, 2, 0], 2, -59, 30),
            ([6, 3], 19, -137, 8),
            ([2, 15, 9, 1], 15, -56, 6),
        ],
    )
    def test_min_elements(self, nums: list[int], limit: int, goal: int, expected: int):
        result = run_min_elements(Solution, nums, limit, goal)
        assert_min_elements(result, expected)

    @pytest.mark.parametrize(
        "nums, limit, goal, expected",
        [
            ([1000000] * 100000, 1000000, -1000000000, 101000),
            ([-1] * 100000, 1, 1000000000, 1000100000),
            ([1000000, -1000000] * 50000, 1000000, 1000000000, 1000),
        ],
    )
    def test_min_elements_near_limits(self, nums: list[int], limit: int, goal: int, expected: int):
        result = run_min_elements(Solution, nums, limit, goal)
        assert_min_elements(result, expected)
