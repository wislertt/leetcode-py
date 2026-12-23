import pytest

from leetcode_py import logged_test

from .helpers import assert_digits_count, run_digits_count
from .solution import Solution


class TestDigitCountInRange:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "d, low, high, expected",
        [
            (1, 1, 13, 6),
            (3, 100, 250, 35),
            (0, 1, 1, 0),
            (1, 1, 1, 1),
            (0, 1, 9, 0),
            (0, 1, 10, 1),
            (0, 10, 10, 1),
            (9, 1, 9, 1),
            (5, 6, 9, 0),
            (2, 22, 22, 2),
            (0, 100, 100, 2),
            (0, 99, 101, 3),
            (0, 1, 100, 11),
            (9, 1, 99, 20),
            (7, 77, 777, 220),
            (0, 1000, 1010, 23),
            (1, 111, 1111, 415),
            (0, 1, 1000, 192),
            (4, 1234, 5678, 2395),
            (8, 9999, 10000, 0),
            (6, 54321, 98765, 28390),
            (0, 100000, 200000, 50005),
            (0, 1, 200000000, 148888897),
            (1, 1, 200000000, 260000000),
            (2, 1, 200000000, 160000001),
            (9, 1, 200000000, 160000000),
            (0, 200000000, 200000000, 8),
            (2, 200000000, 200000000, 1),
            (1, 100000000, 200000000, 180000000),
            (9, 199999999, 200000000, 8),
            (5, 12345678, 187654321, 143257168),
            (0, 99999999, 100000001, 15),
            (9, 36, 48, 1),
            (5, 351, 446, 19),
            (0, 14806, 16852, 609),
            (5, 214615, 362771, 79436),
            (5, 33320453, 86229220, 47753654),
            (9, 33159576, 109155972, 62754350),
        ],
    )
    def test_digits_count(self, d: int, low: int, high: int, expected: int):
        result = run_digits_count(Solution, d, low, high)
        assert_digits_count(result, expected)
