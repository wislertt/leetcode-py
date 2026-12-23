import pytest

from leetcode_py import logged_test

from .helpers import assert_largest_subarray, run_largest_subarray
from .solution import Solution


class TestLargestSubarrayLengthK:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([1, 4, 5, 2, 3], 3, [5, 2, 3]),
            ([1, 4, 5, 2, 3], 4, [4, 5, 2, 3]),
            ([1, 4, 5, 2, 3], 1, [5]),
            ([1, 4, 5, 2, 3], 5, [1, 4, 5, 2, 3]),
            ([7], 1, [7]),
            ([2, 1], 1, [2]),
            ([1, 2], 2, [1, 2]),
            ([1, 2, 3, 4, 5], 2, [4, 5]),
            ([5, 4, 3, 2, 1], 2, [5, 4]),
            ([3, 1, 2, 9], 2, [3, 1]),
            ([9, 1, 2, 3], 4, [9, 1, 2, 3]),
            ([1000000000, 1, 999999999], 2, [1000000000, 1]),
            ([2, 8, 3, 7, 4, 6, 5], 3, [8, 3, 7]),
            ([41, 15, 57, 2, 82, 40, 5, 74], 7, [41, 15, 57, 2, 82, 40, 5]),
            ([25, 38, 57, 87, 32, 42, 48, 89, 17, 95], 2, [89, 17]),
            ([8, 34, 75, 76, 1, 40, 52, 73, 90, 31, 59, 14], 4, [90, 31, 59, 14]),
        ],
    )
    def test_largest_subarray(self, nums: list[int], k: int, expected: list[int]):
        result = run_largest_subarray(Solution, nums, k)
        assert_largest_subarray(result, expected)

    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            (list(range(1, 100001)), 50000, list(range(50001, 100001))),
            (list(range(100000, 0, -1)), 100000, list(range(100000, 0, -1))),
        ],
    )
    def test_largest_subarray_near_limits(self, nums: list[int], k: int, expected: list[int]):
        result = run_largest_subarray(Solution, nums, k)
        assert_largest_subarray(result, expected)
