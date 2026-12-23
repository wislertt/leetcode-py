import pytest

from leetcode_py import logged_test

from .helpers import assert_get_ancestors, run_get_ancestors
from .solution import Solution


class TestAllAncestorsOfANodeInADirectedAcyclicGraph:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, edges, expected",
        [
            (
                8,
                [[0, 3], [0, 4], [1, 3], [2, 4], [2, 7], [3, 5], [3, 6], [3, 7], [4, 6]],
                [[], [], [], [0, 1], [0, 2], [0, 1, 3], [0, 1, 2, 3, 4], [0, 1, 2, 3]],
            ),
            (
                5,
                [[0, 1], [0, 2], [0, 3], [0, 4], [1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]],
                [[], [0], [0, 1], [0, 1, 2], [0, 1, 2, 3]],
            ),
            (1, [], [[]]),
            (2, [], [[], []]),
            (2, [[1, 0]], [[1], []]),
            (4, [[0, 1], [1, 2], [2, 3]], [[], [0], [0, 1], [0, 1, 2]]),
            (4, [[3, 2], [2, 1], [1, 0]], [[1, 2, 3], [2, 3], [3], []]),
            (4, [[0, 1], [0, 2], [1, 3], [2, 3]], [[], [0], [0], [0, 1, 2]]),
            (5, [[0, 4], [1, 4], [2, 4], [3, 4]], [[], [], [], [], [0, 1, 2, 3]]),
            (5, [[4, 0], [4, 1], [4, 2], [4, 3]], [[4], [4], [4], [4], []]),
            (6, [[0, 1], [2, 3], [4, 5]], [[], [0], [], [2], [], [4]]),
            (
                5,
                [[1, 4], [0, 3], [1, 0], [1, 3], [2, 1], [0, 4]],
                [[1, 2], [2], [], [0, 1, 2], [0, 1, 2]],
            ),
            (
                6,
                [[1, 3], [3, 4], [5, 3], [0, 4], [1, 2], [5, 2], [1, 0]],
                [[1], [], [1, 5], [1, 5], [0, 1, 3, 5], []],
            ),
            (
                7,
                [[3, 5], [3, 4], [5, 0], [2, 4], [3, 0], [2, 1], [1, 4], [2, 6]],
                [[3, 5], [2], [], [], [1, 2, 3], [3], [2]],
            ),
        ],
    )
    def test_get_ancestors(self, n: int, edges: list[list[int]], expected: list[list[int]]):
        result = run_get_ancestors(Solution, n, edges)
        assert_get_ancestors(result, expected)

    @pytest.mark.parametrize(
        "n, edges, expected",
        [
            (1000, [[i, i + 1] for i in range(999)], [list(range(i)) for i in range(1000)]),
            (1000, [[i, 999] for i in range(999)], [*[[] for _ in range(999)], list(range(999))]),
        ],
    )
    def test_get_ancestors_near_limits(
        self, n: int, edges: list[list[int]], expected: list[list[int]]
    ):
        result = run_get_ancestors(Solution, n, edges)
        assert_get_ancestors(result, expected)
