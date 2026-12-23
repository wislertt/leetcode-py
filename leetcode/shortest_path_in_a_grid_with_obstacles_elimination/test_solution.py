import pytest

from leetcode_py import logged_test

from .helpers import assert_shortest_path, run_shortest_path
from .solution import Solution


class TestShortestPathInAGridWithObstaclesElimination:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "grid, k, expected",
        [
            ([[0, 0, 0], [1, 1, 0], [0, 0, 0], [0, 1, 1], [0, 0, 0]], 1, 6),
            ([[0, 1, 1], [1, 1, 1], [1, 0, 0]], 1, -1),
            ([[0]], 1, 0),
            ([[0, 0]], 1, 1),
            ([[0, 1, 0]], 1, 2),
            ([[0, 1, 1, 0]], 1, -1),
            ([[0], [1], [1], [0]], 2, 3),
            ([[0, 1], [1, 0]], 1, 2),
            ([[0, 1, 1], [1, 1, 1], [1, 0, 0]], 3, 4),
            ([[0, 0, 0], [1, 1, 0], [0, 0, 0], [0, 1, 1], [0, 0, 0]], 2, 6),
            (
                [
                    [0, 0, 0, 0, 0],
                    [1, 1, 1, 1, 0],
                    [0, 0, 0, 0, 0],
                    [0, 1, 1, 1, 1],
                    [0, 0, 0, 0, 0],
                ],
                1,
                8,
            ),
            ([[0, 1, 0, 0, 0], [0, 1, 0, 1, 0], [0, 0, 0, 1, 0]], 1, 6),
            ([[0, 1, 0, 0], [0, 0, 0, 1], [1, 1, 0, 1], [1, 0, 1, 0]], 1, 6),
            (
                [
                    [0, 0, 1, 1, 1, 1],
                    [0, 0, 0, 1, 0, 1],
                    [0, 0, 0, 1, 1, 0],
                    [0, 1, 1, 1, 0, 1],
                    [1, 0, 0, 0, 0, 0],
                ],
                2,
                9,
            ),
            (
                [
                    [0, 1, 1, 0, 0],
                    [0, 1, 1, 0, 0],
                    [1, 0, 0, 1, 0],
                    [1, 0, 0, 0, 1],
                    [1, 0, 1, 0, 0],
                    [1, 1, 1, 0, 0],
                ],
                3,
                9,
            ),
        ],
    )
    def test_shortest_path(self, grid: list[list[int]], k: int, expected: int):
        result = run_shortest_path(Solution, grid, k)
        assert_shortest_path(result, expected)

    @pytest.mark.parametrize(
        "grid, k, expected",
        [
            ([[0] * 40 for _ in range(40)], 1, 78),
            ([[0] * 40 for _ in range(40)], 1600, 78),
            ([[int(0 < r + c < 78) for c in range(40)] for r in range(40)], 76, -1),
            ([[int(0 < r + c < 78) for c in range(40)] for r in range(40)], 77, 78),
            (
                [
                    [int(r % 2 == 1 and c != (39 if r % 4 == 1 else 0)) for c in range(40)]
                    for r in range(39)
                ],
                1,
                701,
            ),
            (
                [
                    [int(r % 2 == 1 and c != (39 if r % 4 == 1 else 0)) for c in range(40)]
                    for r in range(39)
                ],
                18,
                77,
            ),
            (
                [
                    [int(r % 2 == 1 and c != (39 if r % 4 == 1 else 0)) for c in range(40)]
                    for r in range(39)
                ],
                19,
                77,
            ),
        ],
    )
    def test_shortest_path_near_limits(self, grid: list[list[int]], k: int, expected: int):
        result = run_shortest_path(Solution, grid, k)
        assert_shortest_path(result, expected)
