import pytest

from leetcode_py import logged_test

from .helpers import assert_maximal_network_rank, run_maximal_network_rank
from .solution import Solution


class TestMaximalNetworkRank:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, roads, expected",
        [
            (4, [[0, 1], [0, 3], [1, 2], [1, 3]], 4),
            (5, [[0, 1], [0, 3], [1, 2], [1, 3], [2, 3], [2, 4]], 5),
            (8, [[0, 1], [1, 2], [2, 3], [2, 4], [5, 6], [5, 7]], 5),
            (2, [], 0),
            (2, [[1, 0]], 1),
            (3, [], 0),
            (3, [[0, 1], [1, 2], [2, 0]], 3),
            (5, [[0, 1], [0, 2], [0, 3], [0, 4]], 4),
            (6, [[0, 1], [0, 2], [3, 4], [3, 5]], 4),
            (6, [[0, 1], [0, 2], [0, 3], [1, 4], [1, 5]], 5),
            (4, [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]], 5),
            (100, [], 0),
            (7, [[2, 3], [1, 5], [3, 5], [1, 4], [1, 3], [0, 1], [3, 4]], 7),
            (9, [[3, 6], [6, 7], [1, 4], [0, 4], [3, 7], [1, 7], [0, 7], [3, 8], [0, 6]], 6),
            (
                12,
                [
                    [4, 5],
                    [1, 2],
                    [7, 8],
                    [0, 8],
                    [7, 11],
                    [3, 9],
                    [2, 11],
                    [9, 10],
                    [5, 9],
                    [5, 7],
                    [5, 6],
                    [0, 11],
                ],
                7,
            ),
        ],
    )
    def test_maximal_network_rank(self, n: int, roads: list[list[int]], expected: int):
        result = run_maximal_network_rank(Solution, n, roads)
        assert_maximal_network_rank(result, expected)

    @pytest.mark.parametrize(
        "n, roads, expected",
        [
            (100, [[a, b] for a in range(100) for b in range(a + 1, 100)], 197),
            (100, [[0, b] for b in range(1, 100)], 99),
            (100, [[a, a + 1] for a in range(99)], 4),
        ],
    )
    def test_maximal_network_rank_near_limits(self, n: int, roads: list[list[int]], expected: int):
        result = run_maximal_network_rank(Solution, n, roads)
        assert_maximal_network_rank(result, expected)
