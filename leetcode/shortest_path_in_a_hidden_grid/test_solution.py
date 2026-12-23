import pytest

from leetcode_py import logged_test

from .helpers import assert_find_shortest_path, run_find_shortest_path
from .solution import Solution


class TestShortestPathInAHiddenGrid:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "grid, expected",
        [
            ([[1, 2], [-1, 0]], 2),
            ([[0, 0, -1], [1, 1, 1], [2, 0, 0]], 4),
            ([[-1, 0], [0, 2]], -1),
            ([[-1, 2]], 1),
            ([[2], [-1]], 1),
            ([[-1, 0, 2]], -1),
            ([[2, 1, 1, -1]], 3),
            ([[1, 1, -1, 1, 1, 2]], 3),
            ([[-1, 1, 1], [1, 1, 1], [1, 1, 2]], 4),
            ([[-1, 2, 1], [1, 1, 1]], 1),
            ([[-1, 1, 1, 1], [0, 0, 0, 1], [2, 1, 1, 1]], 8),
            ([[1, 1, 1], [1, -1, 1], [1, 1, 1], [0, 0, 0], [1, 2, 1]], -1),
            ([[0, 1, 1, -1], [0, 1, 0, 1], [1, 1, 1, 1], [1, 1, 2, 1]], 4),
            (
                [
                    [1, 1, -1, 1, 1, 0],
                    [1, 1, 0, 1, 0, 1],
                    [1, 0, 1, 1, 1, 1],
                    [1, 1, 0, 1, 1, 1],
                    [0, 0, 0, 1, 1, 2],
                ],
                7,
            ),
            (
                [
                    [1, 0, 1, 1, 0],
                    [1, 1, -1, 1, 1],
                    [0, 1, 1, 1, 0],
                    [1, 1, 0, 0, 1],
                    [1, 1, 1, 1, 1],
                    [1, 2, 0, 1, 1],
                ],
                5,
            ),
            (
                [
                    [1, 1, 0, 1, 1, 1, 1],
                    [1, 1, 0, 1, 1, 1, 0],
                    [1, 1, 1, 1, 1, 2, 1],
                    [1, 0, 0, 1, 1, 0, 1],
                    [1, 1, 1, 1, 1, 1, 1],
                    [0, 1, 1, 0, 1, 1, 0],
                    [0, 1, 1, 1, 1, 1, -1],
                ],
                7,
            ),
        ],
    )
    def test_find_shortest_path(self, grid: list[list[int]], expected: int):
        result = run_find_shortest_path(Solution, grid)
        assert_find_shortest_path(result, expected)

    @pytest.mark.parametrize(
        "grid, expected",
        [
            ([[-1] + [1] * 498 + [2]], 499),
            ([[-1]] + [[1] for _ in range(498)] + [[2]], 499),
            ([[-1] + [1] * 499] + [[1] * 500 for _ in range(498)] + [[1] * 499 + [2]], 998),
            ([[-1] + [1] * 249 + [0] + [1] * 248 + [2]], -1),
        ],
    )
    def test_find_shortest_path_near_limits(self, grid: list[list[int]], expected: int):
        result = run_find_shortest_path(Solution, grid)
        assert_find_shortest_path(result, expected)
