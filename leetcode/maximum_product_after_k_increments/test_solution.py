import pytest

from leetcode_py import logged_test

from .helpers import assert_maximum_product, run_maximum_product
from .solution import Solution


class TestMaximumProductAfterKIncrements:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([0, 4], 5, 20),
            ([6, 3, 3, 2], 2, 216),
            ([0], 1, 1),
            ([1000000], 100000, 1100000),
            ([0, 0], 1, 0),
            ([0, 0, 0], 2, 0),
            ([0, 0, 0], 3, 1),
            ([5, 5, 5], 1, 150),
            ([1, 2, 3, 4, 5], 4, 720),
            ([9, 7, 5, 3, 1], 10, 15876),
            ([2, 100], 3, 500),
            ([1000000, 1000000], 2, 1993001),
            ([1, 1, 1, 1], 100000, 15287494),
            ([24, 5, 64, 53, 26, 38], 54, 180820950),
        ],
    )
    def test_maximum_product(self, nums: list[int], k: int, expected: int):
        result = run_maximum_product(Solution, nums, k)
        assert_maximum_product(result, expected)

    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([0] * 100000, 100000, 1),
            ([0] * 100000, 99999, 0),
            ([10**6] * 100000, 100000, 580375556),
            (list(range(100000)), 100000, 305925108),
        ],
    )
    def test_maximum_product_near_limits(self, nums: list[int], k: int, expected: int):
        result = run_maximum_product(Solution, nums, k)
        assert_maximum_product(result, expected)
