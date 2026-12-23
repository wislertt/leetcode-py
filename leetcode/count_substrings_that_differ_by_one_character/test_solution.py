import pytest

from leetcode_py import logged_test

from .helpers import assert_count_substrings, run_count_substrings
from .solution import Solution


class TestCountSubstringsThatDifferByOneCharacter:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, t, expected",
        [
            ("aba", "baba", 6),
            ("ab", "bb", 3),
            ("a", "a", 0),
            ("a", "b", 1),
            ("abc", "abc", 6),
            ("aaaa", "aaaa", 0),
            ("abc", "xyz", 9),
            ("abe", "bbc", 10),
            ("computer", "computation", 90),
            ("z", "abcdefg", 7),
            ("abcdefg", "z", 7),
            ("ababab", "bababa", 18),
            ("ccbcc", "ccaccaa", 39),
            ("bbbaaaaaaa", "babaacbb", 111),
            ("abbacbbbcaaaabc", "aaabcbbbbabbacb", 286),
            ("babaaaaaabcaccbabcbbcbabaccabc", "acccbacacbcabacbbcbaacaac", 1045),
        ],
    )
    def test_count_substrings(self, s: str, t: str, expected: int):
        result = run_count_substrings(Solution, s, t)
        assert_count_substrings(result, expected)

    @pytest.mark.parametrize(
        "s, t, expected",
        [
            ("a" * 100, "b" * 100, 10000),
            ("a" * 100, "a" * 100, 0),
            ("a" * 100, "a" * 99 + "b", 5050),
        ],
    )
    def test_count_substrings_near_limits(self, s: str, t: str, expected: int):
        result = run_count_substrings(Solution, s, t)
        assert_count_substrings(result, expected)
