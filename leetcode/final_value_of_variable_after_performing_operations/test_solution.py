import pytest

from leetcode_py import logged_test

from .helpers import assert_final_value_after_operations, run_final_value_after_operations
from .solution import Solution


class TestFinalValueOfVariableAfterPerformingOperations:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "operations, expected",
        [
            (["--X", "X++", "X++"], 1),
            (["++X", "++X", "X++"], 3),
            (["X++", "++X", "--X", "X--"], 0),
            (["++X"], 1),
            (["X++"], 1),
            (["--X"], -1),
            (["X--"], -1),
            (["X--", "--X", "X--"], -3),
            (["++X", "--X"], 0),
            (["X++", "X--", "X++", "X--"], 0),
            (["--X", "--X", "++X", "++X", "++X"], 1),
            (["X++", "--X", "X++", "--X", "++X", "--X"], 0),
            (["++X", "--X", "X++", "X++", "++X", "++X", "X++", "--X"], 4),
            (["X--", "X--", "++X", "++X", "--X", "X--", "X++", "X--", "--X", "X++"], -2),
        ],
    )
    def test_final_value_after_operations(self, operations: list[str], expected: int):
        result = run_final_value_after_operations(Solution, operations)
        assert_final_value_after_operations(result, expected)

    @pytest.mark.parametrize(
        "operations, expected",
        [
            (["++X"] * 100, 100),
            (["X--"] * 100, -100),
            (["X++", "--X"] * 50, 0),
            (["++X", "X++", "X--", "--X"] * 25, 0),
        ],
    )
    def test_final_value_after_operations_near_limits(self, operations: list[str], expected: int):
        result = run_final_value_after_operations(Solution, operations)
        assert_final_value_after_operations(result, expected)
