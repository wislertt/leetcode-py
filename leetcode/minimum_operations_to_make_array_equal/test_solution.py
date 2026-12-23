import pytest

from leetcode_py import logged_test

from .helpers import assert_min_operations, run_min_operations
from .solution import Solution


class TestMinimumOperationsToMakeArrayEqual:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (1, 0),
            (2, 1),
            (3, 2),
            (4, 4),
            (5, 6),
            (6, 9),
            (7, 12),
            (8, 16),
            (11, 30),
            (100, 2500),
            (101, 2550),
            (999, 249500),
            (9999, 24995000),
            (10000, 25000000),
        ],
    )
    def test_min_operations(self, n: int, expected: int):
        result = run_min_operations(Solution, n)
        assert_min_operations(result, expected)
