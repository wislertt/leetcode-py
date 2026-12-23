import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_refill, run_minimum_refill
from .solution import Solution


class TestWateringPlantsII:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "plants, capacity_a, capacity_b, expected",
        [
            ([2, 2, 3, 3], 5, 5, 1),
            ([2, 2, 3, 3], 3, 4, 2),
            ([5], 10, 8, 0),
            ([5], 5, 5, 0),
            ([1], 1, 1, 0),
            ([1, 1], 1, 1, 0),
            ([1, 1, 1], 1, 1, 1),
            ([3, 3, 3], 6, 5, 0),
            ([3, 3, 3], 5, 6, 0),
            ([3, 3, 3], 5, 5, 1),
            ([1, 2, 4, 4, 5], 6, 5, 2),
            ([2, 2, 5, 2, 2], 5, 5, 1),
            ([1, 2, 3, 4, 5, 6], 6, 6, 2),
            ([6, 5, 4, 3, 2, 1], 6, 6, 2),
            ([7, 7, 7, 7, 7, 7, 7], 7, 7, 5),
            ([1000000, 1000000], 1000000000, 1000000000, 0),
            ([7, 1, 7, 8, 2, 2], 15, 8, 1),
            ([1, 5, 7, 9, 6], 15, 13, 1),
            ([1, 4, 1, 7, 8], 8, 8, 1),
            ([8, 6, 2, 5], 8, 13, 1),
        ],
    )
    def test_minimum_refill(
        self, plants: list[int], capacity_a: int, capacity_b: int, expected: int
    ):
        result = run_minimum_refill(Solution, plants, capacity_a, capacity_b)
        assert_minimum_refill(result, expected)

    @pytest.mark.parametrize(
        "plants, capacity_a, capacity_b, expected",
        [
            ([1] * 100000, 1, 1, 99998),
            ([10**6] * 99999, 10**6, 10**6, 99997),
            ([10**6] * 100000, 10**9, 10**9, 98),
        ],
    )
    def test_minimum_refill_near_limits(
        self, plants: list[int], capacity_a: int, capacity_b: int, expected: int
    ):
        result = run_minimum_refill(Solution, plants, capacity_a, capacity_b)
        assert_minimum_refill(result, expected)
