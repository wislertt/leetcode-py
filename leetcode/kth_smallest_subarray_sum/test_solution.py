import pytest

from leetcode_py import logged_test

from .helpers import assert_kth_smallest_subarray_sum, run_kth_smallest_subarray_sum
from .solution import Solution


class TestKthSmallestSubarraySum:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([2, 1, 3], 4, 3),
            ([3, 3, 5, 5], 7, 10),
            ([1], 1, 1),
            ([50000], 1, 50000),
            ([1, 2], 1, 1),
            ([1, 2], 3, 3),
            ([4, 4, 4, 4], 5, 8),
            ([1, 2, 3, 4, 5], 1, 1),
            ([1, 2, 3, 4, 5], 15, 15),
            ([5, 4, 3, 2, 1], 8, 6),
            ([10, 1, 10, 1, 10], 6, 11),
            ([7, 2, 9, 4, 6, 1, 8], 14, 13),
            ([75, 26, 66, 36, 27], 6, 75),
            ([42, 43, 33, 30, 47, 54], 10, 85),
            ([39, 51, 58, 47, 37, 14, 30, 94, 89, 70], 41, 276),
            ([96, 8, 69, 18, 22, 12, 57, 28, 76], 5, 28),
        ],
    )
    def test_kth_smallest_subarray_sum(self, nums: list[int], k: int, expected: int):
        result = run_kth_smallest_subarray_sum(Solution, nums, k)
        assert_kth_smallest_subarray_sum(result, expected)

    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([1] * 20000, 20000, 1),
            ([1] * 20000, 20001, 2),
            ([50000] * 20000, 200010000, 1000000000),
            ([50000] * 20000, 100005000, 292950000),
            (list(range(1, 20001)), 66670000, 31900310),
        ],
    )
    def test_kth_smallest_subarray_sum_near_limits(self, nums: list[int], k: int, expected: int):
        result = run_kth_smallest_subarray_sum(Solution, nums, k)
        assert_kth_smallest_subarray_sum(result, expected)
