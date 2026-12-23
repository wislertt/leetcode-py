import pytest

from leetcode_py import logged_test

from .helpers import assert_longest_subsequence_repeated_k, run_longest_subsequence_repeated_k
from .solution import Solution


class TestLongestSubsequenceRepeatedKTimes:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, k, expected",
        [
            ("letsleetcode", 2, "let"),
            ("bb", 2, "b"),
            ("ab", 2, ""),
            ("aa", 2, "a"),
            ("abab", 2, "ab"),
            ("baba", 2, "ba"),
            ("bababcba", 2, "bba"),
            ("abcabcabc", 3, "abc"),
            ("zzazzaz", 3, "z"),
            ("abcdefg", 2, ""),
            ("aabbccddeeff", 2, "f"),
            ("cbacbacba", 3, "cba"),
            ("bababbcbacbba", 3, "bba"),
            ("babaaaacac", 3, "aa"),
            ("bbbcbaacbcabcb", 3, "cb"),
            ("acacaaaaccacb", 3, "ca"),
        ],
    )
    def test_longest_subsequence_repeated_k(self, s: str, k: int, expected: str):
        result = run_longest_subsequence_repeated_k(Solution, s, k)
        assert_longest_subsequence_repeated_k(result, expected)

    @pytest.mark.parametrize(
        "s, k, expected",
        [
            pytest.param("a" * 2000, 2000, "a", id="all-same-max-k"),
            pytest.param("a" * 2000, 251, "aaaaaaa", id="all-same-length-seven"),
            pytest.param("abcdefg" * 285, 285, "abcdefg", id="seven-letters"),
            pytest.param("ab" * 1000, 2000, "", id="no-answer-max-k"),
        ],
    )
    def test_longest_subsequence_repeated_k_near_limits(self, s: str, k: int, expected: str):
        result = run_longest_subsequence_repeated_k(Solution, s, k)
        assert_longest_subsequence_repeated_k(result, expected)
