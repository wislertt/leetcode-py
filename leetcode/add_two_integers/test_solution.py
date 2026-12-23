import pytest

from leetcode_py import logged_test

from .helpers import assert_sum, run_sum
from .solution import Solution


class TestAddTwoIntegers:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "num1, num2, expected",
        [
            (12, 5, 17),
            (-10, 4, -6),
            (0, 0, 0),
            (1, 1, 2),
            (-1, 1, 0),
            (100, 100, 200),
            (-100, -100, -200),
            (100, -100, 0),
            (-100, 100, 0),
            (0, -100, -100),
            (100, 0, 100),
            (37, -58, -21),
            (-45, -27, -72),
            (64, 36, 100),
        ],
    )
    def test_sum(self, num1: int, num2: int, expected: int):
        result = run_sum(Solution, num1, num2)
        assert_sum(result, expected)
