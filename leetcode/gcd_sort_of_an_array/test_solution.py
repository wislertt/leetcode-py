import pytest

from leetcode_py import logged_test

from .helpers import assert_gcd_sort, run_gcd_sort
from .solution import Solution


class TestGcdSortOfAnArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([7, 21, 3], True),
            ([5, 2, 6, 2], False),
            ([10, 5, 9, 3, 15], True),
            ([2], True),
            ([100000], True),
            ([3, 2], False),
            ([2, 3], True),
            ([4, 2], True),
            ([5, 5, 5, 5], True),
            ([2, 3, 5, 7, 11, 13], True),
            ([13, 11, 7, 5, 3, 2], False),
            ([6, 4, 9], True),
            ([15, 7, 10, 6], True),
            ([8, 9, 4, 27, 2, 3], False),
            ([8, 9, 4, 27, 6, 2, 3], True),
            ([30, 7, 14, 35, 2], True),
            ([99991, 2, 99991], False),
            ([100000, 99999, 6, 5], True),
            ([19, 5, 21, 8], False),
            ([9, 16, 29, 16, 16], False),
            ([30, 26, 10, 19, 30, 21], False),
            ([25, 18, 26, 20], True),
            ([22, 23, 4, 12, 12, 7], False),
            ([7, 23, 16, 14, 19], False),
            ([27, 20, 25, 15, 10, 27, 23], False),
            ([5, 14, 26, 4, 27, 17], False),
        ],
    )
    def test_gcd_sort(self, nums: list[int], expected: bool):
        result = run_gcd_sort(Solution, nums)
        assert_gcd_sort(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            pytest.param([2] * 30000, True, id="all-equal"),
            pytest.param(list(range(100000, 70000, -1)), False, id="descending-top-range"),
            pytest.param(list(range(30001, 1, -1)), False, id="descending-from-two"),
            pytest.param([2 * i for i in range(50000, 20000, -1)], True, id="all-even"),
            pytest.param([99991] * 29999 + [2], False, id="lone-large-prime"),
            pytest.param([2 ** (16 - i % 16) for i in range(30000)], True, id="powers-of-two"),
            pytest.param([6, 10, 15] * 10000, True, id="shared-primes"),
            pytest.param(list(range(2, 30002)), True, id="already-sorted"),
        ],
    )
    def test_gcd_sort_near_limits(self, nums: list[int], expected: bool):
        result = run_gcd_sort(Solution, nums)
        assert_gcd_sort(result, expected)
