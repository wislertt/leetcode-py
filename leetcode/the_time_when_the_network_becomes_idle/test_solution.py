import pytest

from leetcode_py import logged_test

from .helpers import assert_network_becomes_idle, run_network_becomes_idle
from .solution import Solution


class TestTheTimeWhenTheNetworkBecomesIdle:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "edges, patience, expected",
        [
            ([[0, 1], [1, 2]], [0, 2, 1], 8),
            ([[0, 1], [0, 2], [1, 2]], [0, 10, 10], 3),
            ([[0, 1]], [0, 1], 4),
            ([[1, 0]], [0, 2], 3),
            ([[0, 1]], [0, 100000], 3),
            ([[0, 1], [1, 2], [2, 3]], [0, 1, 1, 1], 12),
            ([[0, 1], [1, 2], [2, 3]], [0, 2, 4, 6], 7),
            ([[0, 1], [0, 2], [0, 3], [0, 4]], [0, 1, 2, 3, 4], 4),
            ([[3, 2], [2, 1], [1, 0]], [0, 5, 3, 2], 11),
            ([[0, 1], [0, 2], [2, 3], [2, 4]], [0, 6, 5, 6, 1], 8),
            ([[0, 1], [0, 2], [1, 3], [1, 4], [4, 5]], [0, 5, 4, 6, 5, 4], 11),
            (
                [[0, 1], [0, 2], [1, 3], [3, 4], [2, 5], [5, 6], [3, 0], [4, 6]],
                [0, 4, 1, 4, 6, 5, 4],
                11,
            ),
            (
                [[0, 1], [0, 2], [2, 3], [3, 4], [1, 5], [2, 6], [1, 7], [5, 7], [1, 4], [7, 0]],
                [0, 2, 5, 5, 2, 6, 6, 4],
                7,
            ),
            (
                [
                    [0, 1],
                    [0, 2],
                    [0, 3],
                    [2, 4],
                    [1, 5],
                    [2, 6],
                    [4, 7],
                    [0, 8],
                    [8, 6],
                    [3, 7],
                    [4, 5],
                ],
                [0, 5, 5, 6, 2, 2, 2, 1, 6],
                8,
            ),
            (
                [
                    [0, 1],
                    [0, 2],
                    [0, 3],
                    [2, 4],
                    [0, 5],
                    [4, 6],
                    [1, 7],
                    [7, 8],
                    [1, 9],
                    [5, 7],
                    [0, 9],
                    [1, 6],
                    [9, 3],
                    [9, 2],
                ],
                [0, 4, 3, 6, 5, 3, 5, 1, 4, 3],
                11,
            ),
        ],
    )
    def test_network_becomes_idle(self, edges: list[list[int]], patience: list[int], expected: int):
        result = run_network_becomes_idle(Solution, edges, patience)
        assert_network_becomes_idle(result, expected)

    @pytest.mark.parametrize(
        "edges, patience, expected",
        [
            pytest.param(
                [[i, i + 1] for i in range(99999)], [0] + [1] * 99999, 399996, id="path-patience-1"
            ),
            pytest.param(
                [[i, i + 1] for i in range(99999)],
                [0] + [100000] * 99999,
                299999,
                id="path-patience-max",
            ),
            pytest.param([[0, i] for i in range(1, 100000)], [0] + [1] * 99999, 4, id="star"),
            pytest.param(
                [[i, j] for i in range(447) for j in range(i)],
                [0] + [100000] * 446,
                3,
                id="complete-graph",
            ),
        ],
    )
    def test_network_becomes_idle_near_limits(
        self, edges: list[list[int]], patience: list[int], expected: int
    ):
        result = run_network_becomes_idle(Solution, edges, patience)
        assert_network_becomes_idle(result, expected)
