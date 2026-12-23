import pytest

from leetcode_py import logged_test

from .helpers import assert_min_difference, run_min_difference
from .solution import Solution


class TestMinimumAbsoluteDifferenceQueries:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, queries, expected",
        [
            ([1, 3, 4, 8], [[0, 1], [1, 2], [2, 3], [0, 3]], [2, 1, 4, 1]),
            ([4, 5, 2, 2, 7, 10], [[2, 3], [0, 2], [0, 5], [3, 5]], [-1, 1, 1, 3]),
            ([1, 1], [[0, 1]], [-1]),
            ([1, 100], [[0, 1]], [99]),
            ([100, 99], [[0, 1]], [1]),
            ([7, 7, 7, 7, 7], [[0, 4], [1, 3], [0, 1]], [-1, -1, -1]),
            ([1, 2, 3, 4, 5], [[0, 4], [0, 1], [3, 4]], [1, 1, 1]),
            ([10, 8, 6, 4, 2], [[0, 4], [1, 3]], [2, 2]),
            ([1, 50, 100, 50, 1], [[0, 2], [2, 4], [0, 4], [1, 3]], [49, 49, 49, 50]),
            ([5, 90, 5, 90, 6], [[0, 3], [2, 4], [0, 4]], [85, 1, 1]),
            ([3, 3, 10, 10, 3], [[0, 1], [1, 2], [2, 3], [0, 4], [0, 4]], [-1, 7, -1, 7, 7]),
            ([4, 7, 4, 6, 2, 5, 5, 10], [[2, 4], [1, 3], [2, 6], [3, 4], [0, 7]], [2, 1, 1, 4, 1]),
            (
                [38, 27, 79, 44, 12, 3, 87, 30, 41, 60, 27, 43],
                [[5, 8], [6, 7], [2, 9], [4, 9], [0, 1]],
                [11, 57, 3, 9, 11],
            ),
            (
                [2, 2, 2, 5, 3, 5, 1, 2, 2, 4, 4, 1, 2, 2, 5],
                [[3, 11], [10, 11], [0, 8], [3, 12], [1, 6]],
                [1, 3, 1, 1, 1],
            ),
            (
                [97, 63, 41, 25, 81, 100, 91, 100, 79, 99, 87, 34, 82, 46, 8, 92, 69, 73, 61, 51],
                [[8, 10], [11, 13], [9, 19], [16, 19], [1, 2]],
                [8, 12, 4, 4, 22],
            ),
        ],
    )
    def test_min_difference(self, nums: list[int], queries: list[list[int]], expected: list[int]):
        result = run_min_difference(Solution, nums, queries)
        assert_min_difference(result, expected)

    @pytest.mark.parametrize(
        "nums, queries, expected",
        [
            ([1] * 100000, [[0, 99999]] * 20000, [-1] * 20000),
            ([1, 100] * 50000, [[0, 99999]] * 20000, [99] * 20000),
            (list(range(1, 101)) * 1000, [[0, 99999]] * 20000, [1] * 20000),
            ([1] * 99999 + [100], [[0, 99998], [99998, 99999]] * 10000, [-1, 99] * 10000),
        ],
    )
    def test_min_difference_near_limits(
        self, nums: list[int], queries: list[list[int]], expected: list[int]
    ):
        result = run_min_difference(Solution, nums, queries)
        assert_min_difference(result, expected)
