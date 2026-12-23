import pytest

from leetcode_py import logged_test

from .helpers import assert_array_rank_transform, run_array_rank_transform
from .solution import Solution


class TestRankTransformOfAnArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, expected",
        [
            ([40, 10, 20, 30], [4, 1, 2, 3]),
            ([100, 100, 100], [1, 1, 1]),
            ([37, 12, 28, 9, 100, 56, 80, 5, 12], [5, 3, 4, 2, 8, 6, 7, 1, 3]),
            ([], []),
            ([7], [1]),
            ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
            ([5, 4, 3, 2, 1], [5, 4, 3, 2, 1]),
            ([-1000000000, 1000000000], [1, 2]),
            ([1000000000, 0, -1000000000, 0, 1000000000], [3, 2, 1, 2, 3]),
            ([-3, -1, -2, -1, -3], [1, 3, 2, 3, 1]),
            ([0, 0, 1], [1, 1, 2]),
            ([2, 1], [2, 1]),
            ([8, 6, 5, 2, -3, 9], [5, 4, 3, 2, 1, 6]),
            ([1, 5, 7, 1, 3, -2, 10, 9, 8], [2, 4, 5, 2, 3, 1, 8, 7, 6]),
            ([10, -8, 6, -7, -4, 8, -7, 3, 0, -5, 9, 1], [11, 1, 8, 2, 4, 9, 2, 7, 5, 3, 10, 6]),
        ],
    )
    def test_array_rank_transform(self, arr: list[int], expected: list[int]):
        result = run_array_rank_transform(Solution, arr)
        assert_array_rank_transform(result, expected)

    @pytest.mark.parametrize(
        "arr, expected",
        [
            (list(range(100000)), list(range(1, 100001))),
            (list(range(10**9, 10**9 - 100000, -1)), list(range(100000, 0, -1))),
            ([-(10**9)] * 100000, [1] * 100000),
        ],
    )
    def test_array_rank_transform_near_limits(self, arr: list[int], expected: list[int]):
        result = run_array_rank_transform(Solution, arr)
        assert_array_rank_transform(result, expected)
