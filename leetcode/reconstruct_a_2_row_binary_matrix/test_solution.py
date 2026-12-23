import pytest

from leetcode_py import logged_test

from .helpers import assert_reconstruct_matrix, run_reconstruct_matrix
from .solution import Solution


class TestReconstructA2RowBinaryMatrix:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "upper, lower, colsum, expected",
        [
            (2, 1, [1, 1, 1], [[1, 1, 0], [0, 0, 1]]),
            (2, 3, [2, 2, 1, 1], []),
            (
                5,
                5,
                [2, 1, 2, 0, 1, 0, 1, 2, 0, 1],
                [[1, 1, 1, 0, 1, 0, 0, 1, 0, 0], [1, 0, 1, 0, 0, 0, 1, 1, 0, 1]],
            ),
            (0, 0, [0], [[0], [0]]),
            (1, 0, [1], [[1], [0]]),
            (0, 1, [1], [[0], [1]]),
            (1, 1, [2], [[1], [1]]),
            (0, 0, [1], []),
            (1, 0, [0], []),
            (1, 1, [0, 2], [[0, 1], [0, 1]]),
            (3, 2, [2, 2, 2], []),
            (0, 3, [1, 1, 1], [[0, 0, 0], [1, 1, 1]]),
            (3, 0, [1, 1, 1], [[1, 1, 1], [0, 0, 0]]),
            (2, 2, [1, 1, 1, 1], [[1, 1, 0, 0], [0, 0, 1, 1]]),
            (4, 4, [2, 2, 2, 2], [[1, 1, 1, 1], [1, 1, 1, 1]]),
            (1, 3, [2, 0, 1, 1], [[1, 0, 0, 0], [1, 0, 1, 1]]),
            (3, 3, [2, 0, 1, 1], []),
            (3, 0, [2, 1, 0], []),
        ],
    )
    def test_reconstruct_matrix(
        self, upper: int, lower: int, colsum: list[int], expected: list[list[int]]
    ):
        result = run_reconstruct_matrix(Solution, upper, lower, colsum)
        assert_reconstruct_matrix(result, expected, upper, lower, colsum)

    @pytest.mark.parametrize(
        "upper, lower, colsum, expected",
        [
            pytest.param(100000, 100000, [2] * 100000, [[1] * 100000, [1] * 100000], id="all-twos"),
            pytest.param(
                50000,
                50000,
                [1] * 100000,
                [[1] * 50000 + [0] * 50000, [0] * 50000 + [1] * 50000],
                id="all-ones",
            ),
            pytest.param(0, 0, [0] * 100000, [[0] * 100000, [0] * 100000], id="all-zeros"),
            pytest.param(0, 0, [0] * 99999 + [1], [], id="infeasible-sum"),
            pytest.param(100000, 0, [2] * 50000 + [0] * 50000, [], id="infeasible-twos"),
        ],
    )
    def test_reconstruct_matrix_near_limits(
        self, upper: int, lower: int, colsum: list[int], expected: list[list[int]]
    ):
        result = run_reconstruct_matrix(Solution, upper, lower, colsum)
        assert_reconstruct_matrix(result, expected, upper, lower, colsum)
