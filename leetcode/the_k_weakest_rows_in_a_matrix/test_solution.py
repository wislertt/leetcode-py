import pytest

from leetcode_py import logged_test

from .helpers import assert_k_weakest_rows, run_k_weakest_rows
from .solution import Solution


class TestTheKWeakestRowsInAMatrix:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "mat, k, expected",
        [
            (
                [
                    [1, 1, 0, 0, 0],
                    [1, 1, 1, 1, 0],
                    [1, 0, 0, 0, 0],
                    [1, 1, 0, 0, 0],
                    [1, 1, 1, 1, 1],
                ],
                3,
                [2, 0, 3],
            ),
            ([[1, 0, 0, 0], [1, 1, 1, 1], [1, 0, 0, 0], [1, 0, 0, 0]], 2, [0, 2]),
            ([[0, 0], [0, 0]], 1, [0]),
            ([[1, 1], [1, 1]], 2, [0, 1]),
            ([[1, 1], [0, 0]], 1, [1]),
            ([[1, 0, 0], [1, 0, 0], [1, 0, 0]], 3, [0, 1, 2]),
            ([[0, 0, 0], [1, 0, 0], [1, 1, 0], [1, 1, 1]], 4, [0, 1, 2, 3]),
            ([[1, 1, 1], [1, 1, 0], [1, 0, 0], [0, 0, 0]], 2, [3, 2]),
            (
                [
                    [1, 1, 1, 1, 1],
                    [0, 0, 0, 0, 0],
                    [1, 1, 1, 1, 1],
                    [0, 0, 0, 0, 0],
                    [1, 1, 1, 0, 0],
                ],
                4,
                [1, 3, 4, 0],
            ),
            (
                [
                    [1, 1, 1, 1],
                    [1, 1, 1, 1],
                    [1, 1, 0, 0],
                    [1, 1, 1, 1],
                    [1, 1, 0, 0],
                    [0, 0, 0, 0],
                ],
                5,
                [5, 2, 4, 0, 1],
            ),
            (
                [
                    [1, 1, 1, 1, 1, 0],
                    [1, 1, 0, 0, 0, 0],
                    [1, 1, 1, 1, 0, 0],
                    [1, 1, 1, 1, 0, 0],
                    [1, 1, 1, 1, 1, 0],
                    [1, 0, 0, 0, 0, 0],
                ],
                3,
                [5, 1, 2],
            ),
            (
                [[1, 1, 0, 0], [1, 1, 1, 0], [1, 0, 0, 0], [1, 1, 0, 0], [0, 0, 0, 0]],
                4,
                [4, 2, 0, 3],
            ),
            ([[1, 1], [1, 1], [1, 1], [1, 0], [1, 0]], 4, [3, 4, 0, 1]),
            ([[1, 0], [1, 1], [0, 0], [1, 0]], 2, [2, 0]),
            ([[1, 1, 1, 1], [1, 1, 1, 0], [1, 1, 1, 1]], 2, [1, 0]),
        ],
    )
    def test_k_weakest_rows(self, mat: list[list[int]], k: int, expected: list[int]):
        result = run_k_weakest_rows(Solution, mat, k)
        assert_k_weakest_rows(result, expected)

    @pytest.mark.parametrize(
        "mat, k, expected",
        [
            ([[1] * 100 for _ in range(100)], 100, list(range(100))),
            ([[0] * 100 for _ in range(100)], 1, [0]),
            ([[1] * (100 - i) + [0] * i for i in range(100)], 3, [99, 98, 97]),
        ],
    )
    def test_k_weakest_rows_near_limits(self, mat: list[list[int]], k: int, expected: list[int]):
        result = run_k_weakest_rows(Solution, mat, k)
        assert_k_weakest_rows(result, expected)
