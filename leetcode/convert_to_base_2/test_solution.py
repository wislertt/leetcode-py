import pytest

from leetcode_py import logged_test

from .helpers import assert_base_neg2, run_base_neg2
from .solution import Solution


class TestConvertToBase2:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (2, "110"),
            (3, "111"),
            (4, "100"),
            (0, "0"),
            (1, "1"),
            (5, "101"),
            (6, "11010"),
            (7, "11011"),
            (8, "11000"),
            (10, "11110"),
            (15, "10011"),
            (16, "10000"),
            (21, "10101"),
            (42, "1111110"),
            (85, "1010101"),
            (100, "110100100"),
            (170, "111111110"),
            (1023, "10000000011"),
            (1024, "10000000000"),
            (123456, "1100010011001000000"),
            (357913941, "10101010101010101010101010101"),
            (357913942, "1101010101010101010101010101010"),
            (536870912, "1100000000000000000000000000000"),
            (999999999, "1001100111011111101111000000011"),
            (1000000000, "1001100111011111101111000000000"),
        ],
    )
    def test_base_neg2(self, n: int, expected: str):
        result = run_base_neg2(Solution, n)
        assert_base_neg2(result, expected)
