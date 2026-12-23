import pytest

from leetcode_py import logged_test

from .helpers import assert_max_genetic_difference, run_max_genetic_difference
from .solution import Solution


class TestMaximumGeneticDifferenceQuery:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "parents, queries, expected",
        [
            ([-1, 0, 1, 1], [[0, 2], [3, 2], [2, 5]], [2, 3, 7]),
            ([3, 7, -1, 2, 0, 7, 0, 2], [[4, 6], [1, 15], [0, 5]], [6, 14, 7]),
            ([-1, 0], [[0, 0]], [0]),
            ([1, -1], [[0, 0], [1, 0], [0, 200000]], [1, 1, 200001]),
            ([-1, 0, 1, 2, 3], [[4, 0], [2, 0], [4, 7], [0, 7]], [4, 2, 7, 7]),
            ([-1, 0, 0, 0, 0], [[1, 4], [2, 4], [3, 4], [4, 4]], [5, 6, 7, 4]),
            ([4, 0, 1, 2, -1], [[4, 3], [3, 3], [0, 3]], [7, 7, 7]),
            ([-1, 0, 0, 1, 1, 2, 2], [[3, 5], [3, 5], [6, 5], [5, 200000]], [6, 6, 7, 200005]),
            ([1, 3, 3, -1, 5, 3], [[5, 8], [2, 8], [0, 5], [0, 6], [5, 3]], [13, 11, 6, 7, 6]),
            (
                [7, -1, 1, 4, 7, 2, 7, 1],
                [[4, 1], [0, 12], [3, 4], [1, 15], [4, 6], [1, 5]],
                [6, 13, 7, 14, 7, 4],
            ),
            (
                [9, 9, -1, 2, 2, 0, 0, 2, 2, 7],
                [[0, 12], [0, 8], [8, 29], [9, 30], [4, 16], [9, 27]],
                [14, 15, 31, 28, 20, 28],
            ),
            (
                [5, 2, 4, 4, -1, 4, 0, 3, 7, 8, 4, 10],
                [
                    [10, 16646],
                    [11, 101369],
                    [0, 194262],
                    [0, 2045],
                    [8, 100580],
                    [3, 180760],
                    [9, 44693],
                    [11, 35959],
                ],
                [16652, 101373, 194262, 2045, 100588, 180764, 44701, 35965],
            ),
            (
                [2, 2, 10, 10, 11, 8, 3, 10, 15, 4, 11, 15, 8, 14, 8, -1],
                [[0, 0], [7, 15], [5, 8], [4, 14], [2, 12], [7, 10], [7, 9], [5, 11]],
                [15, 8, 13, 10, 14, 13, 14, 14],
            ),
        ],
    )
    def test_max_genetic_difference(
        self, parents: list[int], queries: list[list[int]], expected: list[int]
    ):
        result = run_max_genetic_difference(Solution, parents, queries)
        assert_max_genetic_difference(result, expected)

    @pytest.mark.parametrize(
        "parents, queries, expected",
        [
            (
                [-1, *range(99999)],
                [[i, 0] for i in range(70000, 100000)],
                list(range(70000, 100000)),
            ),
            ([-1, *range(99999)], [[99999, 131071]] * 30000, [131071] * 30000),
            (
                [-1] + [0] * 99999,
                [[i, 200000] for i in range(1, 30001)],
                [max(200000, 200000 ^ i) for i in range(1, 30001)],
            ),
        ],
    )
    def test_max_genetic_difference_near_limits(
        self, parents: list[int], queries: list[list[int]], expected: list[int]
    ):
        result = run_max_genetic_difference(Solution, parents, queries)
        assert_max_genetic_difference(result, expected)
