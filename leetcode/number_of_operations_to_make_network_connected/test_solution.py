import pytest

from leetcode_py import logged_test

from .helpers import assert_make_connected, run_make_connected
from .solution import Solution


class TestNumberOfOperationsToMakeNetworkConnected:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, connections, expected",
        [
            (4, [[0, 1], [0, 2], [1, 2]], 1),
            (6, [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3]], 2),
            (6, [[0, 1], [0, 2], [0, 3], [1, 2]], -1),
            (2, [[0, 1]], 0),
            (2, [[1, 0]], 0),
            (3, [[0, 1]], -1),
            (3, [[2, 0], [1, 2]], 0),
            (4, [[0, 1], [1, 2], [2, 0]], 1),
            (5, [[0, 1], [0, 2], [3, 4], [2, 3]], 0),
            (6, [[0, 1], [1, 2], [2, 0], [3, 4], [4, 5], [5, 3]], 1),
            (8, [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3], [4, 5]], 3),
            (8, [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3], [4, 5], [6, 7]], 2),
            (7, [[2, 5], [3, 4], [0, 6], [1, 2], [4, 5], [0, 1]], 0),
            (
                9,
                [[1, 6], [0, 7], [3, 6], [4, 7], [2, 4], [6, 7], [0, 3], [0, 6], [1, 2], [2, 8]],
                1,
            ),
            (
                12,
                [
                    [0, 8],
                    [8, 9],
                    [6, 11],
                    [1, 5],
                    [7, 9],
                    [1, 9],
                    [8, 10],
                    [4, 9],
                    [2, 5],
                    [1, 10],
                    [0, 9],
                ],
                2,
            ),
            (
                15,
                [
                    [9, 11],
                    [9, 12],
                    [4, 7],
                    [2, 6],
                    [7, 11],
                    [0, 9],
                    [1, 8],
                    [7, 14],
                    [5, 13],
                    [13, 14],
                    [1, 7],
                    [3, 10],
                    [12, 14],
                    [9, 10],
                    [6, 12],
                    [6, 14],
                ],
                0,
            ),
        ],
    )
    def test_make_connected(self, n: int, connections: list[list[int]], expected: int):
        result = run_make_connected(Solution, n, connections)
        assert_make_connected(result, expected)

    @pytest.mark.parametrize(
        "n, connections, expected",
        [
            pytest.param(100000, [[i, i + 1] for i in range(99999)], 0, id="long-chain"),
            pytest.param(100000, [[i, i + 1] for i in range(99998)], -1, id="one-cable-short"),
            pytest.param(100000, [[0, i] for i in range(1, 100000)], 0, id="star"),
            pytest.param(
                50000,
                [[i, j] for i in range(447) for j in range(i)],
                49553,
                id="clique-and-isolated",
            ),
            pytest.param(
                75000,
                [[i, i - i % 3 + (i + 1) % 3] for i in range(75000)]
                + [[i, i + 3] for i in range(0, 74997, 3)],
                0,
                id="linked-triangles",
            ),
        ],
    )
    def test_make_connected_near_limits(self, n: int, connections: list[list[int]], expected: int):
        result = run_make_connected(Solution, n, connections)
        assert_make_connected(result, expected)
