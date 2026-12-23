import pytest

from leetcode_py import logged_test

from .helpers import assert_truncate_sentence, run_truncate_sentence
from .solution import Solution


class TestTruncateSentence:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, k, expected",
        [
            ("Hello how are you Contestant", 4, "Hello how are you"),
            ("What is the solution to this problem", 4, "What is the solution"),
            ("chopper is not a tanuki", 5, "chopper is not a tanuki"),
            ("a", 1, "a"),
            ("Hello", 1, "Hello"),
            ("Hello World", 1, "Hello"),
            ("Hello World", 2, "Hello World"),
            ("HELLO hello HeLLo", 2, "HELLO hello"),
            ("go go go go go", 3, "go go go"),
            ("a b c d e f g", 6, "a b c d e f"),
            ("alpha beta gamma delta", 1, "alpha"),
            ("I am learning to code in Python", 5, "I am learning to code"),
            ("short sentence with a longwordattheveryend", 4, "short sentence with a"),
            ("zebra yak xerus wolf vole", 5, "zebra yak xerus wolf vole"),
        ],
    )
    def test_truncate_sentence(self, s: str, k: int, expected: str):
        result = run_truncate_sentence(Solution, s, k)
        assert_truncate_sentence(result, expected)

    @pytest.mark.parametrize(
        "s, k, expected",
        [
            ("a " * 249 + "ab", 1, "a"),
            ("a " * 249 + "ab", 249, "a " * 248 + "a"),
            ("a " * 249 + "ab", 250, "a " * 249 + "ab"),
            ("Z" * 500, 1, "Z" * 500),
        ],
    )
    def test_truncate_sentence_near_limits(self, s: str, k: int, expected: str):
        result = run_truncate_sentence(Solution, s, k)
        assert_truncate_sentence(result, expected)
