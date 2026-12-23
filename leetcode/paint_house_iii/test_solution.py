import pytest

from leetcode_py import logged_test

from .helpers import assert_min_cost, run_min_cost
from .solution import Solution


class TestPaintHouseIII:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "houses, cost, m, n, target, expected",
        [
            ([0, 0, 0, 0, 0], [[1, 10], [10, 1], [10, 1], [1, 10], [5, 1]], 5, 2, 3, 9),
            ([0, 2, 1, 2, 0], [[1, 10], [10, 1], [10, 1], [1, 10], [5, 1]], 5, 2, 3, 11),
            ([3, 1, 2, 3], [[1, 1, 1], [1, 1, 1], [1, 1, 1], [1, 1, 1]], 4, 3, 3, -1),
            ([0], [[7, 3, 5]], 1, 3, 1, 3),
            ([2], [[7, 3, 5]], 1, 3, 1, 0),
            ([0, 0, 0], [[1], [2], [3]], 3, 1, 1, 6),
            ([0, 0, 0], [[1], [2], [3]], 3, 1, 2, -1),
            ([1, 2, 1], [[4, 4], [4, 4], [4, 4]], 3, 2, 3, 0),
            ([0, 0, 0, 0], [[1, 5], [1, 5], [1, 5], [1, 5]], 4, 2, 4, 12),
            ([2, 0, 0, 2], [[9, 1], [3, 8], [3, 8], [9, 1]], 4, 2, 1, 16),
            ([0, 0, 0, 1], [[1, 19], [8, 10], [7, 1], [2, 16]], 4, 2, 3, 10),
            (
                [0, 0, 1, 0, 0, 0, 2],
                [[11, 2], [15, 16], [8, 6], [16, 16], [18, 14], [19, 15], [1, 14]],
                7,
                2,
                5,
                66,
            ),
            (
                [2, 0, 0, 0, 0, 0],
                [[8, 1], [17, 19], [19, 4], [6, 1], [18, 20], [1, 13]],
                6,
                2,
                3,
                55,
            ),
            ([1, 0, 0, 1], [[2, 5], [15, 12], [17, 9], [7, 3]], 4, 2, 3, 21),
        ],
    )
    def test_min_cost(
        self, houses: list[int], cost: list[list[int]], m: int, n: int, target: int, expected: int
    ):
        result = run_min_cost(Solution, houses, cost, m, n, target)
        assert_min_cost(result, expected)

    @pytest.mark.parametrize(
        "houses, cost, m, n, target, expected",
        [
            ([0] * 100, [[1] * 20] * 100, 100, 20, 100, 100),
            ([0] * 100, [[10000] * 20] * 100, 100, 20, 1, 1000000),
            ([1] * 100, [[10000] * 20] * 100, 100, 20, 1, 0),
            ([20] * 100, [[1] * 20] * 100, 100, 20, 100, -1),
            ([0] * 100, [list(range(1, 21))] * 100, 100, 20, 50, 125),
        ],
    )
    def test_min_cost_near_limits(
        self, houses: list[int], cost: list[list[int]], m: int, n: int, target: int, expected: int
    ):
        result = run_min_cost(Solution, houses, cost, m, n, target)
        assert_min_cost(result, expected)
