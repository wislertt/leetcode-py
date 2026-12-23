import pytest

from leetcode_py import logged_test

from .helpers import assert_min_time_to_visit_all_points, run_min_time_to_visit_all_points
from .solution import Solution


class TestMinimumTimeVisitingAllPoints:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "points, expected",
        [
            ([[1, 1], [3, 4], [-1, 0]], 7),
            ([[3, 2], [-2, 2]], 5),
            ([[0, 0]], 0),
            ([[-1000, -1000]], 0),
            ([[0, 0], [0, 0]], 0),
            ([[0, 0], [0, 7]], 7),
            ([[0, 0], [5, 5]], 5),
            ([[-1000, -1000], [1000, 1000]], 2000),
            ([[-1000, 1000], [1000, -1000], [-1000, 1000]], 4000),
            ([[0, 0], [1, 1], [2, 2], [3, 3]], 3),
            ([[2, 3], [2, 3], [-4, 1], [-4, 1]], 6),
            ([[5, -5], [-5, 5], [5, 5], [-5, -5]], 30),
            ([[-7, -1], [-9, -5], [-15, 9], [18, 5], [17, -15]], 71),
            (
                [[-11, -6], [-16, -17], [6, 14], [9, 10], [15, -3], [16, 11], [20, 16], [12, -9]],
                103,
            ),
            (
                [
                    [15, 16],
                    [4, 3],
                    [18, -2],
                    [3, -2],
                    [-14, -10],
                    [12, -5],
                    [0, -8],
                    [-4, 16],
                    [-16, 2],
                    [14, -17],
                    [-20, 20],
                    [-4, 1],
                ],
                221,
            ),
        ],
    )
    def test_min_time_to_visit_all_points(self, points: list[list[int]], expected: int):
        result = run_min_time_to_visit_all_points(Solution, points)
        assert_min_time_to_visit_all_points(result, expected)

    @pytest.mark.parametrize(
        "points, expected", [([[-1000, -1000], [1000, 1000]] * 50, 198000), ([[7, -7]] * 100, 0)]
    )
    def test_min_time_to_visit_all_points_near_limits(self, points: list[list[int]], expected: int):
        result = run_min_time_to_visit_all_points(Solution, points)
        assert_min_time_to_visit_all_points(result, expected)
