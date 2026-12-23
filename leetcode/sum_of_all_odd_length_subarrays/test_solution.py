import pytest

from leetcode_py import logged_test

from .helpers import assert_sum_odd_length_subarrays, run_sum_odd_length_subarrays
from .solution import Solution


class TestSumOfAllOddLengthSubarrays:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, expected",
        [
            ([1, 4, 2, 5, 3], 58),
            ([1, 2], 3),
            ([10, 11, 12], 66),
            ([1], 1),
            ([1000], 1000),
            ([1, 1, 1], 6),
            ([1, 2, 3, 4], 25),
            ([1, 2, 3, 4, 5], 57),
            ([5, 4, 3, 2, 1], 57),
            ([7, 7, 7, 7], 70),
            ([1000, 1, 1000], 4002),
            ([3, 9, 2, 8, 4, 6], 152),
            ([6, 1, 8, 2, 9, 4, 7], 234),
            ([999, 1000, 998, 1, 2, 3, 500, 250], 24535),
        ],
    )
    def test_sum_odd_length_subarrays(self, arr: list[int], expected: int):
        result = run_sum_odd_length_subarrays(Solution, arr)
        assert_sum_odd_length_subarrays(result, expected)

    @pytest.mark.parametrize(
        "arr, expected",
        [([1000] * 100, 85850000), ([1] * 99, 83350), (list(range(1, 101)), 4335425)],
    )
    def test_sum_odd_length_subarrays_near_limits(self, arr: list[int], expected: int):
        result = run_sum_odd_length_subarrays(Solution, arr)
        assert_sum_odd_length_subarrays(result, expected)
