import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_operations, run_minimum_operations
from .solution import Solution


class TestMinimumOperationsToConvertNumber:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, start, goal, expected",
        [
            ([2, 4, 12], 2, 12, 2),
            ([3, 5, 7], 0, -4, 2),
            ([2, 8, 16], 0, 1, -1),
            ([1], 0, 1, 1),
            ([1], 0, -1, 1),
            ([1], 0, 10, 10),
            ([2], 0, 3, -1),
            ([1000], 1000, 2000, 1),
            ([1000000000], 0, -1000000000, 1),
            ([1000000000], 1000, 1000000000, -1),
            ([-1000000000], 0, 5, -1),
            ([-3], 10, 1, 3),
            ([1], 1000, 1002, -1),
            ([7], 5, 2, 1),
            ([0, 1], 3, 6, 3),
            ([6, -15], 466, 813, 24),
            ([-17, 24, 7], 195, 238, 4),
            ([187, 184, -203, -133], 117, 263, 5),
            ([935, -1380, -1034, 1111, -734, -906], 162, 295, -1),
        ],
    )
    def test_minimum_operations(self, nums: list[int], start: int, goal: int, expected: int):
        result = run_minimum_operations(Solution, nums, start, goal)
        assert_minimum_operations(result, expected)

    @pytest.mark.parametrize(
        "nums, start, goal, expected",
        [
            pytest.param(list(range(1, 1001)), 0, 1000000000, -1, id="unreachable-goal"),
            pytest.param([1], 0, 1000, 1000, id="longest-path"),
            pytest.param(list(range(-500, 500)), 1000, -1000000000, -1, id="mixed-signs"),
        ],
    )
    def test_minimum_operations_near_limits(
        self, nums: list[int], start: int, goal: int, expected: int
    ):
        result = run_minimum_operations(Solution, nums, start, goal)
        assert_minimum_operations(result, expected)
