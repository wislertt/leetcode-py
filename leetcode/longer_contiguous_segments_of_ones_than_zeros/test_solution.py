import pytest

from leetcode_py import logged_test

from .helpers import assert_check_zero_ones, run_check_zero_ones
from .solution import Solution


class TestLongerContiguousSegmentsOfOnesThanZeros:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("1101", True),
            ("111000", False),
            ("110100010", False),
            ("1", True),
            ("0", False),
            ("10", False),
            ("01", False),
            ("11", True),
            ("00", False),
            ("110", True),
            ("100", False),
            ("1010101", False),
            ("0110", True),
            ("1001110", True),
            ("000111111", True),
            ("0001111000", True),
            ("0110111", True),
            ("111001100001", False),
            ("11000100001100111010", False),
        ],
    )
    def test_check_zero_ones(self, s: str, expected: bool):
        result = run_check_zero_ones(Solution, s)
        assert_check_zero_ones(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            ("1" * 100, True),
            ("0" * 100, False),
            ("1" * 50 + "0" * 50, False),
            ("1" * 51 + "0" * 49, True),
            ("10" * 50, False),
            ("1" * 34 + "0" * 33 + "1" * 33, True),
        ],
    )
    def test_check_zero_ones_near_limits(self, s: str, expected: bool):
        result = run_check_zero_ones(Solution, s)
        assert_check_zero_ones(result, expected)
