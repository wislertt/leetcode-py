import pytest

from leetcode_py import logged_test

from .helpers import assert_longest_palindrome, run_longest_palindrome
from .solution import Solution


class TestMaximizePalindromeLengthFromSubsequences:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "word1, word2, expected",
        [
            ("cacb", "cbba", 5),
            ("ab", "ab", 3),
            ("aa", "bb", 0),
            ("a", "a", 2),
            ("a", "b", 0),
            ("z", "az", 3),
            ("abc", "cba", 6),
            ("aaaa", "a", 5),
            ("abcda", "xyz", 0),
            ("aaxyz", "bbb", 0),
            ("abcde", "edcba", 10),
            ("ab", "ba", 4),
            ("xaaax", "x", 5),
            ("acbc", "acaac", 5),
            ("bdabca", "ddbaadcc", 8),
            ("ddba", "acc", 2),
            ("abcc", "adb", 4),
            ("cccda", "ccbccc", 8),
            ("ccbacdab", "dcbacb", 9),
        ],
    )
    def test_longest_palindrome(self, word1: str, word2: str, expected: int):
        result = run_longest_palindrome(Solution, word1, word2)
        assert_longest_palindrome(result, expected)

    @pytest.mark.parametrize(
        "word1, word2, expected",
        [
            pytest.param("a" * 1000, "a" * 1000, 2000, id="all-a"),
            pytest.param("a" * 1000, "b" * 1000, 0, id="no-shared-letter"),
            pytest.param("ab" * 500, "ba" * 500, 2000, id="mirrored"),
        ],
    )
    def test_longest_palindrome_near_limits(self, word1: str, word2: str, expected: int):
        result = run_longest_palindrome(Solution, word1, word2)
        assert_longest_palindrome(result, expected)
