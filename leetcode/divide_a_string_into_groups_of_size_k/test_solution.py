import pytest

from leetcode_py import logged_test

from .helpers import assert_divide_string, run_divide_string
from .solution import Solution


class TestDivideAStringIntoGroupsOfSizeK:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, k, fill, expected",
        [
            ("abcdefghi", 3, "x", ["abc", "def", "ghi"]),
            ("abcdefghij", 3, "x", ["abc", "def", "ghi", "jxx"]),
            ("a", 1, "z", ["a"]),
            ("abc", 1, "x", ["a", "b", "c"]),
            ("abc", 3, "x", ["abc"]),
            ("abc", 4, "x", ["abcx"]),
            ("abcd", 3, "a", ["abc", "daa"]),
            ("aaaaaa", 4, "a", ["aaaa", "aaaa"]),
            ("zzzz", 2, "q", ["zz", "zz"]),
            ("hello", 2, "o", ["he", "ll", "oo"]),
            ("leetcode", 5, "y", ["leetc", "odeyy"]),
            ("programming", 4, "k", ["prog", "ramm", "ingk"]),
            ("abcdefghijklmnopqrstuvwxyz", 7, "z", ["abcdefg", "hijklmn", "opqrstu", "vwxyzzz"]),
        ],
    )
    def test_divide_string(self, s: str, k: int, fill: str, expected: list[str]):
        result = run_divide_string(Solution, s, k, fill)
        assert_divide_string(result, expected)

    @pytest.mark.parametrize(
        "s, k, fill, expected",
        [
            ("a" * 100, 100, "b", ["a" * 100]),
            ("a" * 100, 1, "b", ["a"] * 100),
            ("a" * 100, 99, "b", ["a" * 99, "a" + "b" * 98]),
            ("a", 100, "b", ["a" + "b" * 99]),
        ],
    )
    def test_divide_string_near_limits(self, s: str, k: int, fill: str, expected: list[str]):
        result = run_divide_string(Solution, s, k, fill)
        assert_divide_string(result, expected)
