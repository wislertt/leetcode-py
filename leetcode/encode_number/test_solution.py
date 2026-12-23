import pytest

from leetcode_py import logged_test

from .helpers import assert_encode, run_encode
from .solution import Solution


class TestEncodeNumber:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "num, expected",
        [
            (23, "1000"),
            (107, "101100"),
            (0, ""),
            (1, "0"),
            (2, "1"),
            (3, "00"),
            (4, "01"),
            (5, "10"),
            (6, "11"),
            (7, "000"),
            (8, "001"),
            (14, "111"),
            (15, "0000"),
            (30, "1111"),
            (31, "00000"),
            (1023, "0000000000"),
            (65535, "0000000000000000"),
            (999999999, "11011100110101100101000000000"),
            (1000000000, "11011100110101100101000000001"),
        ],
    )
    def test_encode(self, num: int, expected: str):
        result = run_encode(Solution, num)
        assert_encode(result, expected)
