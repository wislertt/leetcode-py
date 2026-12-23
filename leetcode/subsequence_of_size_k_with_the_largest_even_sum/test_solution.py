import pytest

from leetcode_py import logged_test

from .helpers import assert_largest_even_sum, run_largest_even_sum
from .solution import Solution


class TestSubsequenceOfSizeKWithTheLargestEvenSum:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([4, 1, 5, 3, 1], 3, 12),
            ([4, 6, 2], 3, 12),
            ([1, 3, 5], 1, -1),
            ([0], 1, 0),
            ([1], 1, -1),
            ([100000], 1, 100000),
            ([1, 3], 2, 4),
            ([1, 2], 2, -1),
            ([2, 3, 5], 2, 8),
            ([9, 8, 6], 2, 14),
            ([9, 7, 4, 2], 1, 4),
            ([5, 5, 4, 1], 2, 10),
            ([10, 9, 8, 7, 1], 3, 26),
            ([100000, 99999, 2, 1], 2, 100002),
            ([7, 7, 7, 7], 3, -1),
            ([0, 0, 0, 1], 4, -1),
            ([28, 23, 19, 18, 17, 3], 1, 28),
            ([22, 12, 17, 6, 11, 1], 5, 68),
            ([6, 17, 4, 12], 1, 12),
            ([27, 5, 20, 29, 25, 1, 15, 30, 11, 11], 5, 126),
            ([9, 7, 22, 19], 2, 28),
            ([0, 8, 8], 2, 16),
            ([8, 6, 12, 5, 17, 26, 21, 12], 4, 76),
            ([18, 10, 22, 18, 8, 15], 6, -1),
        ],
    )
    def test_largest_even_sum(self, nums: list[int], k: int, expected: int):
        result = run_largest_even_sum(Solution, nums, k)
        assert_largest_even_sum(result, expected)

    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([100000] * 100000, 100000, 10000000000),
            ([99999] * 100000, 99999, -1),
            ([99999] * 100000, 100000, 9999900000),
            ([100000] * 50000 + [99999] * 50000, 50001, 5000099998),
        ],
    )
    def test_largest_even_sum_near_limits(self, nums: list[int], k: int, expected: int):
        result = run_largest_even_sum(Solution, nums, k)
        assert_largest_even_sum(result, expected)
