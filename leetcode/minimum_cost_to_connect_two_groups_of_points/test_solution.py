import pytest

from leetcode_py import logged_test

from .helpers import assert_connect_two_groups, run_connect_two_groups
from .solution import Solution


class TestMinimumCostToConnectTwoGroupsOfPoints:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "cost, expected",
        [
            ([[15, 96], [36, 2]], 17),
            ([[1, 3, 5], [4, 1, 1], [1, 5, 3]], 4),
            ([[2, 5, 1], [3, 4, 7], [8, 1, 2], [6, 2, 4], [3, 8, 8]], 10),
            ([[0]], 0),
            ([[100]], 100),
            ([[7], [3], [9]], 19),
            ([[0, 0], [0, 0]], 0),
            ([[1, 100], [1, 100], [1, 100]], 102),
            ([[5, 5, 5], [5, 5, 5], [5, 5, 5]], 15),
            ([[1, 1, 1], [100, 100, 100], [100, 100, 100]], 201),
            ([[10, 1], [1, 10]], 2),
            ([[13, 5, 60], [82, 64, 93], [62, 91, 29], [87, 63, 78]], 169),
            (
                [
                    [53, 24, 34, 72, 79],
                    [76, 74, 57, 7, 52],
                    [49, 75, 0, 90, 51],
                    [22, 81, 53, 63, 8],
                    [3, 56, 21, 35, 31],
                ],
                42,
            ),
            (
                [
                    [72, 1, 99, 29],
                    [29, 32, 49, 35],
                    [66, 18, 39, 97],
                    [90, 22, 63, 72],
                    [49, 72, 89, 46],
                    [40, 97, 18, 50],
                    [88, 83, 95, 33],
                ],
                167,
            ),
            (
                [
                    [74, 62, 20, 52, 2, 19, 14, 55],
                    [79, 91, 4, 86, 39, 22, 38, 18],
                    [98, 89, 23, 12, 21, 89, 10, 40],
                    [38, 4, 40, 15, 100, 62, 10, 95],
                    [57, 22, 74, 42, 48, 41, 4, 29],
                    [38, 67, 66, 99, 18, 9, 31, 52],
                    [12, 32, 38, 60, 11, 31, 13, 78],
                    [14, 16, 79, 95, 30, 90, 18, 9],
                ],
                56,
            ),
        ],
    )
    def test_connect_two_groups(self, cost: list[list[int]], expected: int):
        result = run_connect_two_groups(Solution, cost)
        assert_connect_two_groups(result, expected)

    @pytest.mark.parametrize(
        "cost, expected",
        [
            ([[100] * 12 for _ in range(12)], 1200),
            ([[0] * 12 for _ in range(12)], 0),
            ([[(i * 37 + j * 53) % 101 for j in range(12)] for i in range(12)], 140),
            ([[100 if j else 0 for j in range(12)] for _ in range(12)], 1100),
            ([[(i + j) % 12 for j in range(12)] for i in range(12)], 0),
        ],
    )
    def test_connect_two_groups_near_limits(self, cost: list[list[int]], expected: int):
        result = run_connect_two_groups(Solution, cost)
        assert_connect_two_groups(result, expected)
