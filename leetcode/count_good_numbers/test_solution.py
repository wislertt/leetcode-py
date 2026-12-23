import pytest

from leetcode_py import logged_test

from .helpers import assert_count_good_numbers, run_count_good_numbers
from .solution import Solution


class TestCountGoodNumbers:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (1, 5),
            (4, 400),
            (50, 564908303),
            (2, 20),
            (3, 100),
            (5, 2000),
            (6, 8000),
            (13, 320000000),
            (14, 279999993),
            (100, 564490093),
            (1001, 180104935),
            (1000000007, 1000000002),
            (1000000000000, 857412984),
            (999999999999999, 927853604),
            (1000000000000000, 711414395),
        ],
    )
    def test_count_good_numbers(self, n: int, expected: int):
        result = run_count_good_numbers(Solution, n)
        assert_count_good_numbers(result, expected)
