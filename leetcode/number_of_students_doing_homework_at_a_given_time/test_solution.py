import pytest

from leetcode_py import logged_test

from .helpers import assert_busy_student, run_busy_student
from .solution import Solution


class TestNumberOfStudentsDoingHomeworkAtAGivenTime:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "start_time, end_time, query_time, expected",
        [
            ([1, 2, 3], [3, 2, 7], 4, 1),
            ([4], [4], 4, 1),
            ([4], [4], 5, 0),
            ([4], [4], 3, 0),
            ([1], [1000], 1000, 1),
            ([1000], [1000], 1, 0),
            ([1, 1, 1, 1], [1, 3, 2, 4], 7, 0),
            ([9, 8, 7, 6, 5, 4, 3, 2, 1], [10, 10, 10, 10, 10, 10, 10, 10, 10], 5, 5),
            ([2, 2, 2], [5, 5, 5], 2, 3),
            ([2, 2, 2], [5, 5, 5], 5, 3),
            ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5], 3, 1),
            ([1, 4, 6, 8], [3, 5, 7, 9], 6, 1),
            ([10, 20, 30, 40], [50, 45, 35, 41], 33, 3),
            ([5, 1, 3], [9, 2, 8], 2, 1),
        ],
    )
    def test_busy_student(
        self, start_time: list[int], end_time: list[int], query_time: int, expected: int
    ):
        result = run_busy_student(Solution, start_time, end_time, query_time)
        assert_busy_student(result, expected)

    @pytest.mark.parametrize(
        "start_time, end_time, query_time, expected",
        [
            ([1] * 100, [1000] * 100, 500, 100),
            (list(range(1, 101)), list(range(901, 1001)), 1000, 1),
            ([1] * 100, [1] * 100, 1000, 0),
        ],
    )
    def test_busy_student_near_limits(
        self, start_time: list[int], end_time: list[int], query_time: int, expected: int
    ):
        result = run_busy_student(Solution, start_time, end_time, query_time)
        assert_busy_student(result, expected)
