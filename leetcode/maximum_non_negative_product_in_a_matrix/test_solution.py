import pytest

from leetcode_py import logged_test

from .helpers import assert_max_product_path, run_max_product_path
from .solution import Solution


class TestMaximumNonNegativeProductInAMatrix:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "grid, expected",
        [
            ([[-1, -2, -3], [-2, -3, -3], [-3, -3, -2]], -1),
            ([[1, -2, 1], [1, -2, 1], [3, -4, 1]], 8),
            ([[1, 3], [0, -4]], 0),
            ([[0]], 0),
            ([[4]], 4),
            ([[-4]], -1),
            ([[2, -3, 4]], -1),
            ([[-2], [-3], [4]], 24),
            ([[-1, 0, -1]], 0),
            ([[-1, -1], [-1, -1]], -1),
            ([[1, 1], [1, 1]], 1),
            ([[-1, 2], [3, 4]], -1),
            ([[1, 4, 4, 0], [-2, 0, 0, 1], [1, -1, 1, 1]], 2),
            ([[2, 1, 3], [-4, -4, 1], [1, 2, -3]], 48),
            ([[4, -2, -4, -3], [3, 0, 0, -1], [-3, 3, -4, 4]], 1728),
            ([[2, -4, 1, 3], [-3, -4, -2, 3], [-2, -1, -4, 4], [-4, -2, 0, -4]], 3072),
            ([[4, 3, 1], [3, 1, 0], [3, -4, 4], [-4, 0, 4], [4, 3, -2]], 4608),
            (
                [
                    [1, -2, 2, 2, 1, -3],
                    [3, -3, 0, 2, -2, 4],
                    [0, -2, 2, 2, -2, -2],
                    [4, 4, -4, -1, 0, -1],
                    [3, 2, 1, 0, 4, -3],
                    [3, 2, -3, -2, 4, 0],
                ],
                0,
            ),
        ],
    )
    def test_max_product_path(self, grid: list[list[int]], expected: int):
        result = run_max_product_path(Solution, grid)
        assert_max_product_path(result, expected)

    @pytest.mark.parametrize(
        "grid, expected",
        [
            ([[4] * 15 for _ in range(15)], 134099126),
            ([[-4] * 15 for _ in range(15)], -1),
            ([[-4] * 15 for _ in range(14)], 533524785),
            ([[(-1) ** (i + j) * 3 for j in range(15)] for i in range(15)], 376884473),
            ([[0 if i == j else 4 for j in range(15)] for i in range(15)], 0),
            ([[(i * 7 + j * 5) % 9 - 4 for j in range(15)] for i in range(15)], 459630706),
        ],
    )
    def test_max_product_path_near_limits(self, grid: list[list[int]], expected: int):
        result = run_max_product_path(Solution, grid)
        assert_max_product_path(result, expected)
