import pytest

from leetcode_py import logged_test

from .helpers import assert_min_cost, run_min_cost
from .solution import Solution


class TestMinimumCostToReachDestinationInTime:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "max_time, edges, passing_fees, expected",
        [
            (
                30,
                [[0, 1, 10], [1, 2, 10], [2, 5, 10], [0, 3, 1], [3, 4, 10], [4, 5, 15]],
                [5, 1, 2, 20, 20, 3],
                11,
            ),
            (
                29,
                [[0, 1, 10], [1, 2, 10], [2, 5, 10], [0, 3, 1], [3, 4, 10], [4, 5, 15]],
                [5, 1, 2, 20, 20, 3],
                48,
            ),
            (
                25,
                [[0, 1, 10], [1, 2, 10], [2, 5, 10], [0, 3, 1], [3, 4, 10], [4, 5, 15]],
                [5, 1, 2, 20, 20, 3],
                -1,
            ),
            (1, [[0, 1, 1]], [1, 1], 2),
            (1, [[0, 1, 2]], [1, 1], -1),
            (1000, [[1, 0, 1000]], [1000, 1000], 2000),
            (10, [[0, 1, 11], [0, 1, 10], [0, 1, 3]], [4, 6], 10),
            (4, [[0, 1, 2], [1, 3, 2], [0, 2, 1], [2, 3, 3]], [1, 5, 2, 1], 4),
            (3, [[0, 1, 2], [1, 3, 2], [0, 2, 1], [2, 3, 3]], [1, 5, 2, 1], -1),
            (10, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [0, 3, 10]], [1, 100, 100, 1], 2),
            (9, [[0, 1, 5], [0, 1, 1], [1, 2, 8], [0, 2, 10]], [2, 3, 4], 9),
            (8, [[0, 1, 5], [0, 2, 1], [2, 1, 1], [1, 3, 5]], [1, 1, 50, 1], 53),
            (20, [[0, 1, 8], [0, 2, 5], [0, 3, 6], [0, 1, 3], [2, 1, 4]], [15, 19, 14, 25], 40),
            (17, [[0, 1, 6], [1, 2, 9], [0, 2, 5], [0, 2, 1]], [2, 29, 5], 7),
            (
                20,
                [[0, 1, 7], [1, 2, 8], [0, 3, 9], [3, 4, 4], [4, 0, 9], [2, 3, 5]],
                [4, 27, 23, 20, 16],
                20,
            ),
            (
                18,
                [
                    [0, 1, 8],
                    [1, 2, 6],
                    [1, 3, 7],
                    [1, 4, 9],
                    [0, 5, 2],
                    [3, 5, 5],
                    [1, 2, 8],
                    [5, 2, 8],
                ],
                [27, 2, 11, 27, 1, 27],
                54,
            ),
            (
                20,
                [[0, 1, 1], [1, 2, 6], [0, 3, 8], [3, 0, 3], [0, 3, 7], [0, 1, 5], [0, 1, 5]],
                [13, 14, 27, 21],
                34,
            ),
        ],
    )
    def test_min_cost(
        self, max_time: int, edges: list[list[int]], passing_fees: list[int], expected: int
    ):
        result = run_min_cost(Solution, max_time, edges, passing_fees)
        assert_min_cost(result, expected)

    @pytest.mark.parametrize(
        "max_time, edges, passing_fees, expected",
        [
            pytest.param(
                1000, [[i, i + 1, 1] for i in range(999)], [1000] * 1000, 1000000, id="long-chain"
            ),
            pytest.param(
                998, [[i, i + 1, 1] for i in range(999)], [1] * 1000, -1, id="chain-too-slow"
            ),
            pytest.param(
                1000,
                [[0, 1, 1000 - i] for i in range(1000)],
                [1000, 1000],
                2000,
                id="parallel-roads",
            ),
            pytest.param(
                1000,
                [[0, i, 1] for i in range(1, 1000)] + [[0, 999, 1000]],
                [1] * 1000,
                2,
                id="star",
            ),
        ],
    )
    def test_min_cost_near_limits(
        self, max_time: int, edges: list[list[int]], passing_fees: list[int], expected: int
    ):
        result = run_min_cost(Solution, max_time, edges, passing_fees)
        assert_min_cost(result, expected)
