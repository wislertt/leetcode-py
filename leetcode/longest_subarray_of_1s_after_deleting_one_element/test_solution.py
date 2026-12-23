import pytest

from leetcode_py import logged_test

from .helpers import assert_longest_subarray, run_longest_subarray
from .solution import Solution


class TestLongestSubarrayOf1sAfterDeletingOneElement:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([1, 1, 0, 1], 3),
            ([0, 1, 1, 1, 0, 1, 1, 0, 1], 5),
            ([1, 1, 1], 2),
            ([0], 0),
            ([1], 0),
            ([0, 0, 0], 0),
            ([1, 0], 1),
            ([0, 1], 1),
            ([1, 1], 1),
            ([1, 0, 0, 1], 1),
            ([1, 1, 0, 0, 1, 1, 1, 0, 1], 4),
            ([0, 0, 1, 1], 2),
            ([0, 0, 1, 0, 0, 1], 1),
            ([0, 1, 0, 1, 1, 1, 1, 0, 1, 1], 6),
            ([1, 1, 1, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1, 1, 0], 4),
            ([1, 1, 0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 1, 1, 0, 0, 0, 0, 1, 0], 4),
        ],
    )
    def test_longest_subarray(self, nums: list[int], expected: int):
        result = run_longest_subarray(Solution, nums)
        assert_longest_subarray(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([1] * 100000, 99999),
            ([0] * 100000, 0),
            ([1, 0] * 50000, 2),
            ([1] * 50000 + [0] + [1] * 49999, 99999),
        ],
    )
    def test_longest_subarray_near_limits(self, nums: list[int], expected: int):
        result = run_longest_subarray(Solution, nums)
        assert_longest_subarray(result, expected)
