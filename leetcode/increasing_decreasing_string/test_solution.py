import pytest

from leetcode_py import logged_test

from .helpers import assert_sort_string, run_sort_string
from .solution import Solution


class TestIncreasingDecreasingString:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("aaaabbbbcccc", "abccbaabccba"),
            ("rat", "art"),
            ("a", "a"),
            ("zz", "zz"),
            ("ab", "ab"),
            ("ba", "ab"),
            ("leetcode", "cdelotee"),
            ("spo", "ops"),
            ("abcdefg", "abcdefg"),
            ("gfedcba", "abcdefg"),
            ("aaaaaaa", "aaaaaaa"),
            ("azazaz", "azzaaz"),
            ("abbccc", "abccbc"),
            ("cccbba", "abccbc"),
            ("abcdefghijklmnopqrstuvwxyz", "abcdefghijklmnopqrstuvwxyz"),
            ("ecadcadb", "abcdedca"),
            ("aeacddeebceacaa", "abcdeedcaaceeaa"),
            ("ecaddaccacabedccceaecacaccbecd", "abcdeedcbaacdeedcaacecaacccccc"),
        ],
    )
    def test_sort_string(self, s: str, expected: str):
        result = run_sort_string(Solution, s)
        assert_sort_string(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("a" * 500, "a" * 500, id="all-a"),
            pytest.param("ab" * 250, "abba" * 125, id="two-letters"),
            pytest.param("z" * 250 + "a" * 250, "azza" * 125, id="halves"),
        ],
    )
    def test_sort_string_near_limits(self, s: str, expected: str):
        result = run_sort_string(Solution, s)
        assert_sort_string(result, expected)
