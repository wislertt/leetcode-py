import pytest

from leetcode_py import logged_test

from .helpers import assert_largest_integer, run_largest_integer
from .solution import Solution


class TestLargestNumberAfterDigitSwapsByParity:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "num, expected",
        [
            (1234, 3412),
            (65875, 87655),
            (1, 1),
            (10, 10),
            (21, 21),
            (13, 31),
            (24, 42),
            (247, 427),
            (1000000000, 1000000000),
            (999999999, 999999999),
            (13579, 97531),
            (2468, 8642),
            (97531, 97531),
            (1112, 1112),
            (60, 60),
            (100030, 300010),
            (123456789, 987654321),
            (506172839, 986752031),
        ],
    )
    def test_largest_integer(self, num: int, expected: int):
        result = run_largest_integer(Solution, num)
        assert_largest_integer(result, expected)
