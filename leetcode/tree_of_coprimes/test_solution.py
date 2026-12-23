import math

import pytest

from leetcode_py import logged_test

from .helpers import assert_get_coprimes, run_get_coprimes
from .solution import Solution


class TestTreeOfCoprimes:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, edges, expected",
        [
            ([2, 3, 3, 2], [[0, 1], [1, 2], [1, 3]], [-1, 0, 0, 1]),
            (
                [5, 6, 10, 2, 3, 6, 15],
                [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [2, 6]],
                [-1, 0, -1, 0, 0, 0, -1],
            ),
            ([7], [], [-1]),
            ([1, 1], [[0, 1]], [-1, 0]),
            ([2, 4], [[1, 0]], [-1, -1]),
            ([1, 1, 1, 1, 1], [[0, 1], [1, 2], [2, 3], [3, 4]], [-1, 0, 1, 2, 3]),
            ([6, 10, 15, 30, 6], [[0, 1], [1, 2], [2, 3], [3, 4]], [-1, -1, -1, -1, -1]),
            ([50, 49, 48, 47, 46], [[4, 3], [3, 2], [2, 1], [1, 0]], [-1, 0, 1, 2, 3]),
            ([3, 2, 4, 8, 16, 9], [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], [-1, 0, 0, 0, 0, 4]),
            ([2, 3, 5, 7, 11, 13], [[5, 0], [0, 4], [4, 1], [1, 3], [3, 2]], [-1, 4, 3, 1, 0, 0]),
            ([4, 9, 25, 6, 35, 1], [[0, 3], [3, 1], [0, 4], [4, 2], [2, 5]], [-1, 0, 0, -1, 0, 2]),
            ([2, 3, 2, 4], [[0, 1], [0, 2], [2, 3]], [-1, 0, -1, -1]),
            (
                [6, 10, 49, 25, 10, 2, 3, 50],
                [[2, 0], [1, 0], [4, 5], [3, 1], [4, 6], [2, 4], [2, 7]],
                [-1, -1, 0, 0, 2, 2, 4, 2],
            ),
            (
                [3, 25, 6, 3, 1, 49, 15, 15, 15, 50],
                [[2, 3], [5, 2], [1, 0], [8, 9], [8, 1], [2, 4], [5, 6], [7, 5], [2, 1]],
                [-1, 0, 1, 1, 2, 2, 5, 5, -1, 0],
            ),
            (
                [3, 2, 49, 2, 2, 3, 1, 3, 3, 1, 15, 3],
                [
                    [9, 7],
                    [1, 0],
                    [6, 3],
                    [10, 4],
                    [3, 0],
                    [2, 0],
                    [2, 11],
                    [7, 6],
                    [4, 0],
                    [6, 8],
                    [5, 0],
                ],
                [-1, 0, 0, 0, 0, -1, 3, 6, 6, 7, 4, 2],
            ),
        ],
    )
    def test_get_coprimes(self, nums: list[int], edges: list[list[int]], expected: list[int]):
        result = run_get_coprimes(Solution, nums, edges)
        assert_get_coprimes(result, expected)

    @pytest.mark.parametrize(
        "nums, edges, expected",
        [
            ([1] * 100000, [[i, i + 1] for i in range(99999)], [-1, *range(99999)]),
            ([2] * 100000, [[i, i + 1] for i in range(99999)], [-1] * 100000),
            ([1] + [50] * 99999, [[i, i + 1] for i in range(99999)], [-1] + [0] * 99999),
            ([2, 3] * 50000, [[i, i + 1] for i in range(99999)], [-1, *range(99999)]),
            ([7] * 100000, [[0, i] for i in range(1, 100000)], [-1] * 100000),
            (
                [i % 50 + 1 for i in range(100000)],
                [[(i - 1) // 2, i] for i in range(1, 100000)],
                [
                    next(
                        (
                            a
                            for a in [(i + 1 >> k) - 1 for k in range(1, (i + 1).bit_length())]
                            if math.gcd(i % 50 + 1, a % 50 + 1) == 1
                        ),
                        -1,
                    )
                    for i in range(100000)
                ],
            ),
        ],
    )
    def test_get_coprimes_near_limits(
        self, nums: list[int], edges: list[list[int]], expected: list[int]
    ):
        result = run_get_coprimes(Solution, nums, edges)
        assert_get_coprimes(result, expected)
