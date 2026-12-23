import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_cost, run_minimum_cost
from .solution import Solution


class TestMinimumCostOfBuyingCandiesWithDiscount:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "cost, expected",
        [
            ([1, 2, 3], 5),
            ([6, 5, 7, 9, 2, 2], 23),
            ([5, 5], 10),
            ([1], 1),
            ([100], 100),
            ([1, 100], 101),
            ([3, 3, 3], 6),
            ([1, 2, 3, 4], 8),
            ([10, 1, 1], 11),
            ([1, 2, 3, 4, 5, 6], 16),
            ([9, 8, 7, 6, 5, 4, 3], 31),
            ([4, 4, 4, 4, 4, 4, 4], 20),
            ([100, 1, 100, 1, 100, 1], 202),
            ([2, 9, 4, 9, 1, 7, 3, 8], 32),
        ],
    )
    def test_minimum_cost(self, cost: list[int], expected: int):
        result = run_minimum_cost(Solution, cost)
        assert_minimum_cost(result, expected)

    @pytest.mark.parametrize(
        "cost, expected", [([100] * 100, 6700), ([1] * 100, 67), (list(range(1, 101)), 3400)]
    )
    def test_minimum_cost_near_limits(self, cost: list[int], expected: int):
        result = run_minimum_cost(Solution, cost)
        assert_minimum_cost(result, expected)
