import pytest

from leetcode_py import logged_test

from .helpers import assert_get_collision_times, run_get_collision_times
from .solution import Solution


class TestCarFleetII:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "cars, expected",
        [
            ([[1, 2], [2, 1], [4, 3], [7, 2]], [1.0, -1.0, 3.0, -1.0]),
            ([[3, 4], [5, 4], [6, 3], [9, 1]], [2.0, 1.0, 1.5, -1.0]),
            ([[5, 5]], [-1.0]),
            ([[1, 1], [2, 2]], [-1.0, -1.0]),
            ([[1, 2], [2, 1]], [1.0, -1.0]),
            ([[1, 3], [2, 2], [3, 1]], [1.0, 1.0, -1.0]),
            ([[1, 1], [2, 2], [3, 3], [4, 4]], [-1.0, -1.0, -1.0, -1.0]),
            ([[1, 3], [3, 2], [5, 1]], [2.0, 2.0, -1.0]),
            ([[1, 10], [10, 9], [11, 1]], [1.1111111111111112, 0.125, -1.0]),
            ([[1, 1000000], [1000000, 1]], [1.0, -1.0]),
            ([[999999, 2], [1000000, 1]], [1.0, -1.0]),
            ([[1, 4], [4, 4], [6, 4], [8, 2]], [3.5, 2.0, 1.0, -1.0]),
            ([[7, 8], [11, 3], [23, 6], [27, 9], [38, 5]], [0.8, -1.0, 15.0, 2.75, -1.0]),
            (
                [[3, 3], [10, 5], [15, 8], [24, 6], [32, 4], [33, 8], [34, 6]],
                [-1.0, 22.0, 4.25, 4.0, -1.0, 0.5, -1.0],
            ),
            (
                [[5, 6], [7, 1], [8, 2], [9, 5], [16, 6], [31, 3], [32, 8], [37, 3], [39, 5]],
                [0.4, -1.0, -1.0, 11.0, 5.0, -1.0, 1.0, -1.0, -1.0],
            ),
            (
                [
                    [4, 6],
                    [5, 8],
                    [20, 9],
                    [21, 7],
                    [27, 9],
                    [29, 3],
                    [31, 4],
                    [32, 6],
                    [33, 3],
                    [34, 1],
                    [37, 4],
                    [38, 4],
                ],
                [
                    6.0,
                    4.142857142857143,
                    0.5,
                    2.0,
                    0.3333333333333333,
                    2.5,
                    1.0,
                    0.3333333333333333,
                    0.5,
                    -1.0,
                    -1.0,
                    -1.0,
                ],
            ),
        ],
    )
    def test_get_collision_times(self, cars: list[list[int]], expected: list[float]):
        result = run_get_collision_times(Solution, cars)
        assert_get_collision_times(result, expected)

    @pytest.mark.parametrize(
        "cars, expected",
        [
            (
                [[10 * i, 10**6] for i in range(1, 100000)] + [[10**6, 1]],
                [(10**6 - 10 * i) / 999999 for i in range(1, 100000)] + [-1.0],
            ),
            ([[i, 10**6] for i in range(1, 100001)], [-1.0] * 100000),
            ([[i, 100001 - i] for i in range(1, 100001)], [1.0] * 99999 + [-1.0]),
        ],
    )
    def test_get_collision_times_near_limits(self, cars: list[list[int]], expected: list[float]):
        result = run_get_collision_times(Solution, cars)
        assert_get_collision_times(result, expected)
