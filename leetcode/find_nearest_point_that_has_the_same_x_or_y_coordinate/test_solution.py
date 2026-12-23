import pytest

from leetcode_py import logged_test

from .helpers import assert_nearest_valid_point, run_nearest_valid_point
from .solution import Solution


class TestFindNearestPointThatHasTheSameXOrYCoordinate:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "x, y, points, expected",
        [
            (3, 4, [[1, 2], [3, 1], [2, 4], [2, 3], [4, 4]], 2),
            (3, 4, [[3, 4]], 0),
            (3, 4, [[2, 3]], -1),
            (1, 1, [[1, 1], [1, 1]], 0),
            (5, 5, [[5, 9], [5, 1]], 0),
            (5, 5, [[1, 5], [5, 6], [6, 5]], 1),
            (1, 1, [[10000, 1]], 0),
            (10000, 10000, [[1, 1], [1, 10000]], 1),
            (2, 2, [[1, 1], [3, 3], [1, 3]], -1),
            (4, 4, [[4, 1], [4, 2], [4, 3], [4, 4]], 3),
            (5, 3, [[1, 6], [5, 4], [5, 1], [3, 3], [2, 3]], 1),
            (4, 4, [[5, 4], [1, 4], [5, 5], [5, 2], [5, 4], [5, 5], [4, 2], [1, 3]], 0),
            (
                6,
                3,
                [
                    [3, 1],
                    [1, 3],
                    [4, 6],
                    [2, 4],
                    [5, 6],
                    [6, 4],
                    [3, 3],
                    [5, 4],
                    [3, 5],
                    [5, 5],
                    [2, 5],
                    [5, 4],
                ],
                5,
            ),
            (
                3,
                2,
                [
                    [6, 2],
                    [3, 2],
                    [3, 5],
                    [3, 6],
                    [1, 5],
                    [1, 6],
                    [4, 3],
                    [1, 2],
                    [1, 4],
                    [5, 6],
                    [5, 1],
                    [3, 5],
                    [4, 3],
                    [3, 2],
                    [6, 6],
                    [6, 6],
                ],
                1,
            ),
        ],
    )
    def test_nearest_valid_point(self, x: int, y: int, points: list[list[int]], expected: int):
        result = run_nearest_valid_point(Solution, x, y, points)
        assert_nearest_valid_point(result, expected)

    @pytest.mark.parametrize(
        "x, y, points, expected",
        [
            (3, 4, [[1, 1]] * 9999 + [[3, 5]], 9999),
            (10000, 10000, [[1, 1]] * 10000, -1),
            (1, 1, [[1, 10000]] * 10000, 0),
        ],
    )
    def test_nearest_valid_point_near_limits(
        self, x: int, y: int, points: list[list[int]], expected: int
    ):
        result = run_nearest_valid_point(Solution, x, y, points)
        assert_nearest_valid_point(result, expected)
