import pytest

from leetcode_py import logged_test

from .helpers import assert_matrix_rank_transform, run_matrix_rank_transform
from .solution import Solution


class TestRankTransformOfAMatrix:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "matrix, expected",
        [
            ([[1, 2], [3, 4]], [[1, 2], [2, 3]]),
            ([[7, 7], [7, 7]], [[1, 1], [1, 1]]),
            (
                [[20, -21, 14], [-19, 4, 19], [22, -47, 24], [-19, 4, 19]],
                [[4, 2, 3], [1, 3, 4], [5, 1, 6], [1, 3, 4]],
            ),
            ([[5]], [[1]]),
            ([[-1000000000, 1000000000]], [[1, 2]]),
            ([[1000000000], [-1000000000], [0]], [[3], [1], [2]]),
            ([[1, 2, 3, 4, 5]], [[1, 2, 3, 4, 5]]),
            ([[5], [4], [4], [1]], [[3], [2], [2], [1]]),
            ([[1, 0], [0, 1]], [[2, 1], [1, 2]]),
            ([[2, 1, 1], [1, 3, 1], [1, 1, 4]], [[2, 1, 1], [1, 2, 1], [1, 1, 2]]),
            (
                [[-37, -50, -3, 44], [-37, 46, 13, -32], [47, -42, -3, -40], [-17, -22, -39, 24]],
                [[2, 1, 4, 6], [2, 6, 5, 4], [5, 2, 4, 3], [4, 3, 1, 5]],
            ),
            ([[-1, 2, -1], [-2, -1, 1], [0, 0, 1]], [[2, 4, 2], [1, 2, 4], [3, 3, 4]]),
            (
                [[-1, 2, 0, -1, 1], [1, -2, 3, -1, 3], [2, -1, -3, 2, -3], [-2, -2, 0, 0, -3]],
                [[3, 6, 4, 3, 5], [4, 2, 6, 3, 6], [5, 3, 1, 5, 1], [2, 2, 4, 4, 1]],
            ),
            (
                [
                    [3, 10, -2, 10],
                    [-7, -4, -9, -10],
                    [-2, 10, 3, 10],
                    [5, 7, 3, 6],
                    [-8, 1, 2, -10],
                ],
                [[5, 11, 3, 11], [3, 4, 2, 1], [4, 11, 7, 11], [8, 10, 7, 9], [2, 5, 6, 1]],
            ),
            (
                [
                    [1, -3, 0, 3, 4, 0],
                    [-1, 0, -4, -1, -1, 3],
                    [2, 2, -4, 2, -4, -3],
                    [0, -1, -4, 0, -2, 4],
                    [1, 4, -1, -2, 1, 0],
                    [-4, 4, -1, 3, -3, -4],
                ],
                [
                    [6, 1, 4, 8, 9, 4],
                    [4, 5, 1, 4, 4, 6],
                    [7, 7, 1, 7, 1, 2],
                    [5, 4, 1, 5, 3, 7],
                    [6, 9, 3, 1, 6, 4],
                    [1, 9, 3, 8, 2, 1],
                ],
            ),
            (
                [
                    [79, -74, 9, -34, -86, 99, -22],
                    [20, -71, -100, 10, 41, 26, 49],
                    [-36, 57, 56, -43, -23, 68, -54],
                    [82, -21, -89, 75, 15, -16, -56],
                    [4, 37, -93, 23, 55, 91, -74],
                ],
                [
                    [10, 2, 9, 7, 1, 14, 8],
                    [9, 3, 1, 8, 11, 10, 12],
                    [7, 11, 10, 6, 8, 12, 5],
                    [11, 5, 3, 10, 9, 6, 4],
                    [8, 10, 2, 9, 12, 13, 3],
                ],
            ),
        ],
    )
    def test_matrix_rank_transform(self, matrix: list[list[int]], expected: list[list[int]]):
        result = run_matrix_rank_transform(Solution, matrix)
        assert_matrix_rank_transform(result, expected)

    @pytest.mark.parametrize(
        "matrix, expected",
        [
            ([[0] * 500 for _ in range(500)], [[1] * 500 for _ in range(500)]),
            (
                [[r * 500 + c for c in range(500)] for r in range(500)],
                [[r + c + 1 for c in range(500)] for r in range(500)],
            ),
            (
                [[10**9 - r - c for c in range(500)] for r in range(500)],
                [[999 - r - c for c in range(500)] for r in range(500)],
            ),
            (
                [[10**9 if r == c else -(10**9) for c in range(500)] for r in range(500)],
                [[2 if r == c else 1 for c in range(500)] for r in range(500)],
            ),
        ],
    )
    def test_matrix_rank_transform_near_limits(
        self, matrix: list[list[int]], expected: list[list[int]]
    ):
        result = run_matrix_rank_transform(Solution, matrix)
        assert_matrix_rank_transform(result, expected)
