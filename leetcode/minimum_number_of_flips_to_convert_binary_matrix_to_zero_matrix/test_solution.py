import pytest

from leetcode_py import logged_test

from .helpers import assert_min_flips, run_min_flips
from .solution import Solution


class TestMinimumNumberOfFlipsToConvertBinaryMatrixToZeroMatrix:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "mat, expected",
        [
            ([[0, 0], [0, 1]], 3),
            ([[0]], 0),
            ([[1, 0, 0], [1, 0, 0]], -1),
            ([[1]], 1),
            ([[1, 1]], 1),
            ([[1, 0]], -1),
            ([[1], [1], [1]], 1),
            ([[1, 1, 1]], 1),
            ([[1, 0, 1]], 2),
            ([[1, 1], [1, 1]], 4),
            ([[0, 0, 0], [0, 0, 0], [0, 0, 0]], 0),
            ([[0, 1, 0], [1, 1, 1], [0, 1, 0]], 1),
            ([[1, 1, 1], [1, 1, 1], [1, 1, 1]], 5),
            ([[1, 0, 0], [0, 0, 0], [0, 0, 0]], 5),
            ([[1, 1, 1], [1, 0, 1], [0, 0, 0]], 6),
            ([[1, 1, 0], [0, 0, 1]], 2),
        ],
    )
    def test_min_flips(self, mat: list[list[int]], expected: int):
        result = run_min_flips(Solution, mat)
        assert_min_flips(result, expected)
