import pytest

from leetcode_py import logged_test

from .helpers import assert_count_negatives, run_count_negatives
from .solution import Solution


class TestCountNegativeNumbersInASortedMatrix:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "grid, expected",
        [
            ([[4, 3, 2, -1], [3, 2, 1, -1], [1, 1, -1, -2], [-1, -1, -2, -3]], 8),
            ([[3, 2], [1, 0]], 0),
            ([[0]], 0),
            ([[-1]], 1),
            ([[100]], 0),
            ([[-100]], 1),
            ([[5, 1, 0, -5, -6]], 2),
            ([[5], [1], [0], [-5], [-6]], 2),
            ([[0, 0], [0, 0]], 0),
            ([[-1, -1], [-1, -1]], 4),
            ([[100, -100], [-100, -100]], 3),
            ([[2, 0, -1], [0, -1, -2]], 3),
            ([[6, 3], [4, 1], [3, 1]], 0),
            (
                [
                    [3, 2, 0, 0],
                    [2, -1, -2, -2],
                    [1, -1, -5, -8],
                    [-1, -3, -8, -8],
                    [-1, -5, -9, -10],
                ],
                14,
            ),
            ([[5, 4, 2], [2, 1, -2], [2, -1, -2], [2, -2, -3]], 5),
            ([[5, 5, 4, 1], [4, 4, 3, -2]], 1),
            ([[5, 2, 1, 0], [2, 1, 1, 0], [-1, -2, -2, -2], [-1, -2, -2, -3]], 8),
        ],
    )
    def test_count_negatives(self, grid: list[list[int]], expected: int):
        result = run_count_negatives(Solution, grid)
        assert_count_negatives(result, expected)

    @pytest.mark.parametrize(
        "grid, expected",
        [
            ([[100] * 100] * 100, 0),
            ([[-100] * 100] * 100, 10000),
            ([[1] * 50 + [-1] * 50] * 100, 5000),
            ([[1] * 100] * 50 + [[-1] * 100] * 50, 5000),
        ],
    )
    def test_count_negatives_near_limits(self, grid: list[list[int]], expected: int):
        result = run_count_negatives(Solution, grid)
        assert_count_negatives(result, expected)
