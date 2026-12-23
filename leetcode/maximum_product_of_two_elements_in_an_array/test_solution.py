import pytest

from leetcode_py import logged_test

from .helpers import assert_max_product, run_max_product
from .solution import Solution


class TestMaximumProductOfTwoElementsInAnArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([3, 4, 5, 2], 12),
            ([1, 5, 4, 5], 16),
            ([3, 7], 12),
            ([1, 1], 0),
            ([1, 2], 0),
            ([1000, 1000], 998001),
            ([1, 1000], 0),
            ([10, 2, 5, 2], 36),
            ([1, 2, 3, 4, 5], 12),
            ([5, 4, 3, 2, 1], 12),
            ([7, 7, 7, 7], 36),
            ([2, 9, 1, 9, 3], 64),
            ([100, 1, 1, 1, 50], 4851),
        ],
    )
    def test_max_product(self, nums: list[int], expected: int):
        result = run_max_product(Solution, nums)
        assert_max_product(result, expected)

    @pytest.mark.parametrize(
        "nums, expected", [([1] * 498 + [1000, 1000], 998001), ([1000] + [1] * 499, 0)]
    )
    def test_max_product_near_limits(self, nums: list[int], expected: int):
        result = run_max_product(Solution, nums)
        assert_max_product(result, expected)
