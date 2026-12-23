import pytest

from leetcode_py import logged_test

from .helpers import assert_min_number_of_semesters, run_min_number_of_semesters
from .solution import Solution


class TestParallelCoursesII:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, relations, k, expected",
        [
            (4, [[2, 1], [3, 1], [1, 4]], 2, 3),
            (5, [[2, 1], [3, 1], [4, 1], [1, 5]], 2, 4),
            (1, [], 1, 1),
            (2, [], 1, 2),
            (2, [], 2, 1),
            (2, [[2, 1]], 2, 2),
            (4, [[1, 2], [2, 3], [3, 4]], 4, 4),
            (5, [[1, 2], [1, 3], [1, 4], [1, 5]], 4, 2),
            (5, [[1, 5], [2, 5], [3, 5], [4, 5]], 3, 3),
            (6, [[1, 4], [4, 5], [5, 6]], 2, 4),
            (7, [[1, 2], [1, 3], [2, 4], [2, 5], [3, 6], [3, 7]], 2, 4),
            (6, [[5, 4]], 2, 3),
            (8, [[1, 5], [1, 6], [8, 5], [5, 4], [6, 4]], 3, 3),
            (
                10,
                [[3, 9], [3, 8], [3, 10], [6, 10], [6, 1], [10, 2], [10, 4], [4, 1], [1, 5]],
                2,
                5,
            ),
            (12, [[7, 6], [7, 2], [6, 2], [8, 9], [4, 11], [9, 11], [11, 5], [1, 10]], 3, 4),
        ],
    )
    def test_min_number_of_semesters(
        self, n: int, relations: list[list[int]], k: int, expected: int
    ):
        result = run_min_number_of_semesters(Solution, n, relations, k)
        assert_min_number_of_semesters(result, expected)

    @pytest.mark.parametrize(
        "n, relations, k, expected",
        [
            (15, [], 1, 15),
            (15, [], 4, 4),
            (15, [], 7, 3),
            (15, [], 15, 1),
            (15, [[i, j] for i in range(1, 16) for j in range(i + 1, 16)], 15, 15),
            (15, [[i, j] for i in range(1, 8) for j in range(8, 16)], 3, 6),
        ],
    )
    def test_min_number_of_semesters_near_limits(
        self, n: int, relations: list[list[int]], k: int, expected: int
    ):
        result = run_min_number_of_semesters(Solution, n, relations, k)
        assert_min_number_of_semesters(result, expected)
