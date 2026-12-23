import pytest

from leetcode_py import logged_test

from .helpers import assert_remove_ones, run_remove_ones
from .solution import Solution


class TestRemoveAllOnesWithRowAndColumnFlips:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "grid, expected",
        [
            ([[0, 1, 0], [1, 0, 1], [0, 1, 0]], True),
            ([[1, 1, 0], [0, 0, 0], [0, 0, 0]], False),
            ([[0]], True),
            ([[1]], True),
            ([[0, 1, 1, 0, 1]], True),
            ([[1], [0], [1], [1]], True),
            ([[1, 1], [1, 1]], True),
            ([[1, 0], [0, 0]], False),
            ([[1, 0, 1], [1, 0, 1], [0, 1, 0], [1, 0, 1]], True),
            ([[0, 0, 0], [0, 0, 0], [0, 0, 1]], False),
            ([[1, 0, 0], [0, 1, 0], [0, 0, 1]], False),
            ([[0, 0, 1, 1], [1, 1, 0, 0], [0, 0, 1, 1]], True),
            ([[1, 0, 1], [1, 0, 1], [0, 1, 0]], True),
            ([[0, 0, 0], [1, 1, 1], [0, 0, 0], [0, 1, 1], [1, 1, 1]], False),
            ([[0, 1, 1], [0, 1, 1], [1, 0, 0], [1, 0, 0], [0, 1, 1]], True),
            ([[0, 0, 0, 0], [0, 0, 0, 0], [1, 1, 1, 0]], False),
        ],
    )
    def test_remove_ones(self, grid: list[list[int]], expected: bool):
        result = run_remove_ones(Solution, grid)
        assert_remove_ones(result, expected)

    @pytest.mark.parametrize(
        "grid, expected",
        [
            ([[0] * 300 for _ in range(300)], True),
            ([[(i + j) % 2 for j in range(300)] for i in range(300)], True),
            ([[int(i == 299 and j == 299) for j in range(300)] for i in range(300)], False),
            ([[int(i == j) for j in range(300)] for i in range(300)], False),
        ],
    )
    def test_remove_ones_near_limits(self, grid: list[list[int]], expected: bool):
        result = run_remove_ones(Solution, grid)
        assert_remove_ones(result, expected)
