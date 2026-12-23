import pytest

from leetcode_py import logged_test

from .helpers import assert_find_max_value_of_equation, run_find_max_value_of_equation
from .solution import Solution


class TestMaxValueOfEquation:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "points, k, expected",
        [
            ([[1, 3], [2, 0], [5, 10], [6, -10]], 1, 4),
            ([[0, 0], [3, 0], [9, 2]], 3, 3),
            ([[0, 0], [1, 0]], 1, 1),
            ([[-5, -7], [-4, -9]], 1, -15),
            ([[1, 5], [3, 1], [4, 2]], 2, 8),
            ([[0, 10], [1, -10], [2, -10], [3, 10]], 3, 23),
            ([[0, 10], [5, -1], [6, -2], [20, 100]], 6, 14),
            ([[0, 100], [10, 1], [11, 1], [12, 1]], 2, 4),
            ([[1, 1], [2, 2], [3, 3], [4, 4], [5, 5]], 4, 10),
            ([[1, 9], [2, 7], [3, 5], [4, 3], [5, 1]], 10, 17),
            ([[-100000000, 100000000], [100000000, 100000000]], 200000000, 400000000),
            ([[-100000000, -100000000], [-99999999, -100000000]], 1, -199999999),
            (
                [
                    [-27, -10],
                    [-25, -14],
                    [-21, -22],
                    [1, 28],
                    [3, -30],
                    [9, 17],
                    [11, 18],
                    [20, -11],
                    [26, -27],
                ],
                18,
                56,
            ),
            (
                [
                    [-26, -2],
                    [-1, 7],
                    [0, -13],
                    [2, -23],
                    [4, -10],
                    [10, -18],
                    [18, 8],
                    [25, -23],
                    [27, -6],
                ],
                13,
                11,
            ),
            (
                [
                    [-29, -8],
                    [-24, 4],
                    [-20, -19],
                    [-7, 7],
                    [2, 27],
                    [7, 8],
                    [9, 20],
                    [17, 12],
                    [28, -28],
                ],
                14,
                54,
            ),
        ],
    )
    def test_find_max_value_of_equation(self, points: list[list[int]], k: int, expected: int):
        result = run_find_max_value_of_equation(Solution, points, k)
        assert_find_max_value_of_equation(result, expected)

    @pytest.mark.parametrize(
        "points, k, expected",
        [
            ([[i, 0] for i in range(100000)], 200000000, 99999),
            ([[i, 100000000] for i in range(100000)], 1, 200000001),
            ([[i, -i] for i in range(100000)], 200000000, 0),
            (
                [[2000 * i - 100000000, (-1) ** i * 100000000] for i in range(100000)],
                4000,
                200004000,
            ),
        ],
    )
    def test_find_max_value_of_equation_near_limits(
        self, points: list[list[int]], k: int, expected: int
    ):
        result = run_find_max_value_of_equation(Solution, points, k)
        assert_find_max_value_of_equation(result, expected)
