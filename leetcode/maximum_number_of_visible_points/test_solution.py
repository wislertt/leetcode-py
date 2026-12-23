import pytest

from leetcode_py import logged_test

from .helpers import assert_visible_points, run_visible_points
from .solution import Solution


class TestMaximumNumberOfVisiblePoints:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "points, angle, location, expected",
        [
            ([[2, 1], [2, 2], [3, 3]], 90, [1, 1], 3),
            ([[2, 1], [2, 2], [3, 4], [1, 1]], 90, [1, 1], 4),
            ([[1, 0], [2, 1]], 13, [1, 1], 1),
            ([[5, 5]], 0, [5, 5], 1),
            ([[0, 0]], 0, [100, 100], 1),
            ([[1, 1], [1, 1], [1, 1]], 0, [1, 1], 3),
            ([[2, 2], [3, 3], [4, 4], [0, 0]], 0, [1, 1], 3),
            ([[2, 1], [1, 2], [0, 1], [1, 0]], 89, [1, 1], 1),
            ([[2, 1], [1, 2], [0, 1], [1, 0]], 90, [1, 1], 2),
            ([[2, 1], [1, 2], [0, 1], [1, 0]], 270, [1, 1], 4),
            ([[2, 1], [2, 2]], 44, [1, 1], 1),
            ([[2, 1], [2, 2]], 45, [1, 1], 2),
            ([[0, 2], [0, 0]], 90, [1, 1], 2),
            ([[0, 2], [0, 0]], 89, [1, 1], 1),
            ([[100, 51], [100, 49], [0, 50]], 3, [50, 50], 2),
            ([[100, 100], [99, 100], [100, 99]], 1, [0, 0], 3),
            ([[100, 100], [99, 100], [100, 99]], 0, [0, 0], 1),
            ([[2, 1], [1, 2], [0, 1], [1, 0]], 359, [1, 1], 4),
            ([[2, 5], [3, 1], [2, 4], [5, 6], [0, 3], [0, 1], [2, 4], [4, 2]], 30, [3, 2], 3),
            (
                [
                    [2, 3],
                    [1, 0],
                    [5, 2],
                    [5, 3],
                    [5, 2],
                    [2, 3],
                    [6, 0],
                    [4, 5],
                    [6, 0],
                    [3, 4],
                    [4, 3],
                    [5, 6],
                ],
                120,
                [5, 1],
                10,
            ),
            (
                [
                    [0, 1],
                    [3, 3],
                    [4, 1],
                    [6, 2],
                    [0, 4],
                    [6, 0],
                    [1, 4],
                    [2, 2],
                    [3, 1],
                    [0, 0],
                    [0, 0],
                    [5, 1],
                    [4, 3],
                    [3, 5],
                    [1, 5],
                ],
                200,
                [5, 5],
                15,
            ),
            (
                [
                    [5, 3],
                    [3, 4],
                    [3, 6],
                    [4, 1],
                    [1, 5],
                    [3, 3],
                    [0, 6],
                    [6, 2],
                    [6, 0],
                    [0, 1],
                    [4, 1],
                    [4, 2],
                    [4, 0],
                    [3, 5],
                    [2, 5],
                    [5, 0],
                    [5, 1],
                    [6, 1],
                    [4, 0],
                    [6, 3],
                ],
                315,
                [2, 1],
                20,
            ),
        ],
    )
    def test_visible_points(
        self, points: list[list[int]], angle: int, location: list[int], expected: int
    ):
        result = run_visible_points(Solution, points, angle, location)
        assert_visible_points(result, expected)

    @pytest.mark.parametrize(
        "points, angle, location, expected",
        [
            ([[1, 1]] * 100000, 0, [1, 1], 100000),
            ([[100, 100]] * 100000, 0, [0, 0], 100000),
            ([[2, 1]] * 50000 + [[0, 1]] * 50000, 179, [1, 1], 50000),
            ([[2, 1]] * 50000 + [[0, 1]] * 50000, 180, [1, 1], 100000),
            ([[x % 101, x // 101 % 101] for x in range(100000)], 359, [50, 50], 100000),
            ([[x % 101, x // 101 % 101] for x in range(100000)], 90, [0, 0], 100000),
        ],
    )
    def test_visible_points_near_limits(
        self, points: list[list[int]], angle: int, location: list[int], expected: int
    ):
        result = run_visible_points(Solution, points, angle, location)
        assert_visible_points(result, expected)
