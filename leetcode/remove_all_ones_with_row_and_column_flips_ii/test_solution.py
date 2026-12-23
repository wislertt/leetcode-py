import pytest

from leetcode_py import logged_test

from .helpers import assert_remove_ones, run_remove_ones
from .solution import Solution


class TestRemoveAllOnesWithRowAndColumnFlipsII:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "grid, expected",
        [
            ([[1, 1, 1], [1, 1, 1], [0, 1, 0]], 2),
            ([[0, 1, 0], [1, 0, 1], [0, 1, 0]], 2),
            ([[0, 0], [0, 0]], 0),
            ([[0]], 0),
            ([[1]], 1),
            ([[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], 1),
            ([[1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1], [1]], 1),
            ([[1, 0], [0, 1]], 2),
            ([[1, 1], [1, 1]], 2),
            ([[1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1]], 3),
            ([[1, 1, 1], [1, 1, 1], [1, 1, 1], [1, 1, 1], [1, 1, 1]], 3),
            ([[1, 0, 0], [0, 1, 0], [0, 0, 1]], 3),
            ([[1, 0, 1], [0, 0, 1]], 1),
            ([[0, 1, 0, 1], [0, 0, 1, 1], [1, 1, 0, 1]], 2),
            ([[0, 0, 1], [1, 0, 0], [0, 0, 1], [0, 1, 1]], 2),
            ([[0, 1, 0, 0, 1], [1, 0, 1, 0, 0], [0, 1, 1, 1, 1]], 3),
            ([[1, 0, 1], [1, 1, 1], [0, 1, 0], [0, 1, 0], [0, 1, 0]], 2),
            ([[0, 0, 1, 1, 1, 1, 1], [1, 0, 0, 1, 1, 0, 0]], 2),
        ],
    )
    def test_remove_ones(self, grid: list[list[int]], expected: int):
        result = run_remove_ones(Solution, grid)
        assert_remove_ones(result, expected)
