import pytest

from leetcode_py import logged_test

from .helpers import assert_max_subsequence, run_max_subsequence
from .solution import Solution


class TestFindSubsequenceOfLengthKWithTheLargestSum:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([2, 1, 3, 3], 2, [3, 3]),
            ([-1, -2, 3, 4], 3, [-1, 3, 4]),
            ([3, 4, 3, 3], 2, [3, 4]),
            ([5], 1, [5]),
            ([-100000], 1, [-100000]),
            ([100000, -100000], 1, [100000]),
            ([1, 2, 3, 4, 5], 5, [1, 2, 3, 4, 5]),
            ([5, 4, 3, 2, 1], 2, [5, 4]),
            ([7, 7, 7, 7], 3, [7, 7, 7]),
            ([-5, -1, -3, -2], 2, [-1, -2]),
            ([0, 0, -1, 1], 3, [0, 0, 1]),
            ([10, -10, 20, -20, 30], 3, [10, 20, 30]),
            ([50, -75], 2, [50, -75]),
            ([-8, 5, -3, -13, -17, -20, -5, 5, 13], 4, [5, -3, 5, 13]),
            ([-3, 7, -18, 6, 13, -3, 20, 6, 20, 12], 5, [7, 13, 20, 20, 12]),
            ([5, 2, 7, 10, 17, -19], 4, [5, 7, 10, 17]),
            ([-11, -5, -16, 9, -17, -13, -9, 15, -16], 3, [-5, 9, 15]),
            ([-13, 4, 7, 1, -2, -4, -18, 5, -2, -7], 4, [4, 7, 1, 5]),
        ],
    )
    def test_max_subsequence(self, nums: list[int], k: int, expected: list[int]):
        result = run_max_subsequence(Solution, nums, k)
        assert_max_subsequence(result, expected, nums, k)

    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([100000] * 1000, 1000, [100000] * 1000),
            ([-100000] * 999 + [100000], 1, [100000]),
            (list(range(1000)), 500, list(range(500, 1000))),
        ],
    )
    def test_max_subsequence_near_limits(self, nums: list[int], k: int, expected: list[int]):
        result = run_max_subsequence(Solution, nums, k)
        assert_max_subsequence(result, expected, nums, k)
