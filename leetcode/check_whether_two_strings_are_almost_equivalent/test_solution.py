import pytest

from leetcode_py import logged_test

from .helpers import assert_check_almost_equivalent, run_check_almost_equivalent
from .solution import Solution


class TestCheckWhetherTwoStringsAreAlmostEquivalent:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "word1, word2, expected",
        [
            ("aaaa", "bccb", False),
            ("abcdeef", "abaaacc", True),
            ("cccddabba", "babababab", True),
            ("a", "a", True),
            ("a", "z", True),
            ("aaa", "bbb", True),
            ("aaaa", "bbbb", False),
            ("aaaaz", "zzzza", True),
            ("aaaaa", "abbbb", False),
            ("abcd", "wxyz", True),
            ("zzzzyyy", "yyyyzzz", True),
            ("abcdefghijklmnopqrstuvwxyz", "zyxwvutsrqponmlkjihgfedcba", True),
            ("abcabcabc", "aaabbbccc", True),
            ("bbbbbcc", "ccccccc", False),
            ("ccabba", "cbbaca", True),
            ("ccacaaabcb", "aabcabcaac", True),
            ("bccabbbbbcbbbba", "bbccabacaccacaa", False),
            ("acbaacbbbaaccabacbcb", "cbabcacaacabcababcbc", True),
        ],
    )
    def test_check_almost_equivalent(self, word1: str, word2: str, expected: bool):
        result = run_check_almost_equivalent(Solution, word1, word2)
        assert_check_almost_equivalent(result, expected)

    @pytest.mark.parametrize(
        "word1, word2, expected",
        [
            ("a" * 100, "a" * 100, True),
            ("a" * 100, "b" * 100, False),
            ("a" * 100, "a" * 97 + "bbb", True),
            ("a" * 100, "a" * 96 + "bbbb", False),
            ("abcd" * 25, "dcba" * 25, True),
        ],
    )
    def test_check_almost_equivalent_near_limits(self, word1: str, word2: str, expected: bool):
        result = run_check_almost_equivalent(Solution, word1, word2)
        assert_check_almost_equivalent(result, expected)
