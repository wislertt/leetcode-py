import pytest

from leetcode_py import logged_test

from .helpers import assert_min_product_sum, run_min_product_sum
from .solution import Solution


class TestMinimizeProductSumOfTwoArrays:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums1, nums2, expected",
        [
            ([5, 3, 4, 2], [4, 2, 2, 5], 40),
            ([2, 1, 4, 5, 7], [3, 2, 4, 8, 6], 65),
            ([1], [1], 1),
            ([100], [100], 10000),
            ([1], [100], 100),
            ([1, 100], [1, 100], 200),
            ([1, 2, 3], [1, 2, 3], 10),
            ([3, 2, 1], [1, 2, 3], 10),
            ([7, 7, 7], [2, 9, 4], 105),
            ([2, 2, 5, 5], [5, 5, 2, 2], 40),
            ([10, 20, 30, 40, 50], [50, 40, 30, 20, 10], 3500),
            ([10, 6, 2, 6, 3, 4], [3, 8, 2, 8, 4, 8], 134),
            ([21, 59, 61, 90, 71, 38, 85], [9, 87, 90, 25, 38, 66, 64], 18627),
            ([5, 2, 1, 2, 5, 4, 3, 4], [4, 3, 1, 1, 4, 1, 3, 4], 55),
            ([71, 80, 54, 94, 68, 6, 22, 64], [59, 38, 59, 46, 18, 95, 89, 26], 19088),
            (
                [40, 60, 69, 44, 78, 88, 69, 23, 73, 95, 24, 88],
                [33, 8, 44, 28, 53, 87, 48, 5, 57, 23, 94, 71],
                26922,
            ),
        ],
    )
    def test_min_product_sum(self, nums1: list[int], nums2: list[int], expected: int):
        result = run_min_product_sum(Solution, nums1, nums2)
        assert_min_product_sum(result, expected)

    @pytest.mark.parametrize(
        "nums1, nums2, expected",
        [
            ([1] * 100000, [1] * 100000, 100000),
            ([100] * 100000, [100] * 100000, 1000000000),
            ([1] * 50000 + [100] * 50000, [1] * 50000 + [100] * 50000, 10000000),
            ([i % 100 + 1 for i in range(100000)], [i % 100 + 1 for i in range(100000)], 171700000),
        ],
    )
    def test_min_product_sum_near_limits(self, nums1: list[int], nums2: list[int], expected: int):
        result = run_min_product_sum(Solution, nums1, nums2)
        assert_min_product_sum(result, expected)
