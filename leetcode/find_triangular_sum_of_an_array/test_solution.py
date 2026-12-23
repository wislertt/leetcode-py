import pytest

from leetcode_py import logged_test

from .helpers import assert_triangular_sum, run_triangular_sum
from .solution import Solution


class TestFindTriangularSumOfAnArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([1, 2, 3, 4, 5], 8),
            ([5], 5),
            ([0], 0),
            ([9, 9], 8),
            ([3, 7], 0),
            ([1, 1, 1], 4),
            ([0, 0, 0, 0], 0),
            ([9, 8, 7, 6, 5, 4, 3, 2, 1, 0], 4),
            ([5, 0, 0, 0, 0, 5], 0),
            ([2, 6, 6, 6, 6, 6, 6], 0),
            ([9, 7, 0, 5, 4, 5, 0, 5], 3),
            ([1, 1, 7, 2, 7, 4, 7, 3, 5, 5, 4, 7, 9, 8, 8, 2, 0], 5),
            ([9, 1, 9, 2, 6, 1, 7, 0, 8, 7, 8, 1, 5, 6, 8, 6, 4, 3, 6, 7, 8, 0, 5, 4, 8, 2], 6),
        ],
    )
    def test_triangular_sum(self, nums: list[int], expected: int):
        result = run_triangular_sum(Solution, nums)
        assert_triangular_sum(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [([9] * 1000, 2), ([1, 2, 3, 4, 5] * 200, 4), ([7] * 626, 4), ([0] * 999 + [9], 9)],
    )
    def test_triangular_sum_near_limits(self, nums: list[int], expected: int):
        result = run_triangular_sum(Solution, nums)
        assert_triangular_sum(result, expected)
