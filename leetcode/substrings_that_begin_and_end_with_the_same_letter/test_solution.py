import pytest

from leetcode_py import logged_test

from .helpers import assert_number_of_substrings, run_number_of_substrings
from .solution import Solution


class TestSubstringsThatBeginAndEndWithTheSameLetter:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("abcba", 7),
            ("abacad", 9),
            ("a", 1),
            ("z", 1),
            ("aa", 3),
            ("ab", 2),
            ("aba", 4),
            ("abc", 3),
            ("aaaaa", 15),
            ("aabb", 6),
            ("abab", 6),
            ("zzyzz", 11),
            ("abcdefghijklmnopqrstuvwxyz", 26),
            ("mississippi", 24),
            ("aaabbbaa", 21),
            ("babcacbababbcaa", 48),
            ("edcddbddbbdbdbedbeeeccbcedbddb", 142),
            ("msogkwxqlgbpvplgsqlsjktqbydframruezzvalhzkaueyejmglmjidsfuhl", 122),
        ],
    )
    def test_number_of_substrings(self, s: str, expected: int):
        result = run_number_of_substrings(Solution, s)
        assert_number_of_substrings(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("a" * 100000, 5000050000, id="all-a"),
            pytest.param("ab" * 50000, 2500050000, id="alternating-ab"),
        ],
    )
    def test_number_of_substrings_near_limits(self, s: str, expected: int):
        result = run_number_of_substrings(Solution, s)
        assert_number_of_substrings(result, expected)
