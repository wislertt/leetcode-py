import pytest

from leetcode_py import logged_test

from .helpers import assert_num_special, run_num_special
from .solution import Solution


class TestSpecialPositionsInABinaryMatrix:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "mat, expected",
        [
            ([[1, 0, 0], [0, 0, 1], [1, 0, 0]], 1),
            ([[1, 0, 0], [0, 1, 0], [0, 0, 1]], 3),
            ([[0]], 0),
            ([[1]], 1),
            ([[0, 0], [0, 0]], 0),
            ([[1, 1], [1, 1]], 0),
            ([[0, 0, 1, 0]], 1),
            ([[1, 0, 1, 0]], 0),
            ([[0], [1], [0]], 1),
            ([[1], [1], [0]], 0),
            ([[0, 0, 1], [0, 1, 0], [1, 0, 0]], 3),
            ([[1, 0, 0], [1, 0, 0], [0, 0, 1]], 1),
            ([[0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 1, 0], [0, 0, 0, 0]], 2),
            ([[1, 1, 0], [0, 0, 0], [0, 0, 1]], 1),
        ],
    )
    def test_num_special(self, mat: list[list[int]], expected: int):
        result = run_num_special(Solution, mat)
        assert_num_special(result, expected)

    @pytest.mark.parametrize(
        "mat, expected",
        [
            ([[int(i == j) for j in range(100)] for i in range(100)], 100),
            ([[1] * 100 for _ in range(100)], 0),
            ([[0] * 100 for _ in range(100)], 0),
            ([[int(i == 99 and j == 99) for j in range(100)] for i in range(100)], 1),
        ],
    )
    def test_num_special_near_limits(self, mat: list[list[int]], expected: int):
        result = run_num_special(Solution, mat)
        assert_num_special(result, expected)
