import pytest

from leetcode_py import logged_test

from .helpers import assert_count_k_difference, run_count_k_difference
from .solution import Solution


class TestCountNumberOfPairsWithAbsoluteDifferenceK:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([1, 2, 2, 1], 1, 4),
            ([1, 3], 3, 0),
            ([3, 2, 1, 5, 4], 2, 3),
            ([1], 1, 0),
            ([1, 100], 99, 1),
            ([100, 1], 99, 1),
            ([7, 7, 7, 7], 1, 0),
            ([1, 2, 3, 4, 5], 1, 4),
            ([5, 4, 3, 2, 1], 4, 1),
            ([1, 1, 2, 2, 3, 3], 1, 8),
            ([2, 4, 6, 8, 10], 2, 4),
            ([10, 20, 30], 5, 0),
            ([1, 100, 1, 100], 99, 4),
            ([5, 4, 1, 6, 1, 3, 6, 5], 2, 6),
            ([2, 4, 4, 8, 5, 4, 4, 9, 8, 4, 2, 4], 3, 4),
            ([4, 3, 5, 3, 3, 1, 4, 3, 4, 2, 2, 4, 4, 5, 2], 1, 45),
        ],
    )
    def test_count_k_difference(self, nums: list[int], k: int, expected: int):
        result = run_count_k_difference(Solution, nums, k)
        assert_count_k_difference(result, expected)

    @pytest.mark.parametrize(
        "nums, k, expected",
        [([1] * 100 + [100] * 100, 99, 10000), ([1, 2] * 100, 1, 10000), ([50] * 200, 1, 0)],
    )
    def test_count_k_difference_near_limits(self, nums: list[int], k: int, expected: int):
        result = run_count_k_difference(Solution, nums, k)
        assert_count_k_difference(result, expected)
