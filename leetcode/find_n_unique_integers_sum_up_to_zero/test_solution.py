import pytest

from leetcode_py import logged_test

from .helpers import assert_sum_zero, run_sum_zero
from .solution import Solution


class TestFindNUniqueIntegersSumUpToZero:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n",
        [
            (5),
            (3),
            (1),
            (2),
            (4),
            (6),
            (7),
            (8),
            (9),
            (10),
            (11),
            (50),
            (101),
            (500),
            (999),
            (1000),
        ],
    )
    def test_sum_zero(self, n: int):
        result = run_sum_zero(Solution, n)
        assert_sum_zero(result, n)
