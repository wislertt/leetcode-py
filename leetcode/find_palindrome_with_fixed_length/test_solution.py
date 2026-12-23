import pytest

from leetcode_py import logged_test

from .helpers import assert_kth_palindrome, run_kth_palindrome
from .solution import Solution


class TestFindPalindromeWithFixedLength:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "queries, int_length, expected",
        [
            ([1, 2, 3, 4, 5, 90], 3, [101, 111, 121, 131, 141, 999]),
            ([2, 4, 6], 4, [1111, 1331, 1551]),
            ([1, 9, 10], 1, [1, 9, -1]),
            ([1, 9, 10], 2, [11, 99, -1]),
            ([90, 91, 1], 3, [999, -1, 101]),
            ([5, 5, 5], 5, [10401, 10401, 10401]),
            ([1, 10, 11, 100, 101], 5, [10001, 10901, 11011, 19991, 20002]),
            ([900, 901, 1000000000], 6, [999999, -1, -1]),
            ([1000, 1, 9000, 9001], 7, [1999991, 1000001, 9999999, -1]),
            ([1, 1000000000], 15, [100000000000001, -1]),
            ([90000000, 90000001], 15, [999999999999999, -1]),
            ([1000000000, 1234567], 14, [-1, 22345666654322]),
        ],
    )
    def test_kth_palindrome(self, queries: list[int], int_length: int, expected: list[int]):
        result = run_kth_palindrome(Solution, queries, int_length)
        assert_kth_palindrome(result, expected)

    @pytest.mark.parametrize(
        "queries, int_length, expected",
        [
            ([1, 9, 10, 10**9] * 12500, 2, [11, 99, -1, -1] * 12500),
            (
                [1, 90000000, 90000001, 10**9] * 12500,
                15,
                [100000000000001, 999999999999999, -1, -1] * 12500,
            ),
        ],
    )
    def test_kth_palindrome_near_limits(
        self, queries: list[int], int_length: int, expected: list[int]
    ):
        result = run_kth_palindrome(Solution, queries, int_length)
        assert_kth_palindrome(result, expected)
