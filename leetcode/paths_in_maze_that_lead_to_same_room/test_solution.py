import pytest

from leetcode_py import logged_test

from .helpers import assert_number_of_paths, run_number_of_paths
from .solution import Solution


class TestPathsInMazeThatLeadToSameRoom:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, corridors, expected",
        [
            (5, [[1, 2], [5, 2], [4, 1], [2, 4], [3, 1], [3, 4]], 2),
            (4, [[1, 2], [3, 4]], 0),
            (2, [[1, 2]], 0),
            (3, [[1, 2], [2, 3]], 0),
            (3, [[1, 2], [2, 3], [3, 1]], 1),
            (4, [[1, 2], [2, 3], [3, 4], [4, 1]], 0),
            (4, [[1, 2], [2, 3], [3, 4], [4, 1], [1, 3]], 2),
            (4, [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]], 4),
            (6, [[1, 2], [2, 3], [3, 1], [4, 5], [5, 6], [6, 4]], 2),
            (5, [[1, 2], [2, 3], [3, 1], [1, 4], [4, 5], [5, 1]], 2),
            (1000, [[998, 999], [999, 1000], [1000, 998]], 1),
            (6, [[4, 1], [4, 3], [4, 5], [1, 3], [6, 1], [3, 6], [5, 2], [2, 6], [1, 5]], 3),
            (
                7,
                [
                    [3, 1],
                    [4, 1],
                    [7, 5],
                    [4, 3],
                    [1, 7],
                    [6, 2],
                    [6, 1],
                    [5, 4],
                    [5, 1],
                    [3, 6],
                    [2, 1],
                    [7, 4],
                    [5, 6],
                    [3, 2],
                ],
                10,
            ),
            (
                8,
                [
                    [3, 2],
                    [5, 4],
                    [3, 8],
                    [6, 1],
                    [2, 7],
                    [4, 6],
                    [6, 3],
                    [4, 7],
                    [6, 8],
                    [4, 1],
                    [1, 2],
                    [8, 4],
                    [2, 4],
                    [7, 3],
                    [5, 1],
                    [3, 4],
                    [7, 5],
                    [8, 7],
                ],
                14,
            ),
        ],
    )
    def test_number_of_paths(self, n: int, corridors: list[list[int]], expected: int):
        result = run_number_of_paths(Solution, n, corridors)
        assert_number_of_paths(result, expected)

    @pytest.mark.parametrize(
        "n, corridors, expected",
        [
            pytest.param(
                316, [[i, j] for i in range(1, 317) for j in range(i + 1, 317)], 5209260, id="dense"
            ),
            pytest.param(1000, [[1, i] for i in range(2, 1001)], 0, id="star"),
            pytest.param(
                446, [[i, j] for i in range(1, 224) for j in range(224, 447)], 0, id="bipartite"
            ),
            pytest.param(
                1000,
                [[1, i] for i in range(2, 1001)] + [[i, i + 1] for i in range(2, 1000)],
                998,
                id="fan",
            ),
        ],
    )
    def test_number_of_paths_near_limits(self, n: int, corridors: list[list[int]], expected: int):
        result = run_number_of_paths(Solution, n, corridors)
        assert_number_of_paths(result, expected)
