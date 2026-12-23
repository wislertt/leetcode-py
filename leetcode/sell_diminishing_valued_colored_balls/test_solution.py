import pytest

from leetcode_py import logged_test

from .helpers import assert_max_profit, run_max_profit
from .solution import Solution


class TestSellDiminishingValuedColoredBalls:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "inventory, orders, expected",
        [
            ([2, 5], 4, 14),
            ([3, 5], 6, 19),
            ([1], 1, 1),
            ([10], 1, 10),
            ([10], 10, 55),
            ([1, 1, 1, 1], 3, 3),
            ([5, 5, 5], 4, 19),
            ([1, 2, 3, 4, 5], 7, 24),
            ([9, 7, 5, 3, 1], 25, 95),
            ([2, 8, 4, 10, 6], 20, 110),
            ([100, 1, 1], 50, 3775),
            ([1000000000], 1000000000, 21),
            ([1000000000], 1, 1000000000),
            ([1000000000, 1000000000], 1000000000, 250000035),
            ([9, 50, 20, 39, 30, 23, 21], 66, 2037),
            ([39, 38, 13, 50, 10], 71, 2245),
            ([25, 21, 39, 30], 107, 1789),
        ],
    )
    def test_max_profit(self, inventory: list[int], orders: int, expected: int):
        result = run_max_profit(Solution, inventory, orders)
        assert_max_profit(result, expected)

    @pytest.mark.parametrize(
        "inventory, orders, expected",
        [
            ([10**9] * 10**5, 10**9, 500035049),
            ([1] * 10**5, 10**5, 100000),
            (list(range(1, 10**5 + 1)), 10**9, 759804138),
        ],
    )
    def test_max_profit_near_limits(self, inventory: list[int], orders: int, expected: int):
        result = run_max_profit(Solution, inventory, orders)
        assert_max_profit(result, expected)
