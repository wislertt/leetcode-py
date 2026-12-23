import pytest

from leetcode_py import logged_test

from .helpers import assert_longest_common_subpath, run_longest_common_subpath
from .solution import Solution


class TestLongestCommonSubpath:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, paths, expected",
        [
            (5, [[0, 1, 2, 3, 4], [2, 3, 4], [4, 0, 1, 2, 3]], 2),
            (3, [[0], [1], [2]], 0),
            (5, [[0, 1, 2, 3, 4], [4, 3, 2, 1, 0]], 1),
            (1, [[0], [0]], 1),
            (2, [[0, 1, 0, 1, 0], [1, 0, 1, 0, 1]], 4),
            (4, [[0, 1, 2, 3], [0, 1, 2, 3]], 4),
            (6, [[0, 1, 2, 3, 4, 5], [3, 4, 5, 0, 1, 2], [1, 2, 3, 4]], 2),
            (8, [[0, 1, 2, 3, 4, 5, 6, 7], [2, 3, 4, 5]], 4),
            (3, [[0, 1, 2], [0, 1], [1, 2]], 1),
            (4, [[0, 1, 2, 1, 2, 3], [1, 2, 1, 2], [3, 1, 2, 1, 0]], 3),
            (2, [[1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1], [0, 1, 0, 1, 0, 1, 0, 1]], 8),
            (
                3,
                [
                    [1, 2, 0, 2, 0, 2, 1, 0, 1],
                    [2, 0, 2, 1, 2, 0, 2, 0, 1, 0, 1, 0, 1, 0],
                    [0, 2, 0, 2, 1, 0, 2, 0, 2, 1, 2, 1, 0, 1],
                ],
                4,
            ),
            (
                3,
                [
                    [0, 1, 0, 2, 0, 2, 0, 2, 1, 0, 2, 0, 2, 1, 2, 1],
                    [2, 1, 0, 1, 0, 1, 0, 1, 2, 0, 1, 2, 1, 0, 2, 0, 2],
                    [1, 0, 2, 0, 2, 0, 1, 2, 0, 2, 1, 2, 0, 2, 1, 2, 0, 2, 1],
                    [2, 1, 2, 1, 2, 1, 0, 1, 2, 0, 1, 2, 0, 2, 0, 1, 0],
                ],
                3,
            ),
            (
                5,
                [
                    [3, 2, 4, 1, 4, 0, 4, 3, 0, 2, 0, 4, 2, 1, 0, 2, 4, 2, 0],
                    [2, 4, 0, 1, 3, 2, 3, 2, 3, 1, 4, 0, 1, 4, 0, 4, 3, 0],
                    [0, 3, 4, 0, 1, 0, 3, 2, 0, 4, 2, 0, 1, 0, 1, 0, 1, 4, 1, 4, 3],
                ],
                2,
            ),
            (
                4,
                [
                    [
                        2,
                        3,
                        2,
                        3,
                        0,
                        2,
                        0,
                        3,
                        0,
                        1,
                        3,
                        1,
                        0,
                        2,
                        1,
                        0,
                        3,
                        1,
                        0,
                        3,
                        0,
                        3,
                        2,
                        1,
                        2,
                        1,
                        3,
                        1,
                        3,
                    ],
                    [2, 0, 2, 3, 0, 3, 0, 3, 0, 3, 1, 2, 1, 3, 2, 1, 2, 3, 0, 2, 1],
                ],
                4,
            ),
            (
                10,
                [
                    [9, 5, 7, 4, 5, 6, 8, 2, 6, 0, 3],
                    [7, 3, 2, 1, 0, 2, 5, 1, 7, 3, 0, 4],
                    [4, 8, 2, 9, 6, 3, 4, 9, 2, 1, 8, 2, 9, 6, 5, 9, 4, 0],
                    [8, 7, 1, 4, 1, 5, 8, 9, 4, 1, 4, 6],
                    [8, 7, 2, 4, 8, 9, 6, 5, 9, 8],
                ],
                1,
            ),
        ],
    )
    def test_longest_common_subpath(self, n: int, paths: list[list[int]], expected: int):
        result = run_longest_common_subpath(Solution, n, paths)
        assert_longest_common_subpath(result, expected)

    @pytest.mark.parametrize(
        "n, paths, expected",
        [
            (100000, [list(range(50000)), list(range(50000))], 50000),
            (100000, [list(range(50000)), list(range(50000, 100000))], 0),
            (2, [[0, 1] * 25000, [1, 0] * 25000], 49999),
            (2, [[0, 1] for _ in range(50000)], 2),
            (100000, [list(range(99999)), [99998]], 1),
            (100000, [list(range(60000)), list(range(20000, 60000))], 40000),
        ],
    )
    def test_longest_common_subpath_near_limits(
        self, n: int, paths: list[list[int]], expected: int
    ):
        result = run_longest_common_subpath(Solution, n, paths)
        assert_longest_common_subpath(result, expected)
