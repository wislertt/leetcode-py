import pytest

from leetcode_py import logged_test

from .helpers import assert_closest_cost, run_closest_cost
from .solution import Solution


class TestClosestDessertCost:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "base_costs, topping_costs, target, expected",
        [
            ([1, 7], [3, 4], 10, 10),
            ([2, 3], [4, 5, 100], 18, 17),
            ([3, 10], [2, 5], 9, 8),
            ([1], [1], 1, 1),
            ([10], [1], 1, 10),
            ([5], [10000], 1, 5),
            ([1], [1], 10000, 3),
            ([4], [5], 9, 9),
            ([8, 12], [100], 10, 8),
            ([3, 3, 3], [2, 2], 8, 7),
            ([2], [4], 4, 2),
            ([10000], [10000], 10000, 10000),
            ([9000, 10000], [1, 2, 3], 9500, 9012),
            ([36, 27, 9], [14, 7, 22, 20, 25], 150, 150),
            ([22, 14, 36, 30], [19, 17], 136, 108),
            ([18, 23], [14], 6, 18),
            ([29, 31, 39], [14, 6], 124, 79),
        ],
    )
    def test_closest_cost(
        self, base_costs: list[int], topping_costs: list[int], target: int, expected: int
    ):
        result = run_closest_cost(Solution, base_costs, topping_costs, target)
        assert_closest_cost(result, expected)

    @pytest.mark.parametrize(
        "base_costs, topping_costs, target, expected",
        [
            ([10000] * 10, [10000] * 10, 10000, 10000),
            (list(range(1, 11)), [10000] * 10, 10000, 10001),
            ([1] * 10, [476, 481, 487, 491, 499, 503, 509, 521, 523, 541], 10000, 10063),
        ],
    )
    def test_closest_cost_near_limits(
        self, base_costs: list[int], topping_costs: list[int], target: int, expected: int
    ):
        result = run_closest_cost(Solution, base_costs, topping_costs, target)
        assert_closest_cost(result, expected)
