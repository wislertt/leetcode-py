import pytest

from leetcode_py import logged_test

from .helpers import assert_equal_digit_frequency, run_equal_digit_frequency
from .solution import Solution


class TestUniqueSubstringsWithEqualDigitFrequency:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("1212", 5),
            ("12321", 9),
            ("0", 1),
            ("7", 1),
            ("11", 2),
            ("10", 3),
            ("1111111", 7),
            ("0123456789", 55),
            ("000111", 9),
            ("112233", 11),
            ("121212", 7),
            ("1221", 6),
            ("9988776655", 24),
            ("0102030405", 19),
            ("123123123", 13),
            ("1112", 5),
            ("01234567890123456789", 101),
            ("00101101110110", 12),
            ("1222012221120211011000202", 31),
            ("0647055531354545861881291447869889616108", 87),
            ("343434434443334333333334334444333334434444333343443333434434", 129),
        ],
    )
    def test_equal_digit_frequency(self, s: str, expected: int):
        result = run_equal_digit_frequency(Solution, s)
        assert_equal_digit_frequency(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("1" * 1000, 1000, id="all-ones"),
            pytest.param("1234567890" * 100, 1081, id="repeated-all-digits"),
            pytest.param("10" * 500, 1001, id="alternating"),
        ],
    )
    def test_equal_digit_frequency_near_limits(self, s: str, expected: int):
        result = run_equal_digit_frequency(Solution, s)
        assert_equal_digit_frequency(result, expected)
