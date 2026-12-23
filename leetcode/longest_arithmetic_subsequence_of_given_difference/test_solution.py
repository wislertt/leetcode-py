import pytest

from leetcode_py import logged_test

from .helpers import assert_longest_subsequence, run_longest_subsequence
from .solution import Solution


class TestLongestArithmeticSubsequenceOfGivenDifference:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, difference, expected",
        [
            ([1, 2, 3, 4], 1, 4),
            ([1, 3, 5, 7], 1, 1),
            ([1, 5, 7, 8, 5, 3, 4, 2, 1], -2, 4),
            ([5], 0, 1),
            ([5], 3, 1),
            ([4, 4, 4, 4], 0, 4),
            ([4, 4, 4, 4], 1, 1),
            ([4, 3, 2, 1], 1, 1),
            ([4, 3, 2, 1], -1, 4),
            ([1, 2, 1, 2, 3, 1, 2], 1, 3),
            ([3, 1, 3, 2, 3, 1], 0, 3),
            ([-3, 0, -1, 3, 1, 6], 3, 4),
            ([-10000, 10000, 0], 10000, 2),
            ([10000, 0, -10000], -10000, 3),
            ([2, 1, 2, 3, 0, 4, 3, 5], 1, 5),
            ([2, -4, -5, 2, -6, -1, -5, 2, 4, -6, -3, -4], 2, 2),
            ([0, 1, 0, 3, -4, -6, -6, 3, 6, 3, 0, 4], -1, 2),
            ([-6, -2, 1, 0, -4, -3, 4, 3, 4, 3, 1, 1], 0, 3),
            ([2, 5, 0, 2, 1, 6, -4, 3, -4, -3, 4, -3], -3, 2),
        ],
    )
    def test_longest_subsequence(self, arr: list[int], difference: int, expected: int):
        result = run_longest_subsequence(Solution, arr, difference)
        assert_longest_subsequence(result, expected)

    @pytest.mark.parametrize(
        "arr, difference, expected",
        [
            ([7] * 100000, 0, 100000),
            (list(range(-10000, 10000)) * 5, 1, 20000),
            (list(range(10000, -10000, -1)) * 5, -1, 20000),
            (list(range(10000, -10000, -1)) * 5, 1, 5),
            ([-10000, 10000] * 50000, 10000, 1),
        ],
    )
    def test_longest_subsequence_near_limits(self, arr: list[int], difference: int, expected: int):
        result = run_longest_subsequence(Solution, arr, difference)
        assert_longest_subsequence(result, expected)
