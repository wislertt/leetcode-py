import pytest

from leetcode_py import logged_test

from .helpers import assert_largest_sum_after_k_negations, run_largest_sum_after_k_negations
from .solution import Solution


class TestMaximizeSumOfArrayAfterKNegations:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([4, 2, 3], 1, 5),
            ([3, -1, 0, 2], 3, 6),
            ([2, -3, -1, 5, -4], 2, 13),
            ([1], 1, -1),
            ([-1], 1, 1),
            ([-5], 2, -5),
            ([0], 10000, 0),
            ([-100, 100], 10000, 0),
            ([-100, -100, -100], 2, 100),
            ([-2, -2, 3, 3], 3, 6),
            ([1, 2, 3, 4], 2, 10),
            ([-4, -3, -2, -1], 4, 10),
            ([-4, -3, -2, -1], 5, 8),
            ([-8, 3, -5, -3, -5, -2], 6, 22),
            ([5, -7, 1], 2, 11),
            ([-1, 6, 9], 2, 14),
            ([23, 2, 37, 5, 46, 63, -24], 6, 196),
            ([40, 69, -55, 25, -69, 46, -18, -6], 4, 328),
            ([-91, 69, 71, 48, -89, -24, 97, -86, -13], 8, 562),
            ([-76, -33, -41, -78, -25, 66, -69, 21, -48, 92], 10, 507),
        ],
    )
    def test_largest_sum_after_k_negations(self, nums: list[int], k: int, expected: int):
        result = run_largest_sum_after_k_negations(Solution, nums, k)
        assert_largest_sum_after_k_negations(result, expected)
