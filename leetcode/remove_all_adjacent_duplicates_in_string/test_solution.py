import pytest

from leetcode_py import logged_test

from .helpers import assert_remove_duplicates, run_remove_duplicates
from .solution import Solution


class TestRemoveAllAdjacentDuplicatesInString:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("abbaca", "ca"),
            ("azxxzy", "ay"),
            ("a", "a"),
            ("aa", ""),
            ("aaa", "a"),
            ("aaaa", ""),
            ("ab", "ab"),
            ("aba", "aba"),
            ("abba", ""),
            ("aabbcc", ""),
            ("abcddcba", ""),
            ("abcdefg", "abcdefg"),
            ("abcddcbz", "az"),
            ("mississippi", "m"),
            ("zzabccbayy", ""),
            ("abababab", "abababab"),
            ("zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz", "z"),
            ("abbbbbbabcaa", "bc"),
            ("aaacaccbbccbabcaabcc", "acababcb"),
            ("bbbbbbaacbbacbaccacbacababbbcc", "cacbcbacabab"),
        ],
    )
    def test_remove_duplicates(self, s: str, expected: str):
        result = run_remove_duplicates(Solution, s)
        assert_remove_duplicates(result, expected)
