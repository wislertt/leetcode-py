import pytest

from leetcode_py import logged_test

from .helpers import assert_critical_connections, run_critical_connections
from .solution import Solution


class TestCriticalConnectionsInANetwork:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, connections, expected",
        [
            (4, [[0, 1], [1, 2], [2, 0], [1, 3]], [[1, 3]]),
            (2, [[0, 1]], [[0, 1]]),
            (2, [[1, 0]], [[1, 0]]),
            (3, [[0, 1], [1, 2]], [[0, 1], [1, 2]]),
            (3, [[0, 1], [1, 2], [2, 0]], []),
            (5, [[0, 1], [0, 2], [0, 3], [0, 4]], [[0, 1], [0, 2], [0, 3], [0, 4]]),
            (4, [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]], []),
            (6, [[0, 1], [1, 2], [2, 0], [1, 3], [3, 4], [4, 5], [5, 3]], [[1, 3]]),
            (5, [[0, 1], [1, 2], [2, 0], [2, 3], [3, 4], [4, 2]], []),
            (6, [[5, 4], [4, 3], [3, 2], [2, 1], [1, 0], [0, 3]], [[5, 4], [4, 3]]),
            (7, [[3, 4], [4, 1], [2, 6], [3, 2], [1, 6], [0, 2], [5, 6]], [[0, 2], [5, 6]]),
            (
                8,
                [[6, 4], [5, 3], [3, 1], [2, 4], [6, 1], [5, 2], [7, 0], [4, 1], [0, 1]],
                [[7, 0], [0, 1]],
            ),
            (
                9,
                [
                    [6, 8],
                    [2, 1],
                    [7, 1],
                    [7, 4],
                    [4, 2],
                    [5, 1],
                    [7, 2],
                    [8, 7],
                    [1, 8],
                    [3, 2],
                    [0, 2],
                ],
                [[6, 8], [5, 1], [3, 2], [0, 2]],
            ),
            (
                10,
                [
                    [6, 3],
                    [5, 4],
                    [1, 5],
                    [7, 5],
                    [9, 6],
                    [9, 1],
                    [8, 9],
                    [7, 4],
                    [0, 3],
                    [2, 4],
                    [8, 2],
                    [4, 3],
                ],
                [[0, 3]],
            ),
            (
                12,
                [
                    [2, 1],
                    [5, 1],
                    [10, 11],
                    [8, 10],
                    [9, 10],
                    [1, 8],
                    [6, 5],
                    [8, 0],
                    [0, 11],
                    [7, 0],
                    [3, 2],
                    [5, 0],
                    [3, 11],
                    [4, 11],
                    [2, 0],
                ],
                [[9, 10], [6, 5], [7, 0], [4, 11]],
            ),
        ],
    )
    def test_critical_connections(
        self, n: int, connections: list[list[int]], expected: list[list[int]]
    ):
        result = run_critical_connections(Solution, n, connections)
        assert_critical_connections(result, expected)

    @pytest.mark.parametrize(
        "n, connections, expected",
        [
            (100000, [[i, i + 1] for i in range(99999)], [[i, i + 1] for i in range(99999)]),
            (100000, [[i, (i + 1) % 100000] for i in range(100000)], []),
            (100000, [[0, i] for i in range(1, 100000)], [[0, i] for i in range(1, 100000)]),
            (447, [[i, j] for i in range(447) for j in range(i)], []),
            (
                75000,
                [[i, i - i % 3 + (i + 1) % 3] for i in range(75000)]
                + [[i, i + 1] for i in range(2, 74999, 3)],
                [[i, i + 1] for i in range(2, 74999, 3)],
            ),
        ],
    )
    def test_critical_connections_near_limits(
        self, n: int, connections: list[list[int]], expected: list[list[int]]
    ):
        result = run_critical_connections(Solution, n, connections)
        assert_critical_connections(result, expected)
