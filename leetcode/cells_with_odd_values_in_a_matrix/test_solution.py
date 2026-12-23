import pytest

from leetcode_py import logged_test

from .helpers import assert_odd_cells, run_odd_cells
from .solution import Solution


class TestCellsWithOddValuesInAMatrix:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "m, n, indices, expected",
        [
            (2, 3, [[0, 1], [1, 1]], 6),
            (2, 2, [[1, 1], [0, 0]], 0),
            (1, 1, [[0, 0]], 0),
            (1, 2, [[0, 0]], 1),
            (2, 1, [[1, 0]], 1),
            (2, 2, [[0, 0]], 2),
            (3, 3, [[1, 1]], 4),
            (3, 3, [[0, 0], [0, 0]], 0),
            (3, 3, [[0, 0], [1, 1], [2, 2]], 0),
            (3, 4, [[0, 0], [0, 1], [0, 2]], 7),
            (4, 3, [[0, 2], [1, 2], [2, 2]], 7),
            (4, 6, [[0, 5], [2, 5], [0, 5], [3, 5], [2, 2]], 8),
            (3, 5, [[2, 3], [2, 4], [2, 2], [1, 1], [2, 2]], 8),
            (4, 5, [[3, 1], [3, 3], [3, 2], [1, 4], [3, 3], [2, 2], [3, 4]], 13),
            (4, 6, [[0, 3], [0, 4], [1, 1], [1, 5], [2, 4]], 12),
            (5, 6, [[2, 4], [1, 5], [2, 2], [2, 4]], 14),
        ],
    )
    def test_odd_cells(self, m: int, n: int, indices: list[list[int]], expected: int):
        result = run_odd_cells(Solution, m, n, indices)
        assert_odd_cells(result, expected)

    @pytest.mark.parametrize(
        "m, n, indices, expected",
        [
            (50, 50, [[0, 0]] * 100, 0),
            (50, 50, [[49, 49]] * 99, 98),
            (50, 50, [[i, i] for i in range(50)], 0),
            (50, 49, [[i % 50, 0] for i in range(100)], 0),
            (1, 50, [[0, i] for i in range(50)], 50),
        ],
    )
    def test_odd_cells_near_limits(self, m: int, n: int, indices: list[list[int]], expected: int):
        result = run_odd_cells(Solution, m, n, indices)
        assert_odd_cells(result, expected)
