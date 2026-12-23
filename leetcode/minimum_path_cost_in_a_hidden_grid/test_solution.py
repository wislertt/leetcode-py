import pytest

from leetcode_py import logged_test

from .helpers import assert_find_shortest_path, run_find_shortest_path
from .solution import Solution


class TestMinimumPathCostInAHiddenGrid:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "grid, r1, c1, r2, c2, expected",
        [
            ([[2, 3], [1, 1]], 0, 1, 1, 0, 2),
            ([[0, 3, 1], [3, 4, 2], [1, 2, 0]], 2, 0, 0, 2, 9),
            ([[1, 0], [0, 1]], 0, 0, 1, 1, -1),
            ([[1, 1]], 0, 0, 0, 1, 1),
            ([[5], [7]], 1, 0, 0, 0, 5),
            ([[1, 0, 1]], 0, 0, 0, 2, -1),
            ([[1, 2, 3, 4, 5]], 0, 4, 0, 0, 10),
            ([[1, 100, 1], [1, 100, 1], [1, 1, 1]], 0, 0, 0, 2, 6),
            ([[1, 1, 1], [1, 0, 1], [1, 1, 1]], 0, 0, 2, 2, 4),
            ([[1, 1, 1], [0, 0, 0], [1, 1, 1]], 0, 1, 2, 1, -1),
            ([[100, 100], [100, 100]], 1, 1, 0, 0, 200),
            ([[1, 50, 1, 1], [1, 50, 1, 50], [1, 1, 1, 50]], 0, 0, 0, 3, 7),
            ([[0, 3], [6, 8]], 0, 1, 1, 1, 8),
            ([[8, 7, 8, 3, 1], [0, 9, 4, 1, 9], [0, 8, 0, 0, 6]], 0, 4, 0, 2, 11),
            ([[6, 3], [0, 4], [5, 0]], 2, 0, 0, 0, -1),
            ([[0, 2, 0], [7, 6, 0], [5, 9, 6]], 1, 1, 2, 2, 15),
            (
                [
                    [3, 1, 8, 9, 7],
                    [9, 1, 1, 0, 6],
                    [6, 4, 0, 0, 0],
                    [6, 4, 0, 6, 8],
                    [3, 4, 5, 9, 7],
                ],
                0,
                4,
                1,
                2,
                18,
            ),
            ([[2, 7, 4, 8], [5, 6, 4, 2], [0, 0, 8, 3]], 1, 0, 0, 0, 2),
        ],
    )
    def test_find_shortest_path(
        self, grid: list[list[int]], r1: int, c1: int, r2: int, c2: int, expected: int
    ):
        result = run_find_shortest_path(Solution, grid, r1, c1, r2, c2)
        assert_find_shortest_path(result, expected)

    @pytest.mark.parametrize(
        "grid, r1, c1, r2, c2, expected",
        [
            pytest.param([[1] * 100 for _ in range(100)], 0, 0, 99, 99, 198, id="open-ones"),
            pytest.param(
                [[100] * 100 for _ in range(100)], 99, 99, 0, 0, 19800, id="open-max-cost"
            ),
            pytest.param(
                [
                    [1] * 100 if r % 2 == 0 else [0] * 99 + [1] if r % 4 == 1 else [1] + [0] * 99
                    for r in range(99)
                ],
                0,
                0,
                98,
                0,
                5048,
                id="serpentine",
            ),
            pytest.param(
                [[1] * 100 for _ in range(98)] + [[0] * 100, [1] * 100],
                0,
                0,
                99,
                99,
                -1,
                id="walled-off",
            ),
            pytest.param([[1] * 100], 0, 0, 0, 99, 99, id="single-row"),
        ],
    )
    def test_find_shortest_path_near_limits(
        self, grid: list[list[int]], r1: int, c1: int, r2: int, c2: int, expected: int
    ):
        result = run_find_shortest_path(Solution, grid, r1, c1, r2, c2)
        assert_find_shortest_path(result, expected)
