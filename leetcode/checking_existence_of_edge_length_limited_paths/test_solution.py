import pytest

from leetcode_py import logged_test

from .helpers import assert_distance_limited_paths_exist, run_distance_limited_paths_exist
from .solution import Solution


class TestCheckingExistenceOfEdgeLengthLimitedPaths:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, edge_list, queries, expected",
        [
            (
                3,
                [[0, 1, 2], [1, 2, 4], [2, 0, 8], [1, 0, 16]],
                [[0, 1, 2], [0, 2, 5]],
                [False, True],
            ),
            (
                5,
                [[0, 1, 10], [1, 2, 5], [2, 3, 9], [3, 4, 13]],
                [[0, 4, 14], [1, 4, 13]],
                [True, False],
            ),
            (2, [[0, 1, 1]], [[0, 1, 1], [0, 1, 2], [1, 0, 2]], [False, True, True]),
            (2, [[1, 0, 1000000000]], [[0, 1, 1000000000]], [False]),
            (2, [[0, 1, 999999999]], [[0, 1, 1000000000]], [True]),
            (3, [[0, 1, 5]], [[0, 2, 1000000000], [1, 0, 6]], [False, True]),
            (2, [[0, 1, 9], [0, 1, 3], [1, 0, 7]], [[0, 1, 3], [0, 1, 4]], [False, True]),
            (
                4,
                [[0, 1, 1], [1, 2, 2], [2, 3, 3]],
                [[0, 3, 4], [0, 3, 3], [0, 2, 3], [0, 2, 2]],
                [True, False, True, False],
            ),
            (
                6,
                [[0, 1, 4], [1, 2, 4], [3, 4, 4], [4, 5, 4]],
                [[0, 2, 5], [0, 2, 4], [2, 3, 100], [3, 5, 5]],
                [True, False, False, True],
            ),
            (
                5,
                [[0, 1, 8], [0, 2, 6], [0, 3, 4], [0, 4, 2]],
                [[4, 3, 5], [4, 1, 8], [4, 1, 9], [1, 2, 9]],
                [True, False, True, True],
            ),
            (
                4,
                [[0, 1, 7], [2, 3, 1], [1, 2, 5]],
                [[3, 0, 8], [3, 0, 2], [3, 2, 2], [3, 1, 6]],
                [True, False, True, True],
            ),
            (
                4,
                [[2, 1, 2], [1, 0, 2], [0, 3, 5], [2, 3, 7]],
                [[0, 2, 13], [0, 2, 4], [0, 3, 16], [0, 3, 6], [3, 0, 1], [0, 1, 4]],
                [True, True, True, True, False, True],
            ),
            (
                6,
                [[2, 4, 3], [5, 3, 20], [4, 0, 1], [1, 3, 6], [2, 3, 16], [5, 4, 13]],
                [[1, 2, 5], [4, 5, 3], [0, 2, 2], [3, 2, 12], [2, 4, 10], [2, 4, 19]],
                [False, False, False, False, True, True],
            ),
            (
                8,
                [
                    [0, 4, 9],
                    [7, 1, 20],
                    [7, 0, 19],
                    [3, 1, 7],
                    [1, 7, 15],
                    [1, 6, 1],
                    [0, 1, 7],
                    [3, 6, 20],
                ],
                [[4, 5, 19], [5, 7, 18], [0, 2, 8], [6, 7, 17], [6, 1, 5], [6, 4, 10]],
                [False, False, False, True, True, True],
            ),
            (
                10,
                [
                    [6, 4, 9],
                    [8, 6, 11],
                    [8, 0, 8],
                    [8, 6, 3],
                    [3, 2, 19],
                    [6, 5, 20],
                    [6, 8, 2],
                    [4, 1, 3],
                    [1, 7, 11],
                    [2, 3, 20],
                ],
                [[5, 8, 6], [4, 3, 17], [4, 5, 3], [2, 9, 12], [9, 7, 19], [2, 7, 15]],
                [False, False, False, False, False, False],
            ),
        ],
    )
    def test_distance_limited_paths_exist(
        self, n: int, edge_list: list[list[int]], queries: list[list[int]], expected: list[bool]
    ):
        result = run_distance_limited_paths_exist(Solution, n, edge_list, queries)
        assert_distance_limited_paths_exist(result, expected)

    @pytest.mark.parametrize(
        "n, edge_list, queries, expected",
        [
            pytest.param(
                100000,
                [[i, i + 1, i + 1] for i in range(99999)],
                [[0, 99999, 100000], [0, 99999, 99999], [99999, 0, 10**9]],
                [True, False, True],
                id="long-chain",
            ),
            pytest.param(
                100000,
                [[0, i, 5] for i in range(1, 100000)],
                [[1, i, 5 + i % 2] for i in range(2, 100000)],
                [i % 2 == 1 for i in range(2, 100000)],
                id="big-star",
            ),
        ],
    )
    def test_distance_limited_paths_exist_near_limits(
        self, n: int, edge_list: list[list[int]], queries: list[list[int]], expected: list[bool]
    ):
        result = run_distance_limited_paths_exist(Solution, n, edge_list, queries)
        assert_distance_limited_paths_exist(result, expected)
