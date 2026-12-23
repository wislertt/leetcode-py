import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_sum, run_minimum_sum
from .solution import Solution


class TestMinimumSumOfFourDigitNumberAfterSplittingDigits:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "num, expected",
        [
            (2932, 52),
            (4009, 13),
            (1000, 1),
            (9999, 198),
            (1111, 22),
            (1234, 37),
            (4321, 37),
            (1001, 2),
            (5050, 10),
            (9000, 9),
            (1122, 24),
            (8765, 125),
            (3030, 6),
            (7090, 16),
            (2468, 74),
            (9876, 147),
        ],
    )
    def test_minimum_sum(self, num: int, expected: int):
        result = run_minimum_sum(Solution, num)
        assert_minimum_sum(result, expected)
