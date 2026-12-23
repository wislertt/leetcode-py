import pytest

from leetcode_py import logged_test

from .helpers import assert_min_operations_max_profit, run_min_operations_max_profit
from .solution import Solution


class TestMaximumProfitOfOperatingACentennialWheel:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "customers, boarding_cost, running_cost, expected",
        [
            ([8, 3], 5, 6, 3),
            ([10, 9, 6], 6, 4, 7),
            ([3, 4, 0, 5, 1], 1, 92, -1),
            ([0], 1, 1, -1),
            ([1], 1, 1, -1),
            ([1], 2, 1, 1),
            ([4], 1, 4, -1),
            ([5], 10, 10, 1),
            ([6], 6, 11, 2),
            ([0, 0, 0, 4], 100, 1, 4),
            ([4, 0, 0, 0, 1], 10, 9, 1),
            ([50], 100, 1, 13),
            ([2, 2, 2, 2], 5, 10, -1),
            ([4, 4, 4], 5, 6, 3),
            ([10, 10, 6, 4, 7], 3, 8, 9),
            ([7, 0, 3, 8, 9, 6, 3], 18, 3, 10),
            ([1, 5, 7, 5, 4, 2, 2, 7], 16, 24, 9),
            ([9, 12, 4], 17, 5, 7),
            ([11, 0, 11, 7, 1, 10, 12], 5, 8, 13),
        ],
    )
    def test_min_operations_max_profit(
        self, customers: list[int], boarding_cost: int, running_cost: int, expected: int
    ):
        result = run_min_operations_max_profit(Solution, customers, boarding_cost, running_cost)
        assert_min_operations_max_profit(result, expected)

    @pytest.mark.parametrize(
        "customers, boarding_cost, running_cost, expected",
        [
            ([50] * 100000, 100, 1, 1250000),
            ([50] * 100000, 1, 100, -1),
            ([0] * 99999 + [50], 100, 100, -1),
            ([4] * 100000, 100, 100, 100000),
        ],
    )
    def test_min_operations_max_profit_near_limits(
        self, customers: list[int], boarding_cost: int, running_cost: int, expected: int
    ):
        result = run_min_operations_max_profit(Solution, customers, boarding_cost, running_cost)
        assert_min_operations_max_profit(result, expected)
