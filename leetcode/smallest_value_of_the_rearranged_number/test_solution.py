import pytest

from leetcode_py import logged_test

from .helpers import assert_smallest_number, run_smallest_number
from .solution import Solution


class TestSmallestValueOfTheRearrangedNumber:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "num, expected",
        [
            (310, 103),
            (-7605, -7650),
            (0, 0),
            (5, 5),
            (-5, -5),
            (10, 10),
            (-10, -10),
            (100, 100),
            (21, 12),
            (-12, -21),
            (1111, 1111),
            (123456789, 123456789),
            (987654321, 123456789),
            (-123456789, -987654321),
            (9000001, 1000009),
            (-9000001, -9100000),
            (2050302, 2000235),
            (1000000000000000, 1000000000000000),
            (-1000000000000000, -1000000000000000),
            (999999999999999, 999999999999999),
            (908070605040302, 200000003456789),
            (-908070605040302, -987654320000000),
        ],
    )
    def test_smallest_number(self, num: int, expected: int):
        result = run_smallest_number(Solution, num)
        assert_smallest_number(result, expected)
