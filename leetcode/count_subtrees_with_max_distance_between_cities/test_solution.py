import pytest

from leetcode_py import logged_test

from .helpers import assert_count_subgraphs_for_each_diameter, run_count_subgraphs_for_each_diameter
from .solution import Solution


class TestCountSubtreesWithMaxDistanceBetweenCities:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, edges, expected",
        [
            (4, [[1, 2], [2, 3], [2, 4]], [3, 4, 0]),
            (2, [[1, 2]], [1]),
            (3, [[1, 2], [2, 3]], [2, 1]),
            (2, [[2, 1]], [1]),
            (3, [[3, 1], [3, 2]], [2, 1]),
            (4, [[1, 2], [2, 3], [3, 4]], [3, 2, 1]),
            (5, [[3, 1], [3, 2], [3, 4], [3, 5]], [4, 11, 0, 0]),
            (6, [[1, 2], [1, 3], [2, 4], [2, 5], [3, 6]], [5, 6, 4, 3, 0]),
            (7, [[1, 2], [1, 3], [2, 4], [2, 5], [3, 6], [3, 7]], [6, 9, 6, 9, 0, 0]),
            (8, [[1, 2], [2, 3], [3, 4], [2, 5], [2, 6], [3, 7], [3, 8]], [7, 22, 49, 0, 0, 0, 0]),
            (6, [[5, 6], [1, 2], [3, 4], [5, 3], [5, 1]], [5, 6, 6, 2, 0]),
            (8, [[3, 8], [6, 2], [5, 7], [6, 1], [3, 5], [6, 3], [7, 4]], [7, 10, 13, 9, 6, 0, 0]),
            (
                9,
                [[3, 6], [9, 4], [9, 1], [1, 5], [9, 3], [6, 8], [6, 7], [4, 2]],
                [8, 11, 12, 16, 15, 0, 0, 0],
            ),
            (
                10,
                [[5, 9], [4, 10], [1, 3], [8, 2], [5, 6], [5, 4], [6, 8], [9, 7], [5, 1]],
                [9, 16, 29, 40, 19, 0, 0, 0, 0],
            ),
            (
                12,
                [
                    [12, 11],
                    [1, 6],
                    [12, 3],
                    [10, 7],
                    [10, 12],
                    [1, 4],
                    [10, 8],
                    [10, 2],
                    [12, 1],
                    [10, 5],
                    [7, 9],
                ],
                [11, 42, 141, 236, 96, 0, 0, 0, 0, 0, 0],
            ),
        ],
    )
    def test_count_subgraphs_for_each_diameter(
        self, n: int, edges: list[list[int]], expected: list[int]
    ):
        result = run_count_subgraphs_for_each_diameter(Solution, n, edges)
        assert_count_subgraphs_for_each_diameter(result, expected)

    @pytest.mark.parametrize(
        "n, edges, expected",
        [
            (
                15,
                [[i, i + 1] for i in range(1, 15)],
                [14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
            ),
            (15, [[1, i] for i in range(2, 16)], [14, 16369, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]),
            (
                15,
                [[i // 2, i] for i in range(2, 16)],
                [14, 25, 42, 87, 126, 441, 0, 0, 0, 0, 0, 0, 0, 0],
            ),
        ],
    )
    def test_count_subgraphs_for_each_diameter_near_limits(
        self, n: int, edges: list[list[int]], expected: list[int]
    ):
        result = run_count_subgraphs_for_each_diameter(Solution, n, edges)
        assert_count_subgraphs_for_each_diameter(result, expected)
