import pytest

from leetcode_py import logged_test

from .helpers import assert_find_diagonal_order, run_find_diagonal_order
from .solution import Solution


class TestDiagonalTraverseII:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [1, 4, 2, 7, 5, 3, 8, 6, 9]),
            (
                [[1, 2, 3, 4, 5], [6, 7], [8], [9, 10, 11], [12, 13, 14, 15, 16]],
                [1, 6, 2, 8, 7, 3, 9, 4, 12, 10, 5, 13, 11, 14, 15, 16],
            ),
            ([[1]], [1]),
            ([[100000]], [100000]),
            ([[1, 2, 3, 4]], [1, 2, 3, 4]),
            ([[1], [2], [3], [4]], [1, 2, 3, 4]),
            ([[1, 2], [3, 4]], [1, 3, 2, 4]),
            ([[1], [2, 3, 4, 5]], [1, 2, 3, 4, 5]),
            ([[1, 2, 3, 4], [5]], [1, 5, 2, 3, 4]),
            ([[1, 2, 3], [4], [5, 6, 7]], [1, 4, 2, 5, 3, 6, 7]),
            ([[7, 7, 7], [7, 7]], [7, 7, 7, 7, 7]),
            ([[5, 4], [3], [2], [1, 6, 8]], [5, 3, 4, 2, 1, 6, 8]),
            ([[65, 34, 88, 16], [68, 46, 43, 89, 95]], [65, 68, 34, 46, 88, 43, 16, 89, 95]),
            ([[68, 36], [71, 60, 20, 64]], [68, 71, 36, 60, 20, 64]),
            (
                [
                    [39, 69],
                    [66, 56, 60],
                    [77, 91, 98, 55, 89],
                    [16, 53, 72, 69, 73],
                    [70, 24, 95, 41],
                ],
                [39, 66, 69, 77, 56, 16, 91, 60, 70, 53, 98, 24, 72, 55, 95, 69, 89, 41, 73],
            ),
            ([[52], [26, 94, 91, 42, 73], [26], [54, 80]], [52, 26, 26, 94, 54, 91, 80, 42, 73]),
        ],
    )
    def test_find_diagonal_order(self, nums: list[list[int]], expected: list[int]):
        result = run_find_diagonal_order(Solution, nums)
        assert_find_diagonal_order(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([[1] * 100000], [1] * 100000),
            ([[100000]] * 100000, [100000] * 100000),
            ([[1] * 50000, [2] * 50000], [1] + [2, 1] * 49999 + [2]),
        ],
    )
    def test_find_diagonal_order_near_limits(self, nums: list[list[int]], expected: list[int]):
        result = run_find_diagonal_order(Solution, nums)
        assert_find_diagonal_order(result, expected)
