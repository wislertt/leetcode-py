import pytest

from leetcode_py import logged_test

from .helpers import assert_min_trio_degree, run_min_trio_degree
from .solution import Solution


class TestMinimumDegreeOfAConnectedTrioInAGraph:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, edges, expected",
        [
            (6, [[1, 2], [1, 3], [3, 2], [4, 1], [5, 2], [3, 6]], 3),
            (7, [[1, 3], [4, 1], [4, 3], [2, 5], [5, 6], [6, 7], [7, 5], [2, 6]], 0),
            (2, [[1, 2]], -1),
            (3, [[1, 2], [2, 3], [3, 1]], 0),
            (3, [[1, 2], [2, 3]], -1),
            (4, [[1, 2], [2, 3], [3, 4], [4, 1]], -1),
            (4, [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]], 3),
            (5, [[1, 2], [1, 3], [1, 4], [1, 5]], -1),
            (6, [[1, 2], [2, 3], [3, 1], [4, 5], [5, 6], [6, 4], [1, 4]], 1),
            (4, [[2, 1], [3, 2], [1, 3], [4, 3]], 1),
            (5, [[1, 2], [1, 3], [1, 5], [2, 4], [2, 5], [3, 4]], 2),
            (6, [[1, 2], [1, 3], [1, 5], [1, 6], [2, 4], [3, 4], [3, 6], [4, 5], [5, 6]], 4),
            (
                7,
                [
                    [1, 2],
                    [1, 3],
                    [1, 4],
                    [1, 6],
                    [2, 4],
                    [2, 5],
                    [2, 6],
                    [2, 7],
                    [3, 6],
                    [3, 7],
                    [4, 6],
                    [5, 7],
                    [6, 7],
                ],
                5,
            ),
            (
                8,
                [
                    [1, 2],
                    [1, 7],
                    [1, 8],
                    [2, 4],
                    [2, 5],
                    [2, 8],
                    [3, 5],
                    [3, 8],
                    [4, 5],
                    [4, 8],
                    [5, 8],
                    [7, 8],
                ],
                5,
            ),
        ],
    )
    def test_min_trio_degree(self, n: int, edges: list[list[int]], expected: int):
        result = run_min_trio_degree(Solution, n, edges)
        assert_min_trio_degree(result, expected)

    @pytest.mark.parametrize(
        "n, edges, expected",
        [
            pytest.param(
                400, [[i, j] for i in range(1, 401) for j in range(i + 1, 401)], 1191, id="complete"
            ),
            pytest.param(
                400, [[i, j] for i in range(1, 201) for j in range(201, 401)], -1, id="bipartite"
            ),
            pytest.param(
                400, [[i, i + 1] for i in range(1, 400)] + [[1, 3]], 1, id="path-with-one-trio"
            ),
        ],
    )
    def test_min_trio_degree_near_limits(self, n: int, edges: list[list[int]], expected: int):
        result = run_min_trio_degree(Solution, n, edges)
        assert_min_trio_degree(result, expected)
