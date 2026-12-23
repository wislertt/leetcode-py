import pytest

from leetcode_py import logged_test

from .helpers import assert_xor_operation, run_xor_operation
from .solution import Solution


class TestXorOperationInAnArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, start, expected",
        [
            (5, 0, 8),
            (4, 3, 8),
            (1, 7, 7),
            (1, 0, 0),
            (10, 5, 2),
            (1, 1000, 1000),
            (1000, 0, 0),
            (1000, 1000, 0),
            (999, 999, 997),
            (2, 1, 2),
            (3, 2, 0),
            (6, 1, 2),
            (7, 4, 18),
            (837, 445, 2117),
            (899, 619, 617),
            (475, 432, 1382),
            (757, 876, 2388),
            (883, 595, 593),
        ],
    )
    def test_xor_operation(self, n: int, start: int, expected: int):
        result = run_xor_operation(Solution, n, start)
        assert_xor_operation(result, expected)
