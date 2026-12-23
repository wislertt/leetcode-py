import pytest

from leetcode_py import logged_test

from .helpers import assert_count_valid_words, run_count_valid_words
from .solution import Solution


class TestNumberOfValidWordsInASentence:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "sentence, expected",
        [
            ("cat and  dog", 3),
            ("!this  1-s b8d!", 0),
            ("alice and  bob are playing stone-game10", 5),
            ("a", 1),
            ("1", 0),
            ("!", 1),
            ("-", 0),
            ("a-b. afad ba-c a! !", 5),
            ("-ab ab- a-b-c a!b c.,", 0),
            ("a-, a-! -a. ,a", 0),
            ("ab, cd! . ,", 4),
            ("   lead and trail   ", 3),
            ("dog dog dog", 3),
            ("a-b, a--b a1-b !!", 1),
            ("b!b a! 11 a 1b ! a.. !", 4),
            ("- .! ! !!b ! b. b!. .,", 3),
            ("a! a 11! b, - .-, , .-", 4),
            ("ba -., !a ,! a.a !! ! 1b", 2),
        ],
    )
    def test_count_valid_words(self, sentence: str, expected: int):
        result = run_count_valid_words(Solution, sentence)
        assert_count_valid_words(result, expected)

    @pytest.mark.parametrize(
        "sentence, expected",
        [
            pytest.param("a " * 500, 500, id="many-words"),
            pytest.param("a" * 1000, 1, id="one-long-word"),
            pytest.param("a-" * 500, 0, id="many-hyphens"),
            pytest.param(" " * 999 + ".", 1, id="leading-spaces"),
        ],
    )
    def test_count_valid_words_near_limits(self, sentence: str, expected: int):
        result = run_count_valid_words(Solution, sentence)
        assert_count_valid_words(result, expected)
