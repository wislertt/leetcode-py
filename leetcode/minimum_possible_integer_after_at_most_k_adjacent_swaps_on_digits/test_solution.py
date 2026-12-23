import pytest

from leetcode_py import logged_test

from .helpers import assert_min_integer, run_min_integer
from .solution import Solution


class TestMinimumPossibleIntegerAfterAtMostKAdjacentSwapsOnDigits:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "num, k, expected",
        [
            ("4321", 4, "1342"),
            ("100", 1, "010"),
            ("36789", 1000, "36789"),
            ("7", 1, "7"),
            ("10", 1, "01"),
            ("21", 1000000000, "12"),
            ("11111", 3, "11111"),
            ("54321", 1000000000, "12345"),
            ("9000", 2, "0090"),
            ("9000", 3, "0009"),
            ("4321", 1, "3421"),
            ("294984148179", 11, "124498948179"),
            ("5071", 2, "0517"),
            ("31415926", 6, "11324596"),
            ("9876543210", 23, "0139876542"),
            ("100200300400", 9, "000001230400"),
        ],
    )
    def test_min_integer(self, num: str, k: int, expected: str):
        result = run_min_integer(Solution, num, k)
        assert_min_integer(result, expected)

    @pytest.mark.parametrize(
        "num, k, expected",
        [
            pytest.param(
                "9" * 29999 + "1", 1000000000, "1" + "9" * 29999, id="one-travels-to-front"
            ),
            pytest.param(
                "9" * 29999 + "1", 29998, "9" + "1" + "9" * 29998, id="one-short-of-front"
            ),
            pytest.param("1" * 30000, 1000000000, "1" * 30000, id="all-ones"),
            pytest.param(
                "9" * 15000 + "1" * 15000, 1000000000, "1" * 15000 + "9" * 15000, id="halves-swap"
            ),
            pytest.param(
                "987654321" * 3333,
                1000000000,
                "".join(d * 3333 for d in "123456789"),
                id="fully-sorted",
            ),
        ],
    )
    def test_min_integer_near_limits(self, num: str, k: int, expected: str):
        result = run_min_integer(Solution, num, k)
        assert_min_integer(result, expected)
