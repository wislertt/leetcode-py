import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_cost, run_minimum_cost
from .solution import Solution


class TestMinimumCostToReachCityWithDiscounts:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, highways, discounts, expected",
        [
            (5, [[0, 1, 4], [2, 1, 3], [1, 4, 11], [3, 2, 3], [3, 4, 2]], 1, 9),
            (4, [[1, 3, 17], [1, 2, 7], [3, 2, 5], [0, 1, 6], [3, 0, 20]], 20, 8),
            (4, [[0, 1, 3], [2, 3, 2]], 0, -1),
            (2, [[0, 1, 0]], 0, 0),
            (2, [[1, 0, 7]], 1, 3),
            (2, [[0, 1, 1]], 500, 0),
            (3, [[0, 1, 5]], 2, -1),
            (4, [[0, 1, 1], [1, 2, 1], [0, 2, 10], [2, 3, 100]], 1, 52),
            (3, [[0, 1, 5], [1, 2, 5], [0, 2, 11]], 0, 10),
            (3, [[0, 1, 5], [1, 2, 5], [0, 2, 11]], 1, 5),
            (4, [[0, 1, 3], [1, 2, 3], [2, 3, 3]], 3, 3),
            (
                5,
                [
                    [1, 3, 4],
                    [0, 1, 17],
                    [0, 3, 17],
                    [3, 4, 15],
                    [0, 4, 18],
                    [0, 2, 6],
                    [2, 3, 19],
                    [2, 4, 26],
                    [1, 2, 0],
                ],
                2,
                9,
            ),
            (4, [[0, 2, 22], [1, 3, 28], [0, 1, 17], [1, 2, 23], [2, 3, 24], [0, 3, 9]], 3, 4),
            (
                6,
                [
                    [1, 5, 9],
                    [0, 4, 5],
                    [0, 5, 6],
                    [1, 2, 7],
                    [1, 3, 3],
                    [2, 3, 26],
                    [4, 5, 14],
                    [3, 5, 2],
                    [2, 5, 14],
                    [3, 4, 9],
                    [1, 4, 9],
                ],
                1,
                3,
            ),
            (4, [[0, 2, 23], [0, 3, 20], [1, 2, 17], [2, 3, 30]], 2, 10),
            (5, [[3, 4, 19], [0, 1, 25], [0, 4, 29], [1, 3, 22], [0, 3, 25]], 1, 14),
        ],
    )
    def test_minimum_cost(self, n: int, highways: list[list[int]], discounts: int, expected: int):
        result = run_minimum_cost(Solution, n, highways, discounts)
        assert_minimum_cost(result, expected)

    @pytest.mark.parametrize(
        "n, highways, discounts, expected",
        [
            (1000, [[i, i + 1, 100_000] for i in range(999)] + [[0, 2, 100_000]], 500, 74_800_000),
            (
                1000,
                [[0, i, 100_000] for i in range(1, 999)] + [[998, 999, 1], [1, 2, 1]],
                500,
                50_000,
            ),
            (1000, [[i, i + 1, 1] for i in range(998)] + [[0, 2, 1], [1, 3, 1]], 500, -1),
        ],
    )
    def test_minimum_cost_near_limits(
        self, n: int, highways: list[list[int]], discounts: int, expected: int
    ):
        result = run_minimum_cost(Solution, n, highways, discounts)
        assert_minimum_cost(result, expected)
