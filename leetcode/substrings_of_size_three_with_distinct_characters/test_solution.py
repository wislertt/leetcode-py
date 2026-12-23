import pytest

from leetcode_py import logged_test

from .helpers import assert_count_good_substrings, run_count_good_substrings
from .solution import Solution


class TestSubstringsOfSizeThreeWithDistinctCharacters:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("xyzzaz", 1),
            ("aababcabc", 4),
            ("a", 0),
            ("ab", 0),
            ("abc", 1),
            ("aaa", 0),
            ("aab", 0),
            ("aba", 0),
            ("abb", 0),
            ("abcd", 2),
            ("abcabcabc", 7),
            ("aabbcc", 0),
            ("abcdefghijklmnopqrstuvwxyz", 24),
            ("zzzzzzzzzz", 0),
            ("dacbbacdadad", 5),
            ("dcacccbcbadcbabaaaccabaabdbaca", 10),
            ("dbbcccddddabcbcddcacdbacbdaccdccbbcccabacdcddaccadddbcddabad", 21),
        ],
    )
    def test_count_good_substrings(self, s: str, expected: int):
        result = run_count_good_substrings(Solution, s)
        assert_count_good_substrings(result, expected)

    @pytest.mark.parametrize("s, expected", [(("abc" * 34)[:100], 98), ("a" * 100, 0)])
    def test_count_good_substrings_near_limits(self, s: str, expected: int):
        result = run_count_good_substrings(Solution, s)
        assert_count_good_substrings(result, expected)
