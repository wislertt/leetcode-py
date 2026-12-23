import pytest

from leetcode_py import logged_test

from .helpers import assert_max_repeating, run_max_repeating
from .solution import Solution


class TestMaximumRepeatingSubstring:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "sequence, word, expected",
        [
            ("ababc", "ab", 2),
            ("ababc", "ba", 1),
            ("ababc", "ac", 0),
            ("a", "a", 1),
            ("a", "b", 0),
            ("ab", "abab", 0),
            ("aaaaa", "a", 5),
            ("aaaaa", "aa", 2),
            ("abababab", "abab", 2),
            ("aaabaaaabaaabaaaabaaaabaaaabaaaaba", "aaaba", 5),
            ("abcabcxabcabcabc", "abc", 3),
            ("abaababaab", "aba", 2),
            ("zzzabcabz", "abc", 1),
            ("abababa", "aba", 1),
            (
                (
                    "bababababababababababababababababababababababababababababababababababa"
                    "bababababababababababababababa"
                ),
                "ab",
                49,
            ),
        ],
    )
    def test_max_repeating(self, sequence: str, word: str, expected: int):
        result = run_max_repeating(Solution, sequence, word)
        assert_max_repeating(result, expected)

    @pytest.mark.parametrize(
        "sequence, word, expected",
        [("a" * 100, "a", 100), ("a" * 100, "a" * 100, 1), ("a" * 99 + "b", "a" * 100, 0)],
    )
    def test_max_repeating_near_limits(self, sequence: str, word: str, expected: int):
        result = run_max_repeating(Solution, sequence, word)
        assert_max_repeating(result, expected)
