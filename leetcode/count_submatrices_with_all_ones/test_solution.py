import pytest

from leetcode_py import logged_test

from .helpers import assert_num_submat, run_num_submat
from .solution import Solution


class TestCountSubmatricesWithAllOnes:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "mat, expected",
        [
            ([[1, 0, 1], [1, 1, 0], [1, 1, 0]], 13),
            ([[0, 1, 1, 0], [0, 1, 1, 1], [1, 1, 1, 0]], 24),
            ([[0]], 0),
            ([[1]], 1),
            ([[1, 1, 1, 1]], 10),
            ([[1], [1], [1], [1]], 10),
            ([[1, 0, 1, 1, 0, 1]], 5),
            ([[1, 1], [1, 1]], 9),
            ([[0, 0, 0], [0, 0, 0]], 0),
            ([[1, 0], [0, 1]], 2),
            ([[1, 1, 1], [1, 1, 1], [1, 1, 1]], 36),
            ([[1, 1, 1], [1, 0, 1], [1, 1, 1]], 20),
            ([[0, 1, 0, 1], [1, 1, 0, 1], [0, 1, 1, 1]], 18),
            ([[0, 0, 0, 1], [1, 1, 1, 1], [1, 0, 0, 0], [0, 1, 1, 1]], 20),
            ([[1, 1, 1], [0, 1, 1], [1, 1, 1], [1, 0, 0], [0, 1, 0]], 27),
            (
                [
                    [0, 0, 0, 0, 0, 1],
                    [1, 1, 0, 1, 1, 0],
                    [1, 1, 1, 1, 1, 1],
                    [0, 0, 1, 0, 1, 0],
                    [1, 1, 0, 0, 1, 0],
                    [1, 1, 0, 1, 1, 1],
                ],
                62,
            ),
        ],
    )
    def test_num_submat(self, mat: list[list[int]], expected: int):
        result = run_num_submat(Solution, mat)
        assert_num_submat(result, expected)

    @pytest.mark.parametrize(
        "mat, expected",
        [
            ([[1] * 150 for _ in range(150)], 128255625),
            ([[0] * 150 for _ in range(150)], 0),
            ([[(r + c) % 2 for c in range(150)] for r in range(150)], 11250),
            ([[int(c != 75) for c in range(150)] for _ in range(150)], 63703125),
            ([[1] * 150], 11325),
            ([[1] for _ in range(150)], 11325),
        ],
    )
    def test_num_submat_near_limits(self, mat: list[list[int]], expected: int):
        result = run_num_submat(Solution, mat)
        assert_num_submat(result, expected)
