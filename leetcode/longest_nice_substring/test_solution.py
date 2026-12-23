import pytest

from leetcode_py import logged_test

from .helpers import assert_longest_nice_substring, run_longest_nice_substring
from .solution import Solution


class TestLongestNiceSubstring:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("YazaAay", "aAa"),
            ("Bb", "Bb"),
            ("c", ""),
            ("a", ""),
            ("aA", "aA"),
            ("AAAA", ""),
            ("abcABC", "abcABC"),
            ("aAbB", "aAbB"),
            ("aAxbB", "aA"),
            ("bBxaAcC", "aAcC"),
            ("dDzeE", "dD"),
            ("abABB", "abABB"),
            ("abA", ""),
            ("HkhHbBcCk", "hHbBcC"),
            ("zZzZqaAaA", "zZzZ"),
            ("abcdefgh", ""),
            ("a" * 99 + "A", "a" * 99 + "A"),
            ("ab" * 50, ""),
            ("CcbbAA", "Cc"),
            ("BAcCAaCCAC", "AcCAaCCAC"),
            ("BABCCBBcAAbaBCAC", "BABCCBBcAAbaBCAC"),
            ("BBaAcBCCaAcAbcaacCcabcCaa", "BBaAcBCCaAcAbcaacCcabcCaa"),
        ],
    )
    def test_longest_nice_substring(self, s: str, expected: str):
        result = run_longest_nice_substring(Solution, s)
        assert_longest_nice_substring(result, expected)
