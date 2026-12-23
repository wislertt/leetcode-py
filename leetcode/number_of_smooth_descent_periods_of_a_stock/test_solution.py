import pytest

from leetcode_py import logged_test

from .helpers import assert_get_descent_periods, run_get_descent_periods
from .solution import Solution


class TestNumberOfSmoothDescentPeriodsOfAStock:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "prices, expected",
        [
            ([3, 2, 1, 4], 7),
            ([8, 6, 7, 7], 4),
            ([1], 1),
            ([100000], 1),
            ([2, 1], 3),
            ([1, 2], 2),
            ([5, 5, 5, 5], 4),
            ([1, 2, 3, 4, 5], 5),
            ([5, 4, 3, 2, 1], 15),
            ([10, 8, 6, 4], 4),
            ([5, 4, 3, 5, 4, 3, 2], 16),
            ([100000, 99999, 99998, 1, 100000], 8),
            ([12, 11, 10, 9, 8, 7, 6, 5, 4, 3], 55),
            ([1, 2, 4, 4, 2, 4, 2, 1], 9),
            ([1, 3, 3, 1, 2, 4, 1, 4, 4, 3, 2, 1], 18),
            ([1, 3, 4, 2, 4, 1, 3, 4, 3, 4, 2, 4, 3, 3, 2, 1], 21),
        ],
    )
    def test_get_descent_periods(self, prices: list[int], expected: int):
        result = run_get_descent_periods(Solution, prices)
        assert_get_descent_periods(result, expected)

    @pytest.mark.parametrize(
        "prices, expected",
        [
            (list(range(100000, 0, -1)), 5000050000),
            ([100000] * 100000, 100000),
            ([2, 1] * 50000, 150000),
        ],
    )
    def test_get_descent_periods_near_limits(self, prices: list[int], expected: int):
        result = run_get_descent_periods(Solution, prices)
        assert_get_descent_periods(result, expected)
