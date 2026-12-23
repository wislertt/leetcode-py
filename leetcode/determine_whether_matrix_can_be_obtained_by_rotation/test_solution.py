import pytest

from leetcode_py import logged_test

from .helpers import assert_find_rotation, run_find_rotation
from .solution import Solution


class TestDetermineWhetherMatrixCanBeObtainedByRotation:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "mat, target, expected",
        [
            ([[0, 1], [1, 0]], [[1, 0], [0, 1]], True),
            ([[0, 1], [1, 1]], [[1, 0], [0, 1]], False),
            ([[0, 0, 0], [0, 1, 0], [1, 1, 1]], [[1, 1, 1], [0, 1, 0], [0, 0, 0]], True),
            ([[0]], [[0]], True),
            ([[1]], [[1]], True),
            ([[0]], [[1]], False),
            ([[1, 1], [0, 0]], [[1, 1], [0, 0]], True),
            ([[1, 0, 0], [1, 0, 0], [1, 1, 0]], [[1, 1, 1], [1, 0, 0], [0, 0, 0]], True),
            ([[1, 0, 0], [1, 0, 0], [1, 1, 0]], [[0, 1, 1], [0, 0, 1], [0, 0, 1]], True),
            ([[1, 0, 0], [1, 0, 0], [1, 1, 0]], [[0, 0, 0], [0, 0, 1], [1, 1, 1]], True),
            ([[1, 0, 0], [1, 0, 0], [1, 1, 0]], [[0, 0, 1], [0, 0, 1], [0, 1, 1]], False),
            ([[1, 1], [0, 0]], [[1, 0], [0, 1]], False),
            (
                [[0, 1, 0, 0], [1, 1, 1, 1], [1, 1, 1, 1], [1, 0, 1, 0]],
                [[0, 1, 1, 0], [0, 1, 1, 1], [1, 1, 1, 0], [0, 1, 1, 1]],
                True,
            ),
            (
                [[0, 1, 0, 0], [1, 1, 1, 1], [1, 1, 1, 1], [1, 0, 1, 0]],
                [[1, 0, 1, 1], [0, 0, 0, 0], [0, 0, 0, 0], [0, 1, 0, 1]],
                False,
            ),
        ],
    )
    def test_find_rotation(self, mat: list[list[int]], target: list[list[int]], expected: bool):
        result = run_find_rotation(Solution, mat, target)
        assert_find_rotation(result, expected)

    @pytest.mark.parametrize(
        "mat, target, expected",
        [
            ([[1] * 10 for _ in range(10)], [[1] * 10 for _ in range(10)], True),
            ([[1] * 10] + [[0] * 10 for _ in range(9)], [[1] + [0] * 9 for _ in range(10)], True),
            ([[0] * 10 for _ in range(10)], [[0] * 10 for _ in range(9)] + [[0] * 9 + [1]], False),
        ],
    )
    def test_find_rotation_near_limits(
        self, mat: list[list[int]], target: list[list[int]], expected: bool
    ):
        result = run_find_rotation(Solution, mat, target)
        assert_find_rotation(result, expected)
