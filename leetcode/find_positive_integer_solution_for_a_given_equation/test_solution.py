import pytest

from leetcode_py import logged_test

from .helpers import assert_find_solution, run_find_solution
from .solution import Solution


class TestFindPositiveIntegerSolutionForAGivenEquation:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "function_id, z, expected",
        [
            (1, 5, [[1, 4], [2, 3], [3, 2], [4, 1]]),
            (2, 5, [[1, 5], [5, 1]]),
            (1, 1, []),
            (1, 2, [[1, 1]]),
            (2, 1, [[1, 1]]),
            (2, 12, [[1, 12], [2, 6], [3, 4], [4, 3], [6, 2], [12, 1]]),
            (2, 97, [[1, 97], [97, 1]]),
            (3, 11, [[1, 10], [2, 7], [3, 2]]),
            (4, 11, [[2, 3], [7, 2], [10, 1]]),
            (5, 50, [[1, 7], [5, 5], [7, 1]]),
            (5, 3, []),
            (6, 36, [[1, 5], [2, 4], [3, 3], [4, 2], [5, 1]]),
            (6, 35, []),
            (7, 9, [[1, 2], [2, 1]]),
            (7, 91, [[3, 4], [4, 3]]),
            (8, 11, [[1, 5], [2, 3], [3, 2], [5, 1]]),
            (9, 25, [[2, 7], [5, 5], [8, 3], [11, 1]]),
            (
                2,
                100,
                [
                    [1, 100],
                    [2, 50],
                    [4, 25],
                    [5, 20],
                    [10, 10],
                    [20, 5],
                    [25, 4],
                    [50, 2],
                    [100, 1],
                ],
            ),
        ],
    )
    def test_find_solution(self, function_id: int, z: int, expected: list[list[int]]):
        result = run_find_solution(Solution, function_id, z)
        assert_find_solution(result, expected)

    @pytest.mark.parametrize(
        "function_id, z, expected", [(1, 100, [[x, 100 - x] for x in range(1, 100)])]
    )
    def test_find_solution_near_limits(self, function_id: int, z: int, expected: list[list[int]]):
        result = run_find_solution(Solution, function_id, z)
        assert_find_solution(result, expected)
