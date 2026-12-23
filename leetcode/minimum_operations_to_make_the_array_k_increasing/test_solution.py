import pytest

from leetcode_py import logged_test

from .helpers import assert_k_increasing, run_k_increasing
from .solution import Solution


class TestMinimumOperationsToMakeTheArrayKIncreasing:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, k, expected",
        [
            ([5, 4, 3, 2, 1], 1, 4),
            ([4, 1, 5, 2, 6, 2], 2, 0),
            ([4, 1, 5, 2, 6, 2], 3, 2),
            ([1], 1, 0),
            ([2, 1], 1, 1),
            ([2, 1], 2, 0),
            ([1, 2, 3, 4, 5], 1, 0),
            ([3, 3, 3, 3], 1, 0),
            ([5, 4, 3, 2, 1], 2, 3),
            ([5, 4, 3, 2, 1], 5, 0),
            ([2, 2, 1, 2, 2], 1, 1),
            ([1, 3, 2, 2, 3], 1, 1),
            ([3, 4, 3, 4, 5, 1, 4], 1, 3),
            ([8, 1, 6, 9, 1, 4, 1, 2, 3], 1, 4),
            ([4, 8, 1, 7, 6, 10, 7, 12, 12, 9, 2, 5], 1, 7),
            ([11, 8, 13, 11, 14, 6, 8, 5, 8, 9, 14, 7, 2, 3, 11], 2, 9),
        ],
    )
    def test_k_increasing(self, arr: list[int], k: int, expected: int):
        result = run_k_increasing(Solution, arr, k)
        assert_k_increasing(result, expected)

    @pytest.mark.parametrize(
        "arr, k, expected",
        [
            (list(range(100000, 0, -1)), 1, 99999),
            (list(range(100000, 0, -1)), 2, 99998),
            (list(range(1, 100001)), 1, 0),
            ([2, 1] * 50000, 1, 50000),
            ([7] * 100000, 100000, 0),
        ],
    )
    def test_k_increasing_near_limits(self, arr: list[int], k: int, expected: int):
        result = run_k_increasing(Solution, arr, k)
        assert_k_increasing(result, expected)
