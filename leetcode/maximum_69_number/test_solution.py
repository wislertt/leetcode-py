import pytest

from leetcode_py import logged_test

from .helpers import assert_maximum_69_number, run_maximum_69_number
from .solution import Solution


class TestMaximum69Number:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "num, expected",
        [
            (9669, 9969),
            (9996, 9999),
            (9999, 9999),
            (6, 9),
            (9, 9),
            (66, 96),
            (69, 99),
            (96, 99),
            (99, 99),
            (666, 966),
            (696, 996),
            (969, 999),
            (6666, 9666),
            (6999, 9999),
            (9696, 9996),
            (9966, 9996),
        ],
    )
    def test_maximum_69_number(self, num: int, expected: int):
        result = run_maximum_69_number(Solution, num)
        assert_maximum_69_number(result, expected)
