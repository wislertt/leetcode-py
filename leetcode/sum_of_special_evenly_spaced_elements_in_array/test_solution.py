import pytest

from leetcode_py import logged_test

from .helpers import assert_solve, run_solve
from .solution import Solution


class TestSumOfSpecialEvenlySpacedElementsInArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, queries, expected",
        [
            ([0, 1, 2, 3, 4, 5, 6, 7], [[0, 3], [5, 1], [4, 2]], [9, 18, 10]),
            ([100, 200, 101, 201, 102, 202, 103, 203], [[0, 7]], [303]),
            ([5], [[0, 1]], [5]),
            ([0], [[0, 50000]], [0]),
            ([1, 2, 3], [[2, 1], [2, 3], [0, 50000]], [3, 3, 1]),
            ([4, 4, 4, 4, 4], [[0, 1], [0, 1], [1, 2], [1, 2]], [20, 20, 8, 8]),
            (
                [1, 2, 3, 4, 5, 6, 7, 8, 9],
                [[0, 3], [1, 3], [2, 3], [0, 4], [8, 9]],
                [12, 15, 18, 15, 9],
            ),
            ([1000000000, 1000000000, 7], [[0, 1], [1, 1], [0, 2]], [1000000000, 0, 0]),
            (
                [
                    1000000000,
                    1000000000,
                    1000000000,
                    1000000000,
                    1000000000,
                    1000000000,
                    1000000000,
                    1000000000,
                ],
                [[0, 1], [1, 3], [7, 1]],
                [999999951, 999999986, 1000000000],
            ),
            ([26, 1, 34, 17, 22, 21], [[3, 1], [2, 2], [0, 3], [3, 1]], [60, 56, 43, 60]),
            (
                [17, 28, 47, 41, 33, 15, 6, 14, 13, 21],
                [[8, 4], [0, 6], [6, 2], [5, 6]],
                [13, 23, 19, 15],
            ),
            (
                [37, 5, 16, 11, 30, 32, 42, 47, 14, 23, 3, 3],
                [[4, 6], [8, 1], [8, 2], [2, 2]],
                [33, 43, 17, 105],
            ),
            (
                [16, 41, 2, 21, 24, 33, 7, 11, 38, 32, 27, 39, 49, 43, 2, 14],
                [[2, 4], [8, 5], [8, 2], [13, 6]],
                [38, 81, 116, 43],
            ),
            (
                [2, 20, 39, 6, 38, 38, 15, 27, 3, 38, 0, 18, 1, 32, 13, 19, 24],
                [[4, 5], [14, 2], [15, 5], [9, 6]],
                [89, 37, 19, 57],
            ),
        ],
    )
    def test_solve(self, nums: list[int], queries: list[list[int]], expected: list[int]):
        result = run_solve(Solution, nums, queries)
        assert_solve(result, expected)

    @pytest.mark.parametrize(
        "nums, queries, expected",
        [
            ([10**9] * 50000, [[0, 1]] * 150000, [10**9 * 50000 % 1000000007] * 150000),
            ([1] * 50000, [[0, 224]] * 150000, [224] * 150000),
            (list(range(50000)), [[49999, 1], [0, 50000], [1, 49998]], [49999, 0, 50000]),
            (
                [1] * 50000,
                [[0, y] for y in range(1, 50001)],
                [49999 // y + 1 for y in range(1, 50001)],
            ),
        ],
    )
    def test_solve_near_limits(
        self, nums: list[int], queries: list[list[int]], expected: list[int]
    ):
        result = run_solve(Solution, nums, queries)
        assert_solve(result, expected)
