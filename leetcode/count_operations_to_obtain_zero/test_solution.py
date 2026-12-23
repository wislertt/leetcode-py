import pytest

from leetcode_py import logged_test

from .helpers import assert_count_operations, run_count_operations
from .solution import Solution


class TestCountOperationsToObtainZero:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "num1, num2, expected",
        [
            (2, 3, 3),
            (10, 10, 1),
            (0, 0, 0),
            (0, 5, 0),
            (5, 0, 0),
            (1, 1, 1),
            (5, 4, 5),
            (4, 5, 5),
            (1, 100000, 100000),
            (100000, 1, 100000),
            (100000, 100000, 1),
            (99999, 100000, 100000),
            (0, 100000, 0),
            (100000, 0, 0),
            (12, 8, 3),
            (89, 55, 10),
            (75025, 46368, 24),
            (7, 100, 19),
        ],
    )
    def test_count_operations(self, num1: int, num2: int, expected: int):
        result = run_count_operations(Solution, num1, num2)
        assert_count_operations(result, expected)
