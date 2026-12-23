import pytest

from leetcode_py import logged_test

from .helpers import assert_break_palindrome, run_break_palindrome
from .solution import Solution


class TestBreakAPalindrome:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "palindrome, expected",
        [
            ("abccba", "aaccba"),
            ("a", ""),
            ("z", ""),
            ("aa", "ab"),
            ("bb", "ab"),
            ("aaa", "aab"),
            ("aba", "abb"),
            ("bab", "aab"),
            ("zzz", "azz"),
            ("aabaa", "aabab"),
            ("aacaa", "aacab"),
            ("acca", "aaca"),
            ("abba", "aaba"),
            ("racecar", "aacecar"),
            ("zzzzzz", "azzzzz"),
            ("aaaaaaaa", "aaaaaaab"),
        ],
    )
    def test_break_palindrome(self, palindrome: str, expected: str):
        result = run_break_palindrome(Solution, palindrome)
        assert_break_palindrome(result, expected)

    @pytest.mark.parametrize(
        "palindrome, expected",
        [
            pytest.param("a" * 1000, "a" * 999 + "b", id="all-a-max"),
            pytest.param("z" * 1000, "a" + "z" * 999, id="all-z-max"),
            pytest.param(
                "a" * 499 + "bb" + "a" * 499, "a" * 499 + "ab" + "a" * 499, id="middle-pair"
            ),
            pytest.param(
                "a" * 499 + "z" + "a" * 499, "a" * 499 + "z" + "a" * 498 + "b", id="odd-middle-only"
            ),
            pytest.param(
                "a" * 498 + "cc" + "a" * 498, "a" * 498 + "ac" + "a" * 498, id="inner-pair"
            ),
        ],
    )
    def test_break_palindrome_near_limits(self, palindrome: str, expected: str):
        result = run_break_palindrome(Solution, palindrome)
        assert_break_palindrome(result, expected)
