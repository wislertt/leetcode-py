import pytest

from leetcode_py import logged_test

from .helpers import assert_sum_four_divisors, run_sum_four_divisors
from .solution import Solution


class TestFourDivisors:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([21, 4, 7], 32),
            ([21, 21], 64),
            ([1, 2, 3, 4, 5], 0),
            ([1], 0),
            ([6], 12),
            ([8], 15),
            ([16], 0),
            ([27, 125], 196),
            ([10, 14, 15], 66),
            ([12, 30, 36], 0),
            ([100000], 0),
            ([99994, 99995, 99997], 0),
            ([2, 3, 5, 7, 11, 13], 0),
            ([49, 343, 121, 1331], 1864),
            ([23, 28, 26, 150, 147], 42),
            ([67, 61, 118, 22, 157, 114, 99, 75], 216),
            ([173, 167, 3, 39, 155, 64, 166, 143, 192, 131, 197, 136], 668),
        ],
    )
    def test_sum_four_divisors(self, nums: list[int], expected: int):
        result = run_sum_four_divisors(Solution, nums)
        assert_sum_four_divisors(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([99991] * 10000, 0),
            ([99994] * 10000, 0),
            (list(range(90001, 100001)), 251384194),
            (list(range(1, 10001)), 15647989),
        ],
    )
    def test_sum_four_divisors_near_limits(self, nums: list[int], expected: int):
        result = run_sum_four_divisors(Solution, nums)
        assert_sum_four_divisors(result, expected)
