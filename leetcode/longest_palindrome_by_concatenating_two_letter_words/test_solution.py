import pytest

from leetcode_py import logged_test

from .helpers import assert_longest_palindrome, run_longest_palindrome
from .solution import Solution


class TestLongestPalindromeByConcatenatingTwoLetterWords:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "words, expected",
        [
            (["lc", "cl", "gg"], 6),
            (["ab", "ty", "yt", "lc", "cl", "ab"], 8),
            (["cc", "ll", "xx"], 2),
            (["ab"], 0),
            (["aa"], 2),
            (["ab", "ba"], 4),
            (["ab", "ab"], 0),
            (["aa", "aa", "aa"], 6),
            (["aa", "aa", "bb", "bb", "cc"], 10),
            (["gg", "gg", "gg", "hh", "hh", "hh"], 10),
            (["ab", "ab", "ab", "ba", "ba"], 8),
            (["ab", "cd", "ef", "gh"], 0),
            (["zz", "az", "za", "az", "za", "zz", "zz"], 14),
            (["ca", "ab", "bb", "bb", "ba", "ba", "ca"], 8),
            (["ba", "ab", "ac", "ac", "ab", "ba"], 8),
            (["aa", "ba", "ab", "ba", "ba", "ca"], 6),
            (["ac", "ac", "aa", "ac", "aa", "ab", "ca"], 8),
        ],
    )
    def test_longest_palindrome(self, words: list[str], expected: int):
        result = run_longest_palindrome(Solution, words)
        assert_longest_palindrome(result, expected)

    @pytest.mark.parametrize(
        "words, expected",
        [(["ab", "ba"] * 50000, 200000), (["aa"] * 99999, 199998), (["ab"] * 100000, 0)],
    )
    def test_longest_palindrome_near_limits(self, words: list[str], expected: int):
        result = run_longest_palindrome(Solution, words)
        assert_longest_palindrome(result, expected)
