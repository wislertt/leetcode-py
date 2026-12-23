import pytest

from leetcode_py import logged_test

from .helpers import assert_best_coordinate, run_best_coordinate
from .solution import Solution


class TestCoordinateWithMaximumNetworkQuality:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "towers, radius, expected",
        [
            ([[1, 2, 5], [2, 1, 7], [3, 1, 9]], 2, [2, 1]),
            ([[23, 11, 21]], 9, [23, 11]),
            ([[1, 2, 13], [2, 1, 7], [0, 1, 9]], 2, [1, 2]),
            ([[0, 0, 0]], 1, [0, 0]),
            ([[50, 50, 0]], 50, [0, 0]),
            ([[50, 50, 50]], 50, [50, 50]),
            ([[0, 0, 50], [50, 50, 50]], 1, [0, 0]),
            ([[50, 0, 10], [0, 50, 10]], 50, [0, 50]),
            ([[2, 2, 10], [2, 2, 10]], 1, [2, 2]),
            ([[0, 0, 10], [2, 0, 10]], 2, [0, 0]),
            ([[0, 0, 30], [3, 4, 30]], 5, [0, 0]),
            ([[5, 5, 1], [6, 5, 1], [7, 5, 1]], 3, [5, 5]),
            ([[10, 10, 50], [11, 11, 50], [12, 10, 50], [40, 40, 50]], 4, [11, 11]),
            ([[1, 3, 6], [11, 7, 22], [9, 5, 36]], 2, [9, 5]),
            ([[1, 11, 49], [0, 1, 20], [6, 12, 18], [11, 5, 9], [1, 2, 0]], 5, [1, 11]),
            (
                [
                    [10, 11, 5],
                    [8, 3, 31],
                    [7, 3, 10],
                    [4, 3, 4],
                    [9, 8, 33],
                    [12, 2, 48],
                    [5, 0, 50],
                    [11, 5, 29],
                ],
                8,
                [12, 2],
            ),
        ],
    )
    def test_best_coordinate(self, towers: list[list[int]], radius: int, expected: list[int]):
        result = run_best_coordinate(Solution, towers, radius)
        assert_best_coordinate(result, expected)

    @pytest.mark.parametrize(
        "towers, radius, expected", [([[i, 50 - i, 50] for i in range(50)], 50, [16, 34])]
    )
    def test_best_coordinate_near_limits(
        self, towers: list[list[int]], radius: int, expected: list[int]
    ):
        result = run_best_coordinate(Solution, towers, radius)
        assert_best_coordinate(result, expected)
