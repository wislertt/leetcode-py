import pytest

from leetcode_py import logged_test

from .helpers import assert_count_hill_valley, run_count_hill_valley
from .solution import Solution


class TestCountHillsAndValleysInAnArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([2, 4, 1, 1, 6, 5], 3),
            ([6, 6, 5, 5, 4, 1], 0),
            ([1, 2, 3], 0),
            ([1, 3, 1], 1),
            ([3, 1, 3], 1),
            ([5, 5, 5], 0),
            ([1, 1, 2], 0),
            ([1, 2, 2, 1], 1),
            ([100, 1, 1, 1, 100], 1),
            ([1, 2, 3, 4, 5], 0),
            ([5, 4, 3, 2, 1], 0),
            ([1, 100, 1, 100, 1], 3),
            ([2, 2, 1, 1, 2, 2, 3, 3, 2, 2], 2),
        ],
    )
    def test_count_hill_valley(self, nums: list[int], expected: int):
        result = run_count_hill_valley(Solution, nums)
        assert_count_hill_valley(result, expected)

    @pytest.mark.parametrize(
        "nums, expected", [([1, 100] * 50, 98), ([50] * 100, 0), (list(range(1, 101)), 0)]
    )
    def test_count_hill_valley_near_limits(self, nums: list[int], expected: int):
        result = run_count_hill_valley(Solution, nums)
        assert_count_hill_valley(result, expected)
