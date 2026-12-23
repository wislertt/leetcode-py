import pytest

from leetcode_py import logged_test

from .helpers import assert_count_restricted_paths, run_count_restricted_paths
from .solution import Solution


class TestNumberOfRestrictedPathsFromFirstToLastNode:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, edges, expected",
        [
            (5, [[1, 2, 3], [1, 3, 3], [2, 3, 1], [1, 4, 2], [5, 2, 2], [3, 5, 1], [5, 4, 10]], 3),
            (
                7,
                [
                    [1, 3, 1],
                    [4, 1, 2],
                    [7, 3, 4],
                    [2, 5, 3],
                    [5, 6, 1],
                    [6, 7, 2],
                    [7, 5, 3],
                    [2, 6, 4],
                ],
                1,
            ),
            (1, [], 1),
            (2, [[1, 2, 1]], 1),
            (2, [[2, 1, 100000]], 1),
            (3, [[1, 2, 1], [2, 3, 1]], 1),
            (3, [[1, 2, 1], [2, 3, 1], [1, 3, 2]], 2),
            (3, [[1, 2, 1], [1, 3, 1], [2, 3, 1]], 1),
            (3, [[1, 3, 1], [3, 2, 5]], 1),
            (4, [[1, 2, 1], [1, 3, 1], [2, 4, 1], [3, 4, 1]], 2),
            (4, [[1, 2, 1], [2, 3, 1], [3, 4, 1], [1, 3, 2], [2, 4, 2], [1, 4, 3]], 4),
            (4, [[1, 2, 1], [2, 3, 3], [2, 4, 2], [1, 3, 3], [1, 4, 4]], 2),
            (
                5,
                [
                    [1, 2, 2],
                    [2, 3, 1],
                    [1, 4, 3],
                    [3, 5, 1],
                    [1, 3, 2],
                    [1, 5, 1],
                    [2, 4, 3],
                    [2, 5, 4],
                    [3, 4, 2],
                ],
                1,
            ),
            (
                6,
                [
                    [1, 2, 2],
                    [2, 3, 1],
                    [2, 4, 3],
                    [1, 5, 2],
                    [5, 6, 2],
                    [1, 3, 3],
                    [1, 6, 1],
                    [2, 5, 3],
                    [2, 6, 3],
                    [3, 5, 3],
                ],
                1,
            ),
            (
                7,
                [
                    [1, 2, 1],
                    [1, 3, 3],
                    [1, 4, 2],
                    [1, 5, 2],
                    [1, 6, 2],
                    [2, 7, 3],
                    [1, 7, 2],
                    [2, 3, 1],
                    [2, 4, 1],
                    [2, 6, 3],
                    [3, 6, 3],
                    [4, 5, 4],
                    [4, 6, 3],
                    [4, 7, 4],
                    [5, 6, 3],
                    [6, 7, 2],
                ],
                1,
            ),
            (
                8,
                [
                    [1, 2, 3],
                    [1, 3, 3],
                    [3, 4, 2],
                    [3, 5, 1],
                    [2, 6, 1],
                    [4, 7, 2],
                    [5, 8, 4],
                    [1, 5, 4],
                    [1, 6, 2],
                    [1, 8, 3],
                    [2, 8, 2],
                    [3, 6, 3],
                    [3, 8, 1],
                    [4, 5, 2],
                    [4, 6, 3],
                    [5, 6, 4],
                    [5, 7, 1],
                    [6, 7, 1],
                    [6, 8, 1],
                    [7, 8, 3],
                ],
                8,
            ),
            (
                9,
                [
                    [1, 2, 3],
                    [1, 3, 1],
                    [1, 4, 3],
                    [2, 5, 3],
                    [2, 6, 4],
                    [6, 7, 2],
                    [3, 8, 4],
                    [2, 9, 4],
                    [1, 6, 3],
                    [1, 8, 3],
                    [1, 9, 2],
                    [2, 3, 1],
                    [2, 7, 1],
                    [2, 8, 2],
                    [3, 4, 3],
                    [4, 8, 3],
                    [4, 9, 3],
                    [5, 7, 3],
                    [5, 9, 2],
                    [7, 8, 3],
                ],
                1,
            ),
        ],
    )
    def test_count_restricted_paths(self, n: int, edges: list[list[int]], expected: int):
        result = run_count_restricted_paths(Solution, n, edges)
        assert_count_restricted_paths(result, expected)

    @pytest.mark.parametrize(
        "n, edges, expected",
        [
            pytest.param(20000, [[i, i + 1, 100000] for i in range(1, 20000)], 1, id="long-chain"),
            pytest.param(
                20000,
                [[i, i + 1, 1] for i in range(1, 20000)] + [[i, i + 2, 2] for i in range(1, 19999)],
                988094463,
                id="many-paths-modulo",
            ),
            pytest.param(
                20000, [[i, 20000, 7] for i in range(1, 20000)], 1, id="star-at-last-node"
            ),
        ],
    )
    def test_count_restricted_paths_near_limits(
        self, n: int, edges: list[list[int]], expected: int
    ):
        result = run_count_restricted_paths(Solution, n, edges)
        assert_count_restricted_paths(result, expected)
