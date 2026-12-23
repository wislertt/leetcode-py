import pytest

from leetcode_py import logged_test

from .helpers import assert_longest_repeating_substring, run_longest_repeating_substring
from .solution import Solution


class TestLongestRepeatingSubstring:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("abcd", 0),
            ("abbaba", 2),
            ("aabcaabdaab", 3),
            ("a", 0),
            ("aa", 1),
            ("ab", 0),
            ("aba", 1),
            ("aaaaa", 4),
            ("abab", 2),
            ("abcabc", 3),
            ("banana", 3),
            ("mississippi", 4),
            ("aabbccdd", 1),
            ("abcdefghijklmnopqrstuvwxyz", 0),
            ("abcdefghijklmnopqrstuvwxyza", 1),
            ("zabcdeyabcdex", 5),
            ("aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa", 59),
            ("ababababababababababababababababababababababababab", 48),
            ("aabaabaaaabb", 5),
            ("cbbccbbbcaababbcacbb", 4),
            ("bbaababbbabaaaabbbbbbbababbaba", 6),
            ("adbdbbbcbdbdddcaadaacbcdbbcccaabcbbcaaaa", 3),
        ],
    )
    def test_longest_repeating_substring(self, s: str, expected: int):
        result = run_longest_repeating_substring(Solution, s)
        assert_longest_repeating_substring(result, expected)
