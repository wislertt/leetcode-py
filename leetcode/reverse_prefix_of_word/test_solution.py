import pytest

from leetcode_py import logged_test

from .helpers import assert_reverse_prefix, run_reverse_prefix
from .solution import Solution


class TestReversePrefixOfWord:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "word, ch, expected",
        [
            ("abcdefd", "d", "dcbaefd"),
            ("xyxzxe", "z", "zxyxxe"),
            ("abcd", "z", "abcd"),
            ("a", "a", "a"),
            ("a", "b", "a"),
            ("ab", "b", "ba"),
            ("abcd", "a", "abcd"),
            ("abcd", "d", "dcba"),
            ("aaaa", "a", "aaaa"),
            ("abab", "b", "baab"),
            ("zzzabc", "c", "cbazzz"),
            ("leetcode", "c", "cteelode"),
            ("rzwuktxcjfpamlonbgyieqdvhs", "q", "qeiygbnolmapfjcxtkuwzrdvhs"),
        ],
    )
    def test_reverse_prefix(self, word: str, ch: str, expected: str):
        result = run_reverse_prefix(Solution, word, ch)
        assert_reverse_prefix(result, expected)

    @pytest.mark.parametrize(
        "word, ch, expected",
        [
            pytest.param("a" * 249 + "b", "b", "b" + "a" * 249, id="last-char"),
            pytest.param("a" * 250, "z", "a" * 250, id="absent"),
        ],
    )
    def test_reverse_prefix_near_limits(self, word: str, ch: str, expected: str):
        result = run_reverse_prefix(Solution, word, ch)
        assert_reverse_prefix(result, expected)
