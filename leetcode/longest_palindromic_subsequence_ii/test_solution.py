import pytest

from leetcode_py import logged_test

from .helpers import assert_longest_palindrome_subseq, run_longest_palindrome_subseq
from .solution import Solution


class TestLongestPalindromicSubsequenceII:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("bbabab", 4),
            ("dcbccacdb", 4),
            ("a", 0),
            ("ab", 0),
            ("aa", 2),
            ("aaaa", 2),
            ("abba", 4),
            ("abcba", 4),
            ("abab", 2),
            ("abcabcabb", 4),
            ("aabbaa", 4),
            ("abcddcba", 8),
            ("abbbbbba", 4),
            ("abcdefghij", 0),
            ("ababababab", 8),
            ("zyzzyxzyxy", 6),
            ("aabbccddccbbaa", 8),
            ("caaddadbbaaddcabcacababcbbacccbccaba", 18),
            ("daddcdaaabbdcaccacbdcadcdaaaccacbb", 18),
            ("adadddcdbbbadbabbdacbbcddbacaaadcaadcdcbb", 20),
        ],
    )
    def test_longest_palindrome_subseq(self, s: str, expected: int):
        result = run_longest_palindrome_subseq(Solution, s)
        assert_longest_palindrome_subseq(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("a" * 250, 2, id="all-a"),
            pytest.param("ab" * 125, 248, id="alternating-ab"),
            pytest.param("abcdefghijklmnopqrstuvwxy" * 10, 18, id="cycle-25"),
            pytest.param(
                "abcdefghijklmnopqrstuvwxy" * 5 + "yxwvutsrqponmlkjihgfedcba" * 5,
                250,
                id="mirrored",
            ),
        ],
    )
    def test_longest_palindrome_subseq_near_limits(self, s: str, expected: int):
        result = run_longest_palindrome_subseq(Solution, s)
        assert_longest_palindrome_subseq(result, expected)
