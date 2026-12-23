import pytest

from leetcode_py import logged_test

from .helpers import assert_maximum_binary_string, run_maximum_binary_string
from .solution import Solution


class TestMaximumBinaryStringAfterChange:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "binary, expected",
        [
            ("000110", "111011"),
            ("01", "01"),
            ("1", "1"),
            ("0", "0"),
            ("00", "10"),
            ("10", "10"),
            ("11", "11"),
            ("11111", "11111"),
            ("00000", "11110"),
            ("1100", "1110"),
            ("0111", "0111"),
            ("1010101", "1110111"),
            ("111000", "111110"),
            ("000111", "110111"),
            ("1101101011", "1111011111"),
            ("10100011", "11110111"),
            ("01101110010", "11110111111"),
            ("00001010101001", "11111111011111"),
        ],
    )
    def test_maximum_binary_string(self, binary: str, expected: str):
        result = run_maximum_binary_string(Solution, binary)
        assert_maximum_binary_string(result, expected)

    @pytest.mark.parametrize(
        "binary, expected",
        [
            pytest.param("0" * 100000, "1" * 99999 + "0", id="all-zeros"),
            pytest.param("1" * 100000, "1" * 100000, id="all-ones"),
            pytest.param("10" * 50000, "1" * 50000 + "0" + "1" * 49999, id="alternating"),
            pytest.param("1" * 99999 + "0", "1" * 99999 + "0", id="last-zero"),
        ],
    )
    def test_maximum_binary_string_near_limits(self, binary: str, expected: str):
        result = run_maximum_binary_string(Solution, binary)
        assert_maximum_binary_string(result, expected)
