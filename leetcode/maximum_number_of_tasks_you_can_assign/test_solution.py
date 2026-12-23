import pytest

from leetcode_py import logged_test

from .helpers import assert_max_task_assign, run_max_task_assign
from .solution import Solution


class TestMaximumNumberOfTasksYouCanAssign:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "tasks, workers, pills, strength, expected",
        [
            ([3, 2, 1], [0, 3, 3], 1, 1, 3),
            ([5, 4], [0, 0, 0], 1, 5, 1),
            ([10, 15, 30], [0, 10, 10, 10, 10], 3, 10, 2),
            ([1], [0], 0, 0, 0),
            ([1], [0], 1, 1, 1),
            ([0], [0], 0, 0, 1),
            ([1000000000], [0], 1, 1000000000, 1),
            ([5, 9, 8, 5, 9], [1, 6, 4, 2, 6], 1, 5, 3),
            ([4, 4, 4, 4], [4, 4, 4, 4], 0, 10, 4),
            ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5], 0, 0, 5),
            ([7, 7, 7], [1, 1, 1], 3, 5, 0),
            ([2, 4, 6, 8], [9], 1, 3, 1),
            ([9], [1, 2, 3, 4, 5], 5, 4, 1),
            ([1, 5, 5, 8, 12], [0, 3, 4, 6, 7, 9], 2, 5, 5),
            ([10, 11, 9, 5, 11, 25, 18], [25, 18, 16, 19, 0], 2, 5, 5),
            ([30, 1, 19, 29, 2, 8], [8, 4, 8, 21, 10, 12], 1, 4, 4),
            ([12, 12, 25, 16, 11, 6, 24], [6, 17, 10, 0, 18, 22], 5, 9, 6),
        ],
    )
    def test_max_task_assign(
        self, tasks: list[int], workers: list[int], pills: int, strength: int, expected: int
    ):
        result = run_max_task_assign(Solution, tasks, workers, pills, strength)
        assert_max_task_assign(result, expected)

    @pytest.mark.parametrize(
        "tasks, workers, pills, strength, expected",
        [
            ([0] * 50000, [0] * 50000, 0, 0, 50000),
            ([10**9] * 50000, [0] * 50000, 50000, 10**9, 50000),
            ([10**9] * 50000, [0] * 50000, 25000, 10**9, 25000),
            ([10**9] * 50000, [10**9 - 1] * 50000, 50000, 0, 0),
            (list(range(1, 50001)), list(range(50000)), 100, 1, 49999),
            (list(range(50000)), list(range(50000)), 0, 10**9, 50000),
        ],
    )
    def test_max_task_assign_near_limits(
        self, tasks: list[int], workers: list[int], pills: int, strength: int, expected: int
    ):
        result = run_max_task_assign(Solution, tasks, workers, pills, strength)
        assert_max_task_assign(result, expected)
