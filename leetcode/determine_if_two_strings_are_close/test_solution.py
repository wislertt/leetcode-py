import pytest

from leetcode_py import logged_test

from .helpers import assert_close_strings, run_close_strings
from .solution import Solution


class TestDetermineIfTwoStringsAreClose:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "word1, word2, expected",
        [
            ("abc", "bca", True),
            ("a", "aa", False),
            ("cabbba", "abbccc", True),
            ("a", "a", True),
            ("a", "b", False),
            ("ab", "ba", True),
            ("aa", "bb", False),
            ("aab", "abb", True),
            ("uau", "ssx", False),
            ("abbzzca", "babzzcz", False),
            ("aabbcc", "abcabc", True),
            ("aaabbc", "abbccc", True),
            ("aaaabc", "aabbcc", False),
            ("abcd", "abcde", False),
            ("aabbcd", "aabccd", True),
        ],
    )
    def test_close_strings(self, word1: str, word2: str, expected: bool):
        result = run_close_strings(Solution, word1, word2)
        assert_close_strings(result, expected)

    @pytest.mark.parametrize(
        "word1, word2, expected",
        [
            pytest.param("a" * 100000, "a" * 100000, True, id="all-a"),
            pytest.param("a" * 100000, "b" * 100000, False, id="all-a-all-b"),
            pytest.param("a" * 100000, "a" * 99999, False, id="length-off-by-one"),
            pytest.param(
                "a" * 60000 + "b" * 40000, "a" * 40000 + "b" * 60000, True, id="swapped-counts"
            ),
            pytest.param(
                "a" * 60000 + "b" * 40000, "a" * 50000 + "b" * 50000, False, id="different-counts"
            ),
            pytest.param(
                "abcdefghijklmnopqrstuvwxyz" * 3846,
                "zyxwvutsrqponmlkjihgfedcba" * 3846,
                True,
                id="all-letters",
            ),
        ],
    )
    def test_close_strings_near_limits(self, word1: str, word2: str, expected: bool):
        result = run_close_strings(Solution, word1, word2)
        assert_close_strings(result, expected)
