import pytest

from leetcode_py import logged_test

from .helpers import assert_kth_smallest, run_kth_smallest
from .solution import Solution


class TestFindTheKthSmallestSumOfAMatrixWithSortedRows:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "mat, k, expected",
        [
            ([[1, 3, 11], [2, 4, 6]], 5, 7),
            ([[1, 3, 11], [2, 4, 6]], 9, 17),
            ([[1, 10, 10], [1, 4, 5], [2, 3, 6]], 7, 9),
            ([[1]], 1, 1),
            ([[5000]], 1, 5000),
            ([[1, 2, 3, 4, 5]], 4, 4),
            ([[3], [4], [5]], 1, 12),
            ([[2, 2, 2], [2, 2, 2]], 6, 4),
            ([[1, 1, 10], [2, 2, 9]], 5, 10),
            ([[1, 5000], [1, 5000], [1, 5000]], 8, 15000),
            ([[17, 28], [5, 24]], 2, 33),
            ([[23, 24, 26], [12, 23, 28], [17, 27, 28]], 17, 74),
            ([[3, 15, 16, 29, 29], [1, 2, 27, 28, 30], [4, 4, 11, 22, 29]], 40, 40),
            ([[11, 12, 25, 28], [5, 5, 12, 16], [1, 3, 19, 22], [6, 15, 25, 26]], 181, 67),
            ([[2, 17, 23], [1, 18, 23], [2, 22, 29], [14, 25, 29], [3, 24, 29]], 156, 96),
            ([[12, 18], [5, 16], [5, 21], [1, 18], [8, 29], [19, 22]], 39, 91),
        ],
    )
    def test_kth_smallest(self, mat: list[list[int]], k: int, expected: int):
        result = run_kth_smallest(Solution, mat, k)
        assert_kth_smallest(result, expected)

    @pytest.mark.parametrize(
        "mat, k, expected",
        [
            ([[1] * 40 for _ in range(40)], 200, 40),
            ([[5000] * 40 for _ in range(40)], 200, 200000),
            ([list(range(1, 41)) for _ in range(40)], 200, 42),
            ([list(range(4961, 5001)) for _ in range(40)], 1, 198440),
            ([[1] + [5000] * 39 for _ in range(40)], 200, 5039),
        ],
    )
    def test_kth_smallest_near_limits(self, mat: list[list[int]], k: int, expected: int):
        result = run_kth_smallest(Solution, mat, k)
        assert_kth_smallest(result, expected)
