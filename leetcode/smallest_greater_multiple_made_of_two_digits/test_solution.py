import pytest

from leetcode_py import logged_test

from .helpers import assert_find_integer, run_find_integer
from .solution import Solution


class TestSmallestGreaterMultipleMadeOfTwoDigits:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "k, digit1, digit2, expected",
        [
            (2, 0, 2, 20),
            (3, 4, 2, 24),
            (2, 0, 0, -1),
            (1, 0, 0, -1),
            (1, 1, 1, 11),
            (1, 0, 1, 10),
            (1, 9, 8, 8),
            (5, 5, 5, 55),
            (1000, 0, 1, 10000),
            (1000, 1, 1, -1),
            (2, 1, 3, -1),
            (5, 2, 4, -1),
            (7, 7, 7, 77),
            (999, 9, 9, 999999),
            (1000, 0, 7, 7000),
            (13, 4, 6, 4446),
            (99, 1, 0, -1),
            (989, 7, 3, -1),
            (101, 2, 1, 1111),
            (37, 9, 8, 888),
            (396, 1, 2, 2122222212),
            (912, 1, 2, -1),
        ],
    )
    def test_find_integer(self, k: int, digit1: int, digit2: int, expected: int):
        result = run_find_integer(Solution, k, digit1, digit2)
        assert_find_integer(result, expected)
