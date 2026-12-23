import pytest

from leetcode_py import logged_test

from .helpers import assert_query_string, run_query_string
from .solution import Solution


class TestBinaryStringWithSubstringsRepresenting1ToN:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, n, expected",
        [
            ("0110", 3, True),
            ("0110", 4, False),
            ("1", 1, True),
            ("0", 1, False),
            ("0000", 1, False),
            ("1", 2, False),
            ("10", 2, True),
            ("01", 2, False),
            ("1111", 3, False),
            ("110", 3, True),
            ("1", 1000000000, False),
            ("0101010101010101010101010101010101010101", 1000000000, False),
            ("0001011100", 7, True),
            ("0001011100", 8, False),
            ("000001111101110011010110001010010000", 31, True),
            ("000001111101110011010110001010010000", 32, False),
            ("111001101110", 7, True),
            ("111001101110", 8, False),
            ("10011111111011010001", 11, True),
            ("10011111111011010001", 12, False),
            ("111011110010001100111110001010", 15, True),
            ("111011110010001100111110001010", 16, False),
            ("100100111101111000101010110010000110001111011", 19, True),
            ("100100111101111000101010110010000110001111011", 20, False),
        ],
    )
    def test_query_string(self, s: str, n: int, expected: bool):
        result = run_query_string(Solution, s, n)
        assert_query_string(result, expected)
