import pytest

from leetcode_py import logged_test

from .helpers import assert_arrange_words, run_arrange_words
from .solution import Solution


class TestRearrangeWordsInASentence:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "text, expected",
        [
            ("Leetcode is cool", "Is cool leetcode"),
            ("Keep calm and code on", "On and keep calm code"),
            ("To be or not to be", "To be or to be not"),
            ("A", "A"),
            ("Hello", "Hello"),
            ("Ab c", "C ab"),
            ("Aa bb cc", "Aa bb cc"),
            ("Zz yy x", "X zz yy"),
            ("I am a student of this school", "I a am of this school student"),
            ("Ccc bb a", "A bb ccc"),
            ("A bb ccc dddd", "A bb ccc dddd"),
            ("Same same same", "Same same same"),
            ("Bab ca bbc bbcbc acbba aacc", "Ca bab bbc aacc bbcbc acbba"),
            ("Ccac bacb cacc babc a bab abbb ca ab", "A ca ab bab ccac bacb cacc babc abbb"),
        ],
    )
    def test_arrange_words(self, text: str, expected: str):
        result = run_arrange_words(Solution, text)
        assert_arrange_words(result, expected)

    @pytest.mark.parametrize(
        "text, expected",
        [
            pytest.param("A" + "a" * 99999, "A" + "a" * 99999, id="one-long-word"),
            pytest.param("Aaa" + " b" * 49998, "B" + " b" * 49997 + " aaa", id="many-words"),
        ],
    )
    def test_arrange_words_near_limits(self, text: str, expected: str):
        result = run_arrange_words(Solution, text)
        assert_arrange_words(result, expected)
