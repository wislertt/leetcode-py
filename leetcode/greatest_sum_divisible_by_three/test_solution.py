import pytest

from leetcode_py import logged_test

from .helpers import assert_max_sum_div_three, run_max_sum_div_three
from .solution import Solution


class TestGreatestSumDivisibleByThree:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([3, 6, 5, 1, 8], 18),
            ([4], 0),
            ([1, 2, 3, 4, 4], 12),
            ([3], 3),
            ([1], 0),
            ([2, 2], 0),
            ([1, 1, 1], 3),
            ([2, 2, 2], 6),
            ([1, 2], 3),
            ([2, 6, 2, 2, 7], 15),
            ([1, 1, 5], 6),
            ([4, 1, 5, 3, 1], 12),
            ([3, 6, 9, 12], 30),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 54),
            ([10000, 10000], 0),
            ([5, 2, 2, 2], 9),
            ([8, 7, 7, 7], 21),
        ],
    )
    def test_max_sum_div_three(self, nums: list[int], expected: int):
        result = run_max_sum_div_three(Solution, nums)
        assert_max_sum_div_three(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([10000] * 40000, 399990000),
            ([1] * 40000, 39999),
            ([9999] * 39999 + [1], 399950001),
            (list(range(1, 10001)) * 4, 200019999),
        ],
    )
    def test_max_sum_div_three_near_limits(self, nums: list[int], expected: int):
        result = run_max_sum_div_three(Solution, nums)
        assert_max_sum_div_three(result, expected)
