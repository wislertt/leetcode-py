import pytest

from leetcode_py import logged_test

from .helpers import assert_max_value, run_max_value
from .solution import Solution


class TestMaximumValueAtAGivenIndexInABoundedArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, index, max_sum, expected",
        [
            (4, 2, 6, 2),
            (6, 1, 10, 3),
            (1, 0, 1, 1),
            (1, 0, 24, 24),
            (3, 2, 18, 7),
            (5, 0, 5, 1),
            (5, 2, 9, 3),
            (5, 2, 8, 2),
            (8, 7, 14, 4),
            (9, 4, 90, 12),
            (8, 3, 100, 14),
            (1, 0, 1000000000, 1000000000),
            (1000000000, 0, 1000000000, 1),
            (2, 1, 1000000000, 500000000),
            (3, 1, 1000000000, 333333334),
            (1000000000, 500000000, 1000000000, 1),
        ],
    )
    def test_max_value(self, n: int, index: int, max_sum: int, expected: int):
        result = run_max_value(Solution, n, index, max_sum)
        assert_max_value(result, expected)
