import pytest

from leetcode_py import logged_test

from .helpers import assert_diet_plan_performance, run_diet_plan_performance
from .solution import Solution


class TestDietPlanPerformance:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "calories, k, lower, upper, expected",
        [
            ([1, 2, 3, 4, 5], 1, 3, 3, 0),
            ([3, 2], 2, 0, 1, 1),
            ([6, 5, 0, 0], 2, 1, 5, 0),
            ([0], 1, 0, 0, 0),
            ([0], 1, 1, 1, -1),
            ([20000], 1, 0, 19999, 1),
            ([5, 5, 5, 5], 2, 10, 10, 0),
            ([5, 5, 5, 5], 2, 11, 12, -3),
            ([5, 5, 5, 5], 2, 8, 9, 3),
            ([1, 2, 3, 4, 5, 6], 6, 21, 21, 0),
            ([1, 2, 3, 4, 5, 6], 6, 22, 30, -1),
            ([9, 7, 5, 3, 1], 3, 10, 14, 1),
            ([18, 7, 4, 20, 2, 2], 2, 16, 18, 1),
            ([6, 9, 12, 13, 9, 19, 18, 18], 2, 16, 18, 5),
            ([5, 13, 15, 14, 14, 16, 4, 10, 19, 15], 4, 32, 35, 7),
            ([6, 16, 18, 15, 6, 14, 3, 15, 16, 19, 16, 2], 2, 16, 20, 7),
        ],
    )
    def test_diet_plan_performance(
        self, calories: list[int], k: int, lower: int, upper: int, expected: int
    ):
        result = run_diet_plan_performance(Solution, calories, k, lower, upper)
        assert_diet_plan_performance(result, expected)

    @pytest.mark.parametrize(
        "calories, k, lower, upper, expected",
        [
            ([20000] * 100000, 50000, 0, 999999999, 50001),
            ([0] * 100000, 50000, 1, 1, -50001),
            ([0] * 50000 + [20000] * 50000, 50000, 20000, 999980000, 0),
            ([0, 20000] * 50000, 1, 1, 19999, 0),
            ([20000] * 100000, 100000, 0, 2000000000, 0),
        ],
    )
    def test_diet_plan_performance_near_limits(
        self, calories: list[int], k: int, lower: int, upper: int, expected: int
    ):
        result = run_diet_plan_performance(Solution, calories, k, lower, upper)
        assert_diet_plan_performance(result, expected)
