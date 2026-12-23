import pytest

from leetcode_py import logged_test

from .helpers import assert_diagonal_sort, run_diagonal_sort
from .solution import Solution


class TestSortTheMatrixDiagonally:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "mat, expected",
        [
            (
                [[3, 3, 1, 1], [2, 2, 1, 2], [1, 1, 1, 2]],
                [[1, 1, 1, 1], [1, 2, 2, 2], [1, 2, 3, 3]],
            ),
            (
                [
                    [11, 25, 66, 1, 69, 7],
                    [23, 55, 17, 45, 15, 52],
                    [75, 31, 36, 44, 58, 8],
                    [22, 27, 33, 25, 68, 4],
                    [84, 28, 14, 11, 5, 50],
                ],
                [
                    [5, 17, 4, 1, 52, 7],
                    [11, 11, 25, 45, 8, 69],
                    [14, 23, 25, 44, 58, 15],
                    [22, 27, 31, 36, 50, 66],
                    [84, 28, 75, 33, 55, 68],
                ],
            ),
            ([[1]], [[1]]),
            ([[100]], [[100]]),
            ([[5, 4, 3, 2, 1]], [[5, 4, 3, 2, 1]]),
            ([[5], [4], [3], [2], [1]], [[5], [4], [3], [2], [1]]),
            ([[2, 1], [1, 1]], [[1, 1], [1, 2]]),
            ([[9, 1], [1, 2]], [[2, 1], [1, 9]]),
            ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[1, 2, 3], [4, 5, 6], [7, 8, 9]]),
            ([[9, 8, 7], [6, 5, 4], [3, 2, 1]], [[1, 4, 7], [2, 5, 8], [3, 6, 9]]),
            ([[7, 7, 7], [7, 7, 7]], [[7, 7, 7], [7, 7, 7]]),
            ([[100, 1, 100], [1, 100, 1], [100, 1, 1]], [[1, 1, 100], [1, 100, 1], [100, 1, 100]]),
            (
                [[52, 63, 20, 78, 53], [100, 67, 95, 11, 54]],
                [[52, 63, 11, 54, 53], [100, 67, 95, 20, 78]],
            ),
            (
                [[41, 1], [53, 90], [3, 38], [85, 85], [8, 100]],
                [[41, 1], [38, 90], [3, 53], [85, 85], [8, 100]],
            ),
            (
                [[53, 38, 97, 92], [8, 93, 27, 50], [100, 56, 26, 81], [28, 47, 63, 17]],
                [[17, 27, 50, 92], [8, 26, 38, 97], [47, 56, 53, 81], [28, 100, 63, 93]],
            ),
            (
                [
                    [4, 5, 22],
                    [84, 62, 63],
                    [43, 100, 25],
                    [100, 18, 14],
                    [70, 70, 34],
                    [20, 52, 96],
                ],
                [
                    [4, 5, 22],
                    [14, 25, 63],
                    [18, 84, 62],
                    [70, 34, 100],
                    [52, 96, 43],
                    [20, 70, 100],
                ],
            ),
        ],
    )
    def test_diagonal_sort(self, mat: list[list[int]], expected: list[list[int]]):
        result = run_diagonal_sort(Solution, mat)
        assert_diagonal_sort(result, expected)

    @pytest.mark.parametrize(
        "mat, expected",
        [
            ([[100] * 100 for _ in range(100)], [[100] * 100 for _ in range(100)]),
            ([list(range(100, 0, -1))], [list(range(100, 0, -1))]),
            ([[v] for v in range(100, 0, -1)], [[v] for v in range(100, 0, -1)]),
            (
                [[100 - i] * 100 for i in range(100)],
                [
                    [100 - (max(0, i - j) + min(99, 99 + i - j) - i) for j in range(100)]
                    for i in range(100)
                ],
            ),
        ],
    )
    def test_diagonal_sort_near_limits(self, mat: list[list[int]], expected: list[list[int]]):
        result = run_diagonal_sort(Solution, mat)
        assert_diagonal_sort(result, expected)
