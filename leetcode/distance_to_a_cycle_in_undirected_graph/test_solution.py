import pytest

from leetcode_py import logged_test

from .helpers import assert_distance_to_cycle, run_distance_to_cycle
from .solution import Solution


class TestDistanceToACycleInUndirectedGraph:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, edges, expected",
        [
            (7, [[1, 2], [2, 4], [4, 3], [3, 1], [0, 1], [5, 2], [6, 5]], [1, 0, 0, 0, 0, 1, 2]),
            (
                9,
                [[0, 1], [1, 2], [0, 2], [2, 6], [6, 7], [6, 8], [0, 3], [3, 4], [3, 5]],
                [0, 0, 0, 1, 2, 2, 1, 2, 2],
            ),
            (3, [[0, 1], [1, 2], [2, 0]], [0, 0, 0]),
            (4, [[0, 1], [1, 2], [2, 0], [2, 3]], [0, 0, 0, 1]),
            (5, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0]], [0, 0, 0, 0, 0]),
            (6, [[3, 4], [4, 5], [5, 3], [2, 3], [1, 2], [0, 1]], [3, 2, 1, 0, 0, 0]),
            (6, [[0, 1], [0, 2], [0, 3], [0, 4], [0, 5], [4, 5]], [0, 1, 1, 1, 0, 0]),
            (
                8,
                [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7], [7, 5]],
                [5, 4, 3, 2, 1, 0, 0, 0],
            ),
            (
                9,
                [[0, 3], [1, 4], [2, 5], [3, 4], [4, 5], [5, 3], [6, 0], [7, 1], [8, 2]],
                [1, 1, 1, 0, 0, 0, 2, 2, 2],
            ),
            (
                8,
                [[5, 7], [6, 1], [1, 3], [5, 2], [6, 0], [6, 5], [3, 4], [3, 6]],
                [1, 0, 2, 0, 1, 1, 0, 2],
            ),
            (
                10,
                [[4, 5], [2, 0], [9, 3], [7, 2], [5, 9], [3, 4], [5, 6], [9, 8], [6, 7], [2, 1]],
                [4, 4, 3, 0, 0, 0, 1, 2, 1, 0],
            ),
            (
                12,
                [
                    [0, 8],
                    [1, 7],
                    [2, 3],
                    [5, 9],
                    [6, 11],
                    [7, 10],
                    [11, 1],
                    [0, 6],
                    [10, 0],
                    [0, 4],
                    [10, 5],
                    [0, 2],
                ],
                [0, 0, 1, 2, 1, 1, 0, 0, 1, 2, 0, 0],
            ),
            (
                15,
                [
                    [0, 12],
                    [9, 13],
                    [13, 2],
                    [14, 3],
                    [9, 11],
                    [14, 7],
                    [13, 0],
                    [13, 5],
                    [5, 10],
                    [8, 6],
                    [1, 4],
                    [5, 9],
                    [5, 8],
                    [5, 14],
                    [6, 1],
                ],
                [1, 3, 1, 2, 4, 0, 2, 2, 1, 0, 1, 1, 2, 0, 1],
            ),
        ],
    )
    def test_distance_to_cycle(self, n: int, edges: list[list[int]], expected: list[int]):
        result = run_distance_to_cycle(Solution, n, edges)
        assert_distance_to_cycle(result, expected)

    @pytest.mark.parametrize(
        "n, edges, expected",
        [
            (100000, [[i, (i + 1) % 100000] for i in range(100000)], [0] * 100000),
            (
                100000,
                [[0, 1], [1, 2], [2, 0], *[[i, i + 1] for i in range(2, 99999)]],
                [0, 0, 0, *range(1, 99998)],
            ),
            (
                100000,
                [[0, 1], [1, 2], [2, 0], *[[0, i] for i in range(3, 100000)]],
                [0, 0, 0, *[1] * 99997],
            ),
        ],
    )
    def test_distance_to_cycle_near_limits(
        self, n: int, edges: list[list[int]], expected: list[int]
    ):
        result = run_distance_to_cycle(Solution, n, edges)
        assert_distance_to_cycle(result, expected)
