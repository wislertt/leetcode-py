import pytest

from leetcode_py import logged_test

from .helpers import assert_num_points, run_num_points
from .solution import Solution


class TestMaximumNumberOfDartsInsideOfACircularDartboard:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "darts, r, expected",
        [
            ([[-2, 0], [2, 0], [0, 2], [0, -2]], 2, 4),
            ([[-3, 0], [3, 0], [2, 6], [5, 4], [0, 9], [7, 8]], 5, 5),
            ([[0, 0]], 1, 1),
            ([[10000, -10000]], 5000, 1),
            ([[0, 0], [2, 0]], 1, 2),
            ([[0, 0], [3, 0]], 1, 1),
            ([[-10000, -10000], [10000, 10000]], 5000, 1),
            ([[0, 0], [6, 8]], 5, 2),
            ([[1, 0], [-1, 0], [0, 1], [0, -1]], 1, 4),
            ([[0, 0], [1, 0], [2, 0], [3, 0], [4, 0]], 2, 5),
            ([[0, 0], [0, 1], [1, 0], [1, 1], [50, 50]], 1, 4),
            ([[3, 4], [-3, 4], [-3, -4], [3, -4], [5, 0], [-5, 0]], 5, 6),
            ([[-1, 1], [2, -2], [0, -5], [0, -1], [-5, -4], [-3, 0], [4, -3], [-1, 5]], 3, 4),
            (
                [
                    [-8, 4],
                    [7, 5],
                    [-4, -7],
                    [6, 2],
                    [-8, -6],
                    [6, 5],
                    [-5, -1],
                    [8, 1],
                    [3, -6],
                    [-4, 1],
                    [-3, 3],
                    [4, 2],
                    [6, 8],
                    [1, -1],
                    [-4, 2],
                ],
                4,
                6,
            ),
            (
                [
                    [-8, 8],
                    [-2, -4],
                    [-3, 9],
                    [5, -3],
                    [-7, -2],
                    [-9, 8],
                    [0, -4],
                    [3, 9],
                    [-1, -1],
                    [-3, 2],
                    [-5, 9],
                    [-5, -7],
                    [3, 7],
                    [-5, -9],
                    [-8, 0],
                    [-6, 4],
                    [3, -3],
                    [1, -10],
                    [-3, -5],
                    [-4, -1],
                    [1, 9],
                    [10, 7],
                    [-10, 10],
                    [5, 4],
                    [-3, 3],
                ],
                5,
                10,
            ),
            ([[-3474, -2326], [3968, 1318], [-3473, 2328]], 4181, 2),
            ([[-9128, 752], [-246, 752], [-1133, -1911]], 4441, 2),
        ],
    )
    def test_num_points(self, darts: list[list[int]], r: int, expected: int):
        result = run_num_points(Solution, darts, r)
        assert_num_points(result, expected)

    @pytest.mark.parametrize(
        "darts, r, expected",
        [
            ([[i, 0] for i in range(100)], 5000, 100),
            ([[200 * i - 10000, 10000] for i in range(100)], 100, 2),
        ],
    )
    def test_num_points_near_limits(self, darts: list[list[int]], r: int, expected: int):
        result = run_num_points(Solution, darts, r)
        assert_num_points(result, expected)
