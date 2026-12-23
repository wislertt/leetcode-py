import pytest

from leetcode_py import logged_test

from .helpers import assert_remove_occurrences, run_remove_occurrences
from .solution import Solution


class TestRemoveAllOccurrencesOfASubstring:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, part, expected",
        [
            ("daabcbaabcbc", "abc", "dab"),
            ("axxxxyyyyb", "xy", "ab"),
            ("a", "a", ""),
            ("a", "b", "a"),
            ("ab", "abc", "ab"),
            ("aaaaa", "aa", "a"),
            ("abababa", "aba", "b"),
            ("aaabbb", "ab", ""),
            ("kpzzzz", "kp", "zzzz"),
            ("zzzzkp", "kp", "zzzz"),
            ("aabaabaafaab", "aabaaf", "aabaab"),
            ("ccccc", "c", ""),
            ("hello", "world", "hello"),
            ("aabcbcd", "abc", "d"),
            ("baaaaaba", "bab", "baaaaaba"),
            ("abaabababaaba", "aba", "b"),
            ("aaaaabbaababbabaa", "aab", "babaa"),
            ("abbaaabaaba", "bb", "aaaabaaba"),
            ("abbbbaababababba", "aaa", "abbbbaababababba"),
            ("abaabbaabbbabababba", "aa", "abbbbbbabababba"),
        ],
    )
    def test_remove_occurrences(self, s: str, part: str, expected: str):
        result = run_remove_occurrences(Solution, s, part)
        assert_remove_occurrences(result, expected)

    @pytest.mark.parametrize(
        "s, part, expected",
        [
            ("a" * 1000, "a", ""),
            ("ab" * 500, "ab" * 500, ""),
            ("a" * 500 + "b" * 500, "ab", ""),
            ("a" * 1000, "a" * 499 + "b", "a" * 1000),
            ("a" * 999, "a" * 1000, "a" * 999),
            ("a" * 1000, "a" * 3, "a"),
        ],
    )
    def test_remove_occurrences_near_limits(self, s: str, part: str, expected: str):
        result = run_remove_occurrences(Solution, s, part)
        assert_remove_occurrences(result, expected)
