import pytest

from leetcode_py import logged_test

from .helpers import assert_get_maximum_consecutive, run_get_maximum_consecutive
from .solution import Solution


class TestMaximumNumberOfConsecutiveValuesYouCanMake:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "coins, expected",
        [
            ([1, 3], 2),
            ([1, 1, 1, 4], 8),
            ([1, 4, 10, 3, 1], 20),
            ([1], 2),
            ([2], 1),
            ([40000], 1),
            ([1, 1, 1, 1, 1], 6),
            ([1, 2, 4, 8, 16], 32),
            ([1, 2, 5], 4),
            ([3, 1, 2], 7),
            ([5, 4, 3], 1),
            ([1, 1, 3, 6, 13], 12),
            ([1, 1, 4, 100], 3),
            ([10, 11, 1, 2, 3, 5, 2], 35),
            ([8, 3, 11, 9, 8, 10, 7, 9, 7], 1),
            ([8, 1, 9, 2, 5, 2, 9, 3, 12, 9], 61),
            ([12, 11, 8, 6, 10], 1),
            ([9, 5, 10, 8, 11, 4], 1),
        ],
    )
    def test_get_maximum_consecutive(self, coins: list[int], expected: int):
        result = run_get_maximum_consecutive(Solution, coins)
        assert_get_maximum_consecutive(result, expected)

    @pytest.mark.parametrize(
        "coins, expected",
        [([1] * 40000, 40001), ([40000] * 40000, 1), (list(range(40000, 0, -1)), 800020001)],
    )
    def test_get_maximum_consecutive_near_limits(self, coins: list[int], expected: int):
        result = run_get_maximum_consecutive(Solution, coins)
        assert_get_maximum_consecutive(result, expected)
