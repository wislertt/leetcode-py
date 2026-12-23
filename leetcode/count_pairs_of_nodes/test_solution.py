import pytest

from leetcode_py import logged_test

from .helpers import assert_count_pairs, run_count_pairs
from .solution import Solution


class TestCountPairsOfNodes:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, edges, queries, expected",
        [
            (4, [[1, 2], [2, 4], [1, 3], [2, 3], [2, 1]], [2, 3], [6, 5]),
            (
                5,
                [[1, 5], [1, 5], [3, 4], [2, 5], [1, 3], [5, 1], [2, 3], [2, 5]],
                [1, 2, 3, 4, 5],
                [10, 10, 9, 8, 6],
            ),
            (2, [[1, 2]], [0], [1]),
            (2, [[2, 1], [1, 2], [2, 1]], [0, 1, 2], [1, 1, 1]),
            (3, [[1, 2]], [0], [3]),
            (5, [[4, 5]], [0], [7]),
            (4, [[1, 2], [3, 4]], [0, 1], [6, 4]),
            (5, [[1, 2], [1, 3], [1, 4], [1, 5]], [0, 1, 2, 3], [10, 10, 4, 4]),
            (4, [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]], [0, 3, 4, 5], [6, 6, 6, 0]),
            (6, [[1, 2], [2, 3], [3, 4], [4, 5], [5, 6]], [4, 0, 2, 2, 3], [0, 15, 12, 12, 3]),
            (6, [[1, 5], [4, 6], [1, 3], [2, 3]], [0, 3], [15, 0]),
            (
                5,
                [
                    [3, 2],
                    [4, 3],
                    [3, 5],
                    [5, 4],
                    [3, 2],
                    [2, 3],
                    [2, 4],
                    [1, 2],
                    [5, 1],
                    [1, 5],
                    [3, 1],
                ],
                [7, 1, 9, 0, 3],
                [6, 10, 0, 10, 10],
            ),
            (
                8,
                [
                    [4, 2],
                    [8, 4],
                    [7, 8],
                    [5, 3],
                    [2, 8],
                    [8, 1],
                    [8, 3],
                    [5, 1],
                    [8, 2],
                    [5, 2],
                    [7, 4],
                    [6, 4],
                ],
                [9, 9, 11],
                [0, 0, 0],
            ),
            (3, [[2, 3], [1, 3], [2, 1], [2, 1], [2, 1], [2, 1], [3, 1]], [0, 2, 3], [3, 3, 3]),
            (
                3,
                [
                    [2, 1],
                    [2, 1],
                    [2, 3],
                    [1, 3],
                    [3, 1],
                    [1, 2],
                    [3, 2],
                    [1, 3],
                    [3, 1],
                    [2, 1],
                    [3, 2],
                ],
                [2, 0, 2, 5],
                [3, 3, 3, 3],
            ),
            (
                7,
                [[7, 4], [5, 7], [4, 7], [6, 3], [1, 6], [2, 5], [7, 1], [2, 4], [7, 1]],
                [5, 4],
                [7, 11],
            ),
        ],
    )
    def test_count_pairs(
        self, n: int, edges: list[list[int]], queries: list[int], expected: list[int]
    ):
        result = run_count_pairs(Solution, n, edges, queries)
        assert_count_pairs(result, expected)

    @pytest.mark.parametrize(
        "n, edges, queries, expected",
        [
            (20000, [[1, 2]] * 100000, [0, 99999], [39997, 39997]),
            (
                20000,
                [[i, i + 1] for i in range(1, 20000)],
                [0, 1, 2, 3, 4],
                [199990000, 199990000, 199989997, 199930006, 0],
            ),
            (
                20000,
                [[1, i % 19999 + 2] for i in range(100000)],
                [0, 5, 6, 99999],
                [199990000, 199990000, 199990000, 19999],
            ),
        ],
    )
    def test_count_pairs_near_limits(
        self, n: int, edges: list[list[int]], queries: list[int], expected: list[int]
    ):
        result = run_count_pairs(Solution, n, edges, queries)
        assert_count_pairs(result, expected)
