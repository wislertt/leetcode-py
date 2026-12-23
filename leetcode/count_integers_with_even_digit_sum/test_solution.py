import pytest

from leetcode_py import logged_test

from .helpers import assert_count_even, run_count_even
from .solution import Solution


class TestCountIntegersWithEvenDigitSum:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "num, expected",
        [
            (4, 2),
            (30, 14),
            (1, 0),
            (2, 1),
            (9, 4),
            (10, 4),
            (11, 5),
            (19, 9),
            (20, 10),
            (21, 10),
            (99, 49),
            (100, 49),
            (101, 50),
            (199, 99),
            (200, 100),
            (998, 499),
            (999, 499),
            (1000, 499),
        ],
    )
    def test_count_even(self, num: int, expected: int):
        result = run_count_even(Solution, num)
        assert_count_even(result, expected)
