import pytest

from leetcode_py import logged_test

from .helpers import assert_find_peak_grid, run_find_peak_grid
from .solution import Solution


class TestFindAPeakElementII:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "mat, expected",
        [
            ([[1, 4], [3, 2]], [0, 1]),
            ([[10, 20, 15], [21, 30, 14], [7, 16, 32]], [1, 1]),
            ([[1]], [0, 0]),
            ([[100000]], [0, 0]),
            ([[1, 2]], [0, 1]),
            ([[2], [1]], [0, 0]),
            ([[1, 2, 3, 4, 5]], [0, 4]),
            ([[9], [7], [5], [3], [1]], [0, 0]),
            ([[1, 3, 2, 4, 1]], [0, 3]),
            ([[1, 2, 3], [6, 5, 4], [7, 8, 9]], [2, 2]),
            ([[5, 4, 3], [4, 3, 2], [3, 2, 1]], [0, 0]),
            ([[1, 2, 1], [2, 1, 2], [1, 2, 1]], [0, 1]),
            ([[25, 37, 23, 37, 19], [45, 19, 2, 43, 26], [18, 1, 37, 44, 50]], [2, 4]),
            ([[68, 91, 14], [42, 99, 82], [85, 87, 60]], [1, 1]),
            (
                [
                    [91, 65, 48, 82, 73],
                    [13, 39, 4, 34, 63],
                    [20, 87, 6, 80, 24],
                    [22, 2, 43, 77, 96],
                ],
                [3, 4],
            ),
            ([[91, 72], [50, 56], [2, 42], [76, 74], [38, 25], [46, 5]], [0, 0]),
        ],
    )
    def test_find_peak_grid(self, mat: list[list[int]], expected: list[int]):
        result = run_find_peak_grid(Solution, mat)
        assert_find_peak_grid(result, mat, expected)

    @pytest.mark.parametrize(
        "mat, expected",
        [
            pytest.param(
                [[i + j + 1 for j in range(500)] for i in range(500)], [499, 499], id="increasing"
            ),
            pytest.param(
                [[1000 - i - j for j in range(500)] for i in range(500)], [0, 0], id="decreasing"
            ),
            pytest.param(
                [[1 + (i + j) % 2 for j in range(500)] for i in range(500)],
                [0, 1],
                id="checkerboard",
            ),
            pytest.param([[100000 - j % 2 for j in range(500)]], [0, 0], id="single-row"),
            pytest.param([[i + 1] for i in range(500)], [499, 0], id="single-column"),
        ],
    )
    def test_find_peak_grid_near_limits(self, mat: list[list[int]], expected: list[int]):
        result = run_find_peak_grid(Solution, mat)
        assert_find_peak_grid(result, mat, expected)
