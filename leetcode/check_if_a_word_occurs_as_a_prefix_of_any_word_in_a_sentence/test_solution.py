import pytest

from leetcode_py import logged_test

from .helpers import assert_is_prefix_of_word, run_is_prefix_of_word
from .solution import Solution


class TestCheckIfAWordOccursAsAPrefixOfAnyWordInASentence:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "sentence, search_word, expected",
        [
            ("i love eating burger", "burg", 4),
            ("this problem is an easy problem", "pro", 2),
            ("i am tired", "you", -1),
            ("a", "a", 1),
            ("a", "b", -1),
            ("hello", "hello", 1),
            ("hell", "hello", -1),
            ("hello world", "world", 2),
            ("hello world", "orld", -1),
            ("ab abc abcd", "abcd", 3),
            ("leetcode corona", "leetco", 1),
            ("corona leetcode", "leetco", 2),
            ("b b b b a", "a", 5),
            ("same same same", "sam", 1),
            ("ab cd", "bc", -1),
            ("the quick brown fox jumps over the lazy dog", "laz", 8),
        ],
    )
    def test_is_prefix_of_word(self, sentence: str, search_word: str, expected: int):
        result = run_is_prefix_of_word(Solution, sentence, search_word)
        assert_is_prefix_of_word(result, expected)

    @pytest.mark.parametrize(
        "sentence, search_word, expected",
        [
            ("a " * 49 + "ab", "ab", 50),
            ("a" * 100, "a" * 10, 1),
            ("b" * 100, "a" * 10, -1),
            ("b " * 44 + "a" * 10, "a" * 10, 45),
        ],
    )
    def test_is_prefix_of_word_near_limits(self, sentence: str, search_word: str, expected: int):
        result = run_is_prefix_of_word(Solution, sentence, search_word)
        assert_is_prefix_of_word(result, expected)
