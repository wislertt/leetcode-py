import pytest

from leetcode_py import logged_test

from .helpers import assert_last_substring, run_last_substring
from .solution import Solution


class TestLastSubstringInLexicographicalOrder:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("abab", "bab"),
            ("leetcode", "tcode"),
            ("a", "a"),
            ("z", "z"),
            ("aa", "aa"),
            ("ab", "b"),
            ("ba", "ba"),
            ("zzzz", "zzzz"),
            ("abcdef", "f"),
            ("fedcba", "fedcba"),
            ("cacacb", "cb"),
            ("cbcacbcb", "cbcb"),
            ("babab", "babab"),
            ("zazbzazc", "zc"),
            ("bbabbabbb", "bbb"),
            ("abcabcabcab", "cabcabcab"),
            ("xyzxyzxyzz", "zz"),
            ("banana", "nana"),
            ("zyzyzxzyzyzy", "zyzyzy"),
            ("yzyyyzyyyzyzyyzzzzyzyyyyzyzzzz", "zzzzyzyyyyzyzzzz"),
            (
                "abbbbcbccccbbbbbcbacbbcbaaabbaabcbacabbbbcccaaabca",
                "ccccbbbbbcbacbbcbaaabbaabcbacabbbbcccaaabca",
            ),
        ],
    )
    def test_last_substring(self, s: str, expected: str):
        result = run_last_substring(Solution, s)
        assert_last_substring(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("z" * 400000, "z" * 400000, id="all-z"),
            pytest.param("a" * 399999 + "b", "b", id="b-at-the-end"),
            pytest.param("ab" * 200000, "b" + "ab" * 199999, id="ab-repeated"),
            pytest.param("z" * 199999 + "a" + "z" * 200000, "z" * 200000, id="a-near-the-middle"),
            pytest.param(
                "z" * 200000 + "a" + "z" * 199999,
                "z" * 200000 + "a" + "z" * 199999,
                id="a-in-the-middle",
            ),
            pytest.param(
                "abcdefghijklmnopqrstuvwxyz" * 15384,
                "z" + "abcdefghijklmnopqrstuvwxyz" * 15383,
                id="alphabet-repeated",
            ),
        ],
    )
    def test_last_substring_near_limits(self, s: str, expected: str):
        result = run_last_substring(Solution, s)
        assert_last_substring(result, expected)
