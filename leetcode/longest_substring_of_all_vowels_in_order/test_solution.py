import pytest

from leetcode_py import logged_test

from .helpers import assert_longest_beautiful_substring, run_longest_beautiful_substring
from .solution import Solution


class TestLongestSubstringOfAllVowelsInOrder:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "word, expected",
        [
            ("aeiaaioaaaaeiiiiouuuooaauuaeiu", 13),
            ("aeeeiiiioooauuuaeiou", 5),
            ("a", 0),
            ("aeiou", 5),
            ("uoiea", 0),
            ("aaaeeeooo", 0),
            ("uaeio", 0),
            ("aeoiu", 0),
            ("aaaaaaeiiiioou", 14),
            ("aeiouaeiou", 5),
            ("aeiouaaeeiioouu", 10),
            ("aeioaeiou", 5),
            ("aeiouuuaeio", 7),
            ("eiouaeiouae", 5),
            ("aaeiaeiouu", 6),
        ],
    )
    def test_longest_beautiful_substring(self, word: str, expected: int):
        result = run_longest_beautiful_substring(Solution, word)
        assert_longest_beautiful_substring(result, expected)

    @pytest.mark.parametrize(
        "word, expected",
        [
            pytest.param("a" * 500000, 0, id="all-a"),
            pytest.param("a" * 499996 + "eiou", 500000, id="one-full-run"),
            pytest.param("aeiou" * 100000, 5, id="many-short-runs"),
            pytest.param(
                "a" * 100000 + "e" * 100000 + "i" * 100000 + "o" * 100000 + "u" * 100000,
                500000,
                id="equal-blocks",
            ),
            pytest.param("u" * 250000 + "a" * 249996 + "eiou", 250000, id="run-at-end"),
        ],
    )
    def test_longest_beautiful_substring_near_limits(self, word: str, expected: int):
        result = run_longest_beautiful_substring(Solution, word)
        assert_longest_beautiful_substring(result, expected)
