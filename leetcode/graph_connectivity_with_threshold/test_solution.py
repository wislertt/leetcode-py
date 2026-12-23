import pytest

from leetcode_py import logged_test

from .helpers import assert_are_connected, run_are_connected
from .solution import Solution


class TestGraphConnectivityWithThreshold:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, threshold, queries, expected",
        [
            (6, 2, [[1, 4], [2, 5], [3, 6]], [False, False, True]),
            (6, 0, [[4, 5], [3, 4], [3, 2], [2, 6], [1, 3]], [True, True, True, True, True]),
            (5, 1, [[4, 5], [4, 5], [3, 2], [2, 3], [3, 4]], [False, False, False, False, False]),
            (2, 0, [[1, 2]], [True]),
            (2, 1, [[1, 2]], [False]),
            (2, 2, [[2, 1]], [False]),
            (
                10,
                1,
                [[1, 2], [2, 3], [6, 9], [5, 10], [7, 2], [9, 10]],
                [False, True, True, True, False, True],
            ),
            (
                12,
                2,
                [[3, 4], [4, 6], [8, 12], [5, 10], [9, 8], [11, 1]],
                [True, True, True, True, True, False],
            ),
            (
                12,
                3,
                [[4, 8], [4, 12], [8, 12], [5, 10], [6, 12], [3, 9]],
                [True, True, True, True, True, False],
            ),
            (
                30,
                4,
                [[5, 30], [6, 30], [10, 12], [25, 18], [14, 21], [7, 28]],
                [True, True, True, True, True, True],
            ),
            (
                30,
                9,
                [[10, 20], [20, 30], [10, 30], [11, 22], [9, 18], [15, 30]],
                [True, True, True, True, False, True],
            ),
            (20, 10, [[10, 20], [11, 12], [19, 1]], [False, False, False]),
            (
                50,
                5,
                [[6, 50], [14, 49], [33, 44], [1, 50], [26, 39], [45, 32]],
                [True, True, True, False, True, True],
            ),
        ],
    )
    def test_are_connected(
        self, n: int, threshold: int, queries: list[list[int]], expected: list[bool]
    ):
        result = run_are_connected(Solution, n, threshold, queries)
        assert_are_connected(result, expected)

    @pytest.mark.parametrize(
        "n, threshold, queries, expected",
        [
            (10000, 0, [[1, 10000], [9973, 2]] * 50000, [True] * 100000),
            (10000, 1, [[2, 10000], [9973, 2]] * 50000, [True, False] * 50000),
            (10000, 4999, [[5000, 10000], [4999, 9998]] * 50000, [True, False] * 50000),
            (10000, 10000, [[5000, 10000], [1, 2]] * 50000, [False] * 100000),
        ],
    )
    def test_are_connected_near_limits(
        self, n: int, threshold: int, queries: list[list[int]], expected: list[bool]
    ):
        result = run_are_connected(Solution, n, threshold, queries)
        assert_are_connected(result, expected)
