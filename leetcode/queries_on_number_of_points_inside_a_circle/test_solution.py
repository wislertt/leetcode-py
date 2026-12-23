import pytest

from leetcode_py import logged_test

from .helpers import assert_count_points, run_count_points
from .solution import Solution


class TestQueriesOnNumberOfPointsInsideACircle:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "points, queries, expected",
        [
            ([[1, 3], [3, 3], [5, 3], [2, 2]], [[2, 3, 1], [4, 3, 1], [1, 1, 2]], [3, 2, 2]),
            (
                [[1, 1], [2, 2], [3, 3], [4, 4], [5, 5]],
                [[1, 2, 2], [2, 2, 2], [4, 3, 2], [4, 3, 3]],
                [2, 3, 2, 4],
            ),
            ([[0, 0]], [[0, 0, 1]], [1]),
            ([[500, 500]], [[0, 0, 500]], [0]),
            ([[2, 2], [2, 2], [2, 2]], [[2, 2, 1], [4, 2, 2], [4, 2, 1]], [3, 3, 0]),
            ([[3, 4], [4, 3], [5, 0], [0, 5]], [[0, 0, 5], [0, 0, 4]], [4, 0]),
            ([[300, 400], [301, 400], [299, 400]], [[0, 0, 500]], [2]),
            (
                [[0, 0], [0, 500], [500, 0], [500, 500]],
                [[250, 250, 353], [250, 250, 354], [0, 0, 500]],
                [0, 4, 3],
            ),
            ([[10, 10], [11, 11], [9, 9]], [[10, 10, 1], [10, 10, 2]], [1, 3]),
            ([[10, 9], [0, 8], [0, 8]], [[8, 6, 6], [6, 9, 5], [6, 8, 4]], [1, 1, 0]),
            (
                [[8, 4], [6, 4], [9, 6], [9, 10], [10, 7]],
                [[8, 3, 2], [0, 0, 5], [4, 10, 2]],
                [1, 0, 0],
            ),
            (
                [[3, 4], [7, 2], [2, 3], [2, 8], [4, 6], [0, 10], [8, 1], [2, 0]],
                [[9, 3, 1], [10, 7, 1], [1, 9, 5]],
                [0, 0, 3],
            ),
            (
                [
                    [7, 9],
                    [8, 1],
                    [5, 4],
                    [9, 4],
                    [2, 5],
                    [3, 8],
                    [7, 0],
                    [6, 7],
                    [0, 7],
                    [2, 5],
                    [9, 7],
                    [6, 3],
                ],
                [[9, 0, 5], [7, 0, 2], [6, 9, 1]],
                [4, 2, 1],
            ),
        ],
    )
    def test_count_points(
        self, points: list[list[int]], queries: list[list[int]], expected: list[int]
    ):
        result = run_count_points(Solution, points, queries)
        assert_count_points(result, expected)

    @pytest.mark.parametrize(
        "points, queries, expected",
        [
            ([[0, 0]] * 500, [[0, 0, 1]] * 500, [500] * 500),
            ([[500, 500]] * 500, [[0, 0, 500]] * 500, [0] * 500),
            ([[i, i] for i in range(500)], [[0, 0, 500]] * 500, [354] * 500),
        ],
    )
    def test_count_points_near_limits(
        self, points: list[list[int]], queries: list[list[int]], expected: list[int]
    ):
        result = run_count_points(Solution, points, queries)
        assert_count_points(result, expected)
