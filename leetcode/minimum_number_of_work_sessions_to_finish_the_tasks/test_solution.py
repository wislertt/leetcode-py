import pytest

from leetcode_py import logged_test

from .helpers import assert_min_sessions, run_min_sessions
from .solution import Solution


class TestMinimumNumberOfWorkSessionsToFinishTheTasks:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "tasks, session_time, expected",
        [
            ([1, 2, 3], 3, 2),
            ([3, 1, 3, 1, 1], 8, 2),
            ([1, 2, 3, 4, 5], 15, 1),
            ([1], 1, 1),
            ([10], 15, 1),
            ([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 1, 14),
            ([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 14, 1),
            ([10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10], 15, 14),
            ([10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10], 10, 14),
            ([5, 5, 5, 5, 5, 5], 10, 3),
            ([7, 8, 7, 8], 15, 2),
            ([2, 3, 3, 4, 4, 4], 10, 2),
            ([9, 8, 8, 4, 6], 14, 3),
            ([5, 10, 2, 7, 8, 2], 13, 3),
            ([3, 6, 2, 2, 3, 6, 9, 1, 10], 14, 3),
            ([9, 9, 7, 6, 4, 1, 7, 10, 4, 1, 10, 4], 12, 7),
            ([2, 10, 3, 9, 7, 8, 2, 1, 7, 1, 1, 7, 10, 5], 15, 5),
        ],
    )
    def test_min_sessions(self, tasks: list[int], session_time: int, expected: int):
        result = run_min_sessions(Solution, tasks, session_time)
        assert_min_sessions(result, expected)
