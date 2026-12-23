import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_effort, run_minimum_effort
from .solution import Solution


class TestMinimumInitialEnergyToFinishTasks:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "tasks, expected",
        [
            ([[1, 2], [2, 4], [4, 8]], 8),
            ([[1, 3], [2, 4], [10, 11], [10, 12], [8, 9]], 32),
            ([[1, 7], [2, 8], [3, 9], [4, 10], [5, 11], [6, 12]], 27),
            ([[1, 1]], 1),
            ([[1, 10000]], 10000),
            ([[10000, 10000]], 10000),
            ([[5, 5], [5, 5], [5, 5]], 15),
            ([[1, 5], [1, 5], [1, 5]], 7),
            ([[2, 3], [3, 4], [4, 5]], 10),
            ([[1, 100], [50, 50]], 100),
            ([[9, 9], [1, 9]], 10),
            ([[18, 32], [2, 4]], 32),
            ([[9, 28], [1, 21], [1, 3]], 29),
            ([[13, 16], [15, 25], [19, 35], [12, 22]], 62),
            ([[16, 25], [18, 25], [6, 22], [7, 15], [7, 17]], 61),
            ([[1, 9], [10, 12], [9, 15], [19, 24], [12, 19], [18, 35]], 71),
            ([[11, 17], [15, 35], [5, 11], [15, 28], [10, 10], [9, 18], [17, 33]], 82),
        ],
    )
    def test_minimum_effort(self, tasks: list[list[int]], expected: int):
        result = run_minimum_effort(Solution, tasks)
        assert_minimum_effort(result, expected)

    @pytest.mark.parametrize(
        "tasks, expected",
        [
            ([[10000, 10000]] * 100000, 1000000000),
            ([[1, 10000]] * 100000, 109999),
            ([[1, 1]] * 100000, 100000),
            ([[i % 10000 + 1, 10000] for i in range(100000)], 500050000),
        ],
    )
    def test_minimum_effort_near_limits(self, tasks: list[list[int]], expected: int):
        result = run_minimum_effort(Solution, tasks)
        assert_minimum_effort(result, expected)
