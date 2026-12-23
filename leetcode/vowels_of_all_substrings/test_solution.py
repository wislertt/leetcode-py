import pytest

from leetcode_py import logged_test

from .helpers import assert_count_vowels, run_count_vowels
from .solution import Solution


class TestVowelsOfAllSubstrings:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "word, expected",
        [
            ("aba", 6),
            ("abc", 3),
            ("ltcd", 0),
            ("a", 1),
            ("b", 0),
            ("aeiou", 35),
            ("bcdfg", 0),
            ("aaaa", 20),
            ("abcde", 10),
            ("zzzza", 5),
            ("azzzz", 5),
            ("zzazz", 9),
            ("leetcode", 58),
            ("programming", 90),
            ("uyiyiouueoybyabzezoe", 888),
            ("bbzxbioiozxbbaxiyeaxyoiiebioziyxozoxuayioibey", 8854),
            ("byeyiubbxuaaezxabyibeoyaiiaizoyxezoiaooyauzyeyzixuyeeixyezyyeobeezaayb", 34164),
        ],
    )
    def test_count_vowels(self, word: str, expected: int):
        result = run_count_vowels(Solution, word)
        assert_count_vowels(result, expected)

    @pytest.mark.parametrize(
        "word, expected",
        [
            pytest.param("a" * 100000, 166671666700000, id="all-vowels"),
            pytest.param("z" * 100000, 0, id="no-vowels"),
            pytest.param("ab" * 50000, 83335833350000, id="alternating"),
        ],
    )
    def test_count_vowels_near_limits(self, word: str, expected: int):
        result = run_count_vowels(Solution, word)
        assert_count_vowels(result, expected)
