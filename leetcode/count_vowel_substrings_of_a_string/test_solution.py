import pytest

from leetcode_py import logged_test

from .helpers import assert_count_vowel_substrings, run_count_vowel_substrings
from .solution import Solution


class TestCountVowelSubstringsOfAString:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "word, expected",
        [
            ("aeiouu", 2),
            ("unicornarihan", 0),
            ("cuaieuouac", 7),
            ("a", 0),
            ("b", 0),
            ("aeiou", 1),
            ("uoiea", 1),
            ("aeio", 0),
            ("aeiobu", 0),
            ("aeiouaeiou", 21),
            ("aaaaeiou", 4),
            ("aeiouuuu", 4),
            ("aeioubaeiou", 2),
            ("bcdfgaeiouxyz", 1),
            ("iuoueuoauuii", 13),
            ("eouaaibbooiueueioiee", 1),
            ("iaaoeeeeauiuueaeuouiaaoioeaauo", 251),
        ],
    )
    def test_count_vowel_substrings(self, word: str, expected: int):
        result = run_count_vowel_substrings(Solution, word)
        assert_count_vowel_substrings(result, expected)

    @pytest.mark.parametrize(
        "word, expected", [("aeiou" * 20, 4656), ("a" * 100, 0), ("a" * 96 + "eiou", 96)]
    )
    def test_count_vowel_substrings_near_limits(self, word: str, expected: int):
        result = run_count_vowel_substrings(Solution, word)
        assert_count_vowel_substrings(result, expected)
