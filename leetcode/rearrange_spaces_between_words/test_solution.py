import pytest

from leetcode_py import logged_test

from .helpers import assert_reorder_spaces, run_reorder_spaces
from .solution import Solution


class TestRearrangeSpacesBetweenWords:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "text, expected",
        [
            ("  this   is  a sentence ", "this   is   a   sentence"),
            (" practice   makes   perfect", "practice   makes   perfect "),
            ("hello", "hello"),
            ("a", "a"),
            ("  hello", "hello  "),
            ("hello   ", "hello   "),
            ("   word   ", "word      "),
            ("a b", "a b"),
            ("  a b", "a   b"),
            ("a b c ", "a b c "),
            ("  a  b  c  ", "a    b    c"),
            ("one two three four", "one two three four"),
            ("    go go go    ", "go     go     go"),
            ("a   b c d", "a b c d  "),
            ("    z    y x", "z    y    x "),
        ],
    )
    def test_reorder_spaces(self, text: str, expected: str):
        result = run_reorder_spaces(Solution, text)
        assert_reorder_spaces(result, expected)

    @pytest.mark.parametrize(
        "text, expected",
        [
            ("a" * 100, "a" * 100),
            (" " * 99 + "a", "a" + " " * 99),
            (" " * 98 + "ab", "ab" + " " * 98),
            ("a" + " " * 98 + "b", "a" + " " * 98 + "b"),
            ("a " * 50, "a " * 50),
        ],
    )
    def test_reorder_spaces_near_limits(self, text: str, expected: str):
        result = run_reorder_spaces(Solution, text)
        assert_reorder_spaces(result, expected)
