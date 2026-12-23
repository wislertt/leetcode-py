import pytest

from leetcode_py import logged_test

from .helpers import assert_largest_magic_square, run_largest_magic_square
from .solution import Solution


class TestLargestMagicSquare:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "grid, expected",
        [
            ([[7, 1, 4, 5, 6], [2, 5, 1, 6, 4], [1, 5, 4, 3, 2], [1, 2, 7, 3, 4]], 3),
            ([[5, 1, 3, 1], [9, 3, 3, 1], [1, 3, 3, 8]], 2),
            ([[1]], 1),
            ([[1000000]], 1),
            ([[1, 2, 3, 4, 5]], 1),
            ([[3], [3], [3]], 1),
            ([[1, 2], [3, 4]], 1),
            ([[2, 2], [2, 2]], 2),
            ([[2, 7, 6], [9, 5, 1], [4, 3, 8]], 3),
            ([[16, 3, 2, 13], [5, 10, 11, 8], [9, 6, 7, 12], [4, 15, 14, 1]], 4),
            ([[1, 2, 3], [2, 3, 1], [3, 1, 2]], 1),
            ([[9, 8, 7, 6], [5, 2, 7, 6], [4, 9, 5, 1], [3, 4, 3, 8]], 3),
            ([[2, 2, 2, 2], [1, 2, 1, 2], [2, 2, 2, 1]], 1),
            (
                [
                    [1, 1, 1, 2, 1],
                    [1, 2, 1, 2, 1],
                    [1, 1, 2, 2, 2],
                    [1, 2, 2, 1, 2],
                    [2, 1, 1, 1, 1],
                ],
                1,
            ),
            (
                [
                    [2, 3, 1, 2],
                    [1, 1, 2, 3],
                    [1, 1, 2, 2],
                    [3, 2, 2, 1],
                    [3, 1, 2, 2],
                    [2, 3, 3, 3],
                ],
                2,
            ),
        ],
    )
    def test_largest_magic_square(self, grid: list[list[int]], expected: int):
        result = run_largest_magic_square(Solution, grid)
        assert_largest_magic_square(result, expected)

    @pytest.mark.parametrize(
        "grid, expected",
        [
            ([[10**6] * 50 for _ in range(50)], 50),
            ([[i * 50 + j + 1 for j in range(50)] for i in range(50)], 1),
            ([[1] * 50], 1),
        ],
    )
    def test_largest_magic_square_near_limits(self, grid: list[list[int]], expected: int):
        result = run_largest_magic_square(Solution, grid)
        assert_largest_magic_square(result, expected)
