import pytest

from leetcode_py import logged_test

from .helpers import assert_minimize_the_difference, run_minimize_the_difference
from .solution import Solution


class TestMinimizeTheDifferenceBetweenTargetAndChosenElements:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "mat, target, expected",
        [
            ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 13, 0),
            ([[1], [2], [3]], 100, 94),
            ([[1, 2, 9, 8, 7]], 6, 1),
            ([[1]], 1, 0),
            ([[70]], 1, 69),
            ([[1]], 800, 799),
            ([[5, 5, 5], [5, 5, 5]], 10, 0),
            ([[10, 20, 30]], 25, 5),
            ([[1, 70], [1, 70]], 72, 1),
            ([[3, 6], [3, 6], [3, 6]], 13, 1),
            ([[70], [70], [70]], 1, 209),
            ([[23, 13, 18], [19, 46, 17]], 39, 1),
            ([[52, 25, 28, 40], [23, 48, 15, 12], [23, 6, 67, 65]], 17, 26),
            (
                [
                    [40, 62, 64, 39, 54],
                    [20, 2, 8, 55, 4],
                    [51, 42, 6, 21, 36],
                    [5, 25, 70, 14, 47],
                    [58, 70, 11, 28, 7],
                ],
                41,
                18,
            ),
            (
                [
                    [64, 25, 20, 37, 33, 54],
                    [44, 14, 33, 62, 55, 42],
                    [32, 31, 64, 63, 7, 64],
                    [2, 15, 24, 2, 1, 40],
                    [62, 20, 5, 50, 4, 5],
                    [15, 10, 59, 16, 64, 3],
                    [60, 8, 1, 1, 29, 2],
                    [28, 39, 2, 5, 1, 30],
                ],
                173,
                0,
            ),
        ],
    )
    def test_minimize_the_difference(self, mat: list[list[int]], target: int, expected: int):
        result = run_minimize_the_difference(Solution, mat, target)
        assert_minimize_the_difference(result, expected)

    @pytest.mark.parametrize(
        "mat, target, expected",
        [
            ([[70] * 70 for _ in range(70)], 1, 4899),
            ([[1] * 70 for _ in range(70)], 800, 730),
            ([list(range(1, 71)) for _ in range(70)], 800, 0),
            ([[1, 70] * 35 for _ in range(70)], 800, 29),
        ],
    )
    def test_minimize_the_difference_near_limits(
        self, mat: list[list[int]], target: int, expected: int
    ):
        result = run_minimize_the_difference(Solution, mat, target)
        assert_minimize_the_difference(result, expected)
