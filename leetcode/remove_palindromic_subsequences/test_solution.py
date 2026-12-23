import pytest

from leetcode_py import logged_test

from .helpers import assert_remove_palindrome_sub, run_remove_palindrome_sub
from .solution import Solution


class TestRemovePalindromicSubsequences:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("ababa", 1),
            ("abb", 2),
            ("baabb", 2),
            ("a", 1),
            ("b", 1),
            ("aa", 1),
            ("ab", 2),
            ("ba", 2),
            ("aaaa", 1),
            ("abba", 1),
            ("aabb", 2),
            ("abab", 2),
            ("bbaabb", 1),
            ("aaabaaa", 1),
            ("aaabaab", 2),
            ("abaabbaaba", 1),
        ],
    )
    def test_remove_palindrome_sub(self, s: str, expected: int):
        result = run_remove_palindrome_sub(Solution, s)
        assert_remove_palindrome_sub(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("a" * 1000, 1, id="all-a"),
            pytest.param("ab" * 500, 2, id="alternating"),
            pytest.param("a" * 499 + "bb" + "a" * 499, 1, id="long-palindrome"),
            pytest.param("a" * 999 + "b", 2, id="last-differs"),
        ],
    )
    def test_remove_palindrome_sub_near_limits(self, s: str, expected: int):
        result = run_remove_palindrome_sub(Solution, s)
        assert_remove_palindrome_sub(result, expected)
