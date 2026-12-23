import pytest

from leetcode_py import logged_test

from .helpers import assert_get_no_zero_integers, run_get_no_zero_integers
from .solution import Solution


class TestConvertIntegerToTheSumOfTwoNoZeroIntegers:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (2, [1, 1]),
            (11, [2, 9]),
            (3, [1, 2]),
            (9, [1, 8]),
            (10, [1, 9]),
            (19, [1, 18]),
            (20, [1, 19]),
            (100, [1, 99]),
            (101, [2, 99]),
            (111, [12, 99]),
            (1000, [1, 999]),
            (1001, [2, 999]),
            (1010, [11, 999]),
            (4102, [111, 3991]),
            (5000, [1, 4999]),
            (9999, [1, 9998]),
            (10000, [1, 9999]),
        ],
    )
    def test_get_no_zero_integers(self, n: int, expected: list[int]):
        result = run_get_no_zero_integers(Solution, n)
        assert_get_no_zero_integers(result, expected)
