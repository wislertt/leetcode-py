import pytest

from leetcode_py import logged_test

from .helpers import assert_find_ocurrences, run_find_ocurrences
from .solution import Solution


class TestOccurrencesAfterBigram:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "text, first, second, expected",
        [
            ("alice is a good girl she is a good student", "a", "good", ["girl", "student"]),
            ("we will we will rock you", "we", "will", ["we", "rock"]),
            ("a", "a", "a", []),
            ("a b", "a", "b", []),
            ("a b c", "a", "b", ["c"]),
            ("a b c", "b", "a", []),
            ("x a b", "a", "b", []),
            ("a a a", "a", "a", ["a"]),
            ("a a a a a", "a", "a", ["a", "a", "a"]),
            ("a b a b a b", "a", "b", ["a", "a"]),
            ("a b c a b c a b d", "a", "b", ["c", "c", "d"]),
            ("a c b a b", "a", "b", []),
            ("banana good day a goodbye now a good end", "a", "good", ["end"]),
            ("we willing we will go", "we", "will", ["go"]),
            (
                "abcdefghij klmnopqrst z abcdefghij klmnopqrst y",
                "abcdefghij",
                "klmnopqrst",
                ["z", "y"],
            ),
            ("the cat sat on the mat", "the", "dog", []),
            ("a b b ab b a b b ab a b ab ab", "ab", "b", ["a"]),
            ("a b b a a b b b a ab b a ab a b", "a", "a", ["b"]),
            ("ab a a a b ab a b b b ab ab a a b b b a a b b ab ab", "b", "ab", ["a", "ab", "ab"]),
            ("ab ab a ab b a a ab a ab b b ab a ab a ab ab b ab b b", "a", "a", ["ab"]),
        ],
    )
    def test_find_ocurrences(self, text: str, first: str, second: str, expected: list[str]):
        result = run_find_ocurrences(Solution, text, first, second)
        assert_find_ocurrences(result, expected)
