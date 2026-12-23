import pytest

from leetcode_py import logged_test

from .helpers import assert_get_kth, run_get_kth
from .solution import Solution


class TestSortIntegersByThePowerValue:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "lo, hi, k, expected",
        [
            (12, 15, 2, 13),
            (7, 11, 4, 7),
            (1, 1, 1, 1),
            (1000, 1000, 1, 1000),
            (1, 2, 2, 2),
            (3, 3, 1, 3),
            (1, 10, 1, 1),
            (1, 10, 10, 9),
            (10, 20, 5, 13),
            (100, 200, 37, 198),
            (500, 600, 101, 553),
            (1, 1000, 1, 1),
            (1, 1000, 500, 606),
            (1, 1000, 1000, 871),
            (999, 1000, 1, 999),
        ],
    )
    def test_get_kth(self, lo: int, hi: int, k: int, expected: int):
        result = run_get_kth(Solution, lo, hi, k)
        assert_get_kth(result, expected)
