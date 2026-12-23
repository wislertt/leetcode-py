import pytest

from leetcode_py import logged_test

from .helpers import assert_can_be_typed_words, run_can_be_typed_words
from .solution import Solution


class TestMaximumNumberOfWordsYouCanType:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "text, broken_letters, expected",
        [
            ("hello world", "ad", 1),
            ("leet code", "lt", 1),
            ("leet code", "e", 0),
            ("a", "", 1),
            ("a", "a", 0),
            ("a", "b", 1),
            ("abc def ghi", "", 3),
            ("abc def ghi", "adg", 0),
            ("abc def ghi", "cfi", 0),
            ("abc def ghi", "xyz", 3),
            ("the quick brown fox", "o", 2),
            ("aaa aaa bbb aaa", "b", 3),
            ("apple banana cherry date", "an", 1),
            ("zebra", "abcdefghijklmnopqrstuvwxyz", 0),
            ("one two three four five six", "eo", 1),
        ],
    )
    def test_can_be_typed_words(self, text: str, broken_letters: str, expected: int):
        result = run_can_be_typed_words(Solution, text, broken_letters)
        assert_can_be_typed_words(result, expected)

    @pytest.mark.parametrize(
        "text, broken_letters, expected",
        [
            ("ab " * 3333 + "a", "b", 1),
            ("a" * 10000, "", 1),
            ("a" * 10000, "a", 0),
            ("a " * 4999 + "a", "z", 5000),
        ],
    )
    def test_can_be_typed_words_near_limits(self, text: str, broken_letters: str, expected: int):
        result = run_can_be_typed_words(Solution, text, broken_letters)
        assert_can_be_typed_words(result, expected)
