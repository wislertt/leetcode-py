import pytest

from leetcode_py import logged_test

from .helpers import assert_palindrome_partition, run_palindrome_partition
from .solution import Solution


class TestPalindromePartitioningIII:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, k, expected",
        [
            ("abc", 2, 1),
            ("aabbc", 3, 0),
            ("leetcode", 8, 0),
            ("a", 1, 0),
            ("ab", 1, 1),
            ("ab", 2, 0),
            ("aaaa", 1, 0),
            ("abcd", 1, 2),
            ("abcba", 1, 0),
            ("abcdef", 3, 2),
            ("leetcode", 1, 4),
            ("leetcode", 3, 2),
            ("abacaba", 2, 2),
            ("zzzzzzzz", 4, 0),
            ("aabbccddee", 5, 0),
            ("acaacbc", 3, 0),
            ("cacacbbbcb", 5, 0),
            ("cbcabcccbcca", 6, 0),
            ("cabbbaccbacaca", 2, 2),
        ],
    )
    def test_palindrome_partition(self, s: str, k: int, expected: int):
        result = run_palindrome_partition(Solution, s, k)
        assert_palindrome_partition(result, expected)

    @pytest.mark.parametrize(
        "s, k, expected",
        [
            pytest.param("a" * 100, 1, 0, id="all-a-one-part"),
            pytest.param("ab" * 50, 1, 50, id="alternating-one-part"),
            pytest.param("ab" * 50, 2, 0, id="alternating-two-parts"),
            pytest.param(("abcdefghijklmnopqrstuvwxyz" * 4)[:100], 1, 50, id="alphabet-one-part"),
            pytest.param(("abcdefghijklmnopqrstuvwxyz" * 4)[:100], 10, 42, id="alphabet-ten-parts"),
            pytest.param(("abcdefghijklmnopqrstuvwxyz" * 4)[:100], 100, 0, id="every-letter-alone"),
        ],
    )
    def test_palindrome_partition_near_limits(self, s: str, k: int, expected: int):
        result = run_palindrome_partition(Solution, s, k)
        assert_palindrome_partition(result, expected)
