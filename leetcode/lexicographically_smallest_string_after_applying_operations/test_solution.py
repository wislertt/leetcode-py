import pytest

from leetcode_py import logged_test

from .helpers import assert_find_lex_smallest_string, run_find_lex_smallest_string
from .solution import Solution


class TestLexicographicallySmallestStringAfterApplyingOperations:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, a, b, expected",
        [
            ("5525", 9, 2, "2050"),
            ("74", 5, 1, "24"),
            ("0011", 4, 2, "0011"),
            ("00", 1, 1, "00"),
            ("99", 1, 1, "00"),
            ("10", 5, 1, "01"),
            ("43987654", 7, 3, "00553311"),
            ("987654", 2, 4, "509472"),
            ("31415926", 5, 2, "21364654"),
            ("1212121212", 2, 2, "1010101010"),
            ("9876543210", 4, 6, "1098765432"),
            ("5485", 5, 2, "5485"),
            ("325638", 9, 3, "002062"),
            ("40112788", 3, 3, "00117783"),
            ("762812634527", 6, 11, "001836514665"),
            ("9568684741499198", 9, 1, "0000898381333037"),
            ("09390850207489650078", 8, 11, "00054694580588919883"),
        ],
    )
    def test_find_lex_smallest_string(self, s: str, a: int, b: int, expected: str):
        result = run_find_lex_smallest_string(Solution, s, a, b)
        assert_find_lex_smallest_string(result, expected)

    @pytest.mark.parametrize(
        "s, a, b, expected",
        [
            ("9" * 100, 1, 1, "0" * 100),
            ("5" * 100, 2, 99, "11" * 50),
            ("1234567890" * 10, 3, 2, "1032547698" * 10),
            ("9876543210" * 10, 5, 99, "0482604826" * 10),
            ("0123456789" * 10, 9, 50, "0022446688" * 10),
        ],
    )
    def test_find_lex_smallest_string_near_limits(self, s: str, a: int, b: int, expected: str):
        result = run_find_lex_smallest_string(Solution, s, a, b)
        assert_find_lex_smallest_string(result, expected)
