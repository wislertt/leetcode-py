import pytest

from leetcode_py import logged_test

from .helpers import assert_longest_prefix, run_longest_prefix
from .solution import Solution


class TestLongestHappyPrefix:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("level", "l"),
            ("ababab", "abab"),
            ("a", ""),
            ("aa", "a"),
            ("ab", ""),
            ("aaaaa", "aaaa"),
            ("abcdef", ""),
            ("abcab", "ab"),
            ("aabaaab", "aab"),
            ("abacaba", "aba"),
            ("aabaacaabaa", "aabaa"),
            ("abcabcabc", "abcabc"),
            ("zzzzazzzz", "zzzz"),
            ("abababa", "ababa"),
            ("leetcodeleet", "leet"),
            ("aaaaab", ""),
            ("baaaaa", ""),
        ],
    )
    def test_longest_prefix(self, s: str, expected: str):
        result = run_longest_prefix(Solution, s)
        assert_longest_prefix(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("a" * 100000, "a" * 99999, id="all-a"),
            pytest.param("a" * 99999 + "b", "", id="no-border"),
            pytest.param("ab" * 50000, "ab" * 49999, id="alternating"),
            pytest.param("a" + "b" * 99998 + "a", "a", id="one-char-border"),
            pytest.param("a" * 49999 + "b" + "a" * 50000, "a" * 49999, id="almost-all-a"),
        ],
    )
    def test_longest_prefix_near_limits(self, s: str, expected: str):
        result = run_longest_prefix(Solution, s)
        assert_longest_prefix(result, expected)
