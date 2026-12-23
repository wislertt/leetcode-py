import pytest

from leetcode_py import logged_test

from .helpers import assert_min_subsequence, run_min_subsequence
from .solution import Solution


class TestMinimumSubsequenceInNonIncreasingOrder:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([4, 3, 10, 9, 8], [10, 9]),
            ([4, 4, 7, 6, 7], [7, 7, 6]),
            ([6], [6]),
            ([1], [1]),
            ([100], [100]),
            ([1, 1], [1, 1]),
            ([2, 1], [2]),
            ([1, 2, 3], [3, 2]),
            ([5, 5, 5, 5], [5, 5, 5]),
            ([9, 7, 5, 3, 1], [9, 7]),
            ([1, 3, 5, 7, 9], [9, 7]),
            ([100, 1, 1, 1], [100]),
            ([3, 3, 2, 2, 1, 1], [3, 3, 2]),
            ([41, 58, 18, 76, 95, 21, 51], [95, 76, 58]),
            ([50, 40, 38, 38, 38, 87, 49, 63, 20, 81], [87, 81, 63, 50]),
            ([87, 17, 72, 57, 68, 5, 66, 8, 42, 47, 95, 69, 28, 35], [95, 87, 72, 69, 68]),
        ],
    )
    def test_min_subsequence(self, nums: list[int], expected: list[int]):
        result = run_min_subsequence(Solution, nums)
        assert_min_subsequence(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [([100] * 500, [100] * 251), ([1] * 500, [1] * 251), ([1, 100] * 250, [100] * 127)],
    )
    def test_min_subsequence_near_limits(self, nums: list[int], expected: list[int]):
        result = run_min_subsequence(Solution, nums)
        assert_min_subsequence(result, expected)
