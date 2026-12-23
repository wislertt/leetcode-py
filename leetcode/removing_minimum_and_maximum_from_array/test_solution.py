import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_deletions, run_minimum_deletions
from .solution import Solution


class TestRemovingMinimumAndMaximumFromArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([2, 10, 7, 5, 4, 1, 8, 6], 5),
            ([0, -4, 19, 1, 8, -2, -3, 5], 3),
            ([101], 1),
            ([1, 2], 2),
            ([2, 1], 2),
            ([-100000, 100000], 2),
            ([1, 2, 3, 4, 5], 2),
            ([5, 4, 3, 2, 1], 2),
            ([3, 1, 4, 5, 2], 4),
            ([4, 5, 1, 2, 3, 6, 7], 4),
            ([9, 3, 2, 0, 4, 5, 6, 7, 8, 1], 4),
            ([-1, -5, -3, -2, -4], 2),
            ([-13, -2, -39, -32, -3, 10, -30], 5),
            ([-31, -18, 41, 19, -12, 29, -28, -2, -34, -47, -14], 5),
            ([13, -4, -36, -7, -45, -38, -6, 10, 0, -33, -3, 43, -50, 25, -12, 2], 5),
        ],
    )
    def test_minimum_deletions(self, nums: list[int], expected: int):
        result = run_minimum_deletions(Solution, nums)
        assert_minimum_deletions(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            (list(range(-50000, 50000)), 2),
            ([*range(1, 50000), 100000, -100000, *range(50000, 99998)], 50000),
        ],
    )
    def test_minimum_deletions_near_limits(self, nums: list[int], expected: int):
        result = run_minimum_deletions(Solution, nums)
        assert_minimum_deletions(result, expected)
