import pytest

from leetcode_py import logged_test

from .helpers import assert_shortest_distance_color, run_shortest_distance_color
from .solution import Solution


class TestShortestDistanceToTargetColor:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "colors, queries, expected",
        [
            ([1, 1, 2, 1, 3, 2, 2, 3, 3], [[1, 3], [2, 2], [6, 1]], [3, 0, 3]),
            ([1, 2], [[0, 3]], [-1]),
            ([1], [[0, 1]], [0]),
            ([3], [[0, 1], [0, 2], [0, 3]], [-1, -1, 0]),
            ([2, 2, 2, 2], [[0, 2], [3, 2], [1, 1], [2, 3]], [0, 0, -1, -1]),
            ([1, 2, 3], [[0, 3], [2, 1], [1, 1], [1, 3]], [2, 2, 1, 1]),
            ([2, 1, 1, 1, 2], [[2, 2], [1, 2], [3, 2]], [2, 1, 1]),
            ([3, 1, 1, 1, 1, 2], [[1, 3], [4, 3], [1, 2], [4, 2]], [1, 4, 4, 1]),
            ([1, 1, 2, 2, 3, 3], [[0, 3], [5, 1], [0, 2], [5, 2]], [4, 4, 2, 2]),
            ([1, 2, 1, 2], [[0, 2], [0, 2], [3, 1], [3, 3]], [1, 1, 1, -1]),
            (
                [3, 1, 3, 1, 1, 2, 3],
                [[4, 3], [3, 2], [6, 3], [2, 1], [4, 1], [0, 3]],
                [2, 2, 0, 1, 0, 0],
            ),
            (
                [2, 3, 1, 1, 3, 2, 2, 3, 1],
                [[3, 1], [7, 3], [0, 1], [4, 1], [7, 1], [4, 1]],
                [0, 0, 2, 1, 1, 1],
            ),
            (
                [3, 2, 1, 1, 3, 1, 3, 2, 1, 2, 1, 2],
                [[10, 3], [8, 2], [4, 3], [4, 1], [4, 2], [7, 2]],
                [4, 1, 0, 1, 3, 0],
            ),
            (
                [3, 3, 1, 1, 2, 3, 3, 2, 3, 3, 2, 3, 1, 1, 2],
                [[1, 3], [11, 3], [5, 1], [8, 3], [8, 1], [2, 1]],
                [0, 0, 2, 0, 4, 0],
            ),
        ],
    )
    def test_shortest_distance_color(
        self, colors: list[int], queries: list[list[int]], expected: list[int]
    ):
        result = run_shortest_distance_color(Solution, colors, queries)
        assert_shortest_distance_color(result, expected)

    @pytest.mark.parametrize(
        "colors, queries, expected",
        [
            ([1] * 49999 + [2], [[0, 2]] * 50000, [49999] * 50000),
            ([3] + [1] * 49999, [[i, 3] for i in range(50000)], list(range(50000))),
            ([1] * 50000, [[i, 2] for i in range(50000)], [-1] * 50000),
            ([1, 2] * 25000, [[i, 1] for i in range(50000)], [0, 1] * 25000),
        ],
    )
    def test_shortest_distance_color_near_limits(
        self, colors: list[int], queries: list[list[int]], expected: list[int]
    ):
        result = run_shortest_distance_color(Solution, colors, queries)
        assert_shortest_distance_color(result, expected)
