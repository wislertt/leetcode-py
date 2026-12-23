import pytest

from leetcode_py import logged_test

from .helpers import assert_max_dot_product, run_max_dot_product
from .solution import Solution


class TestMaxDotProductOfTwoSubsequences:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums1, nums2, expected",
        [
            ([2, 1, -2, 5], [3, 0, -6], 18),
            ([3, -2], [2, -6, 7], 21),
            ([-1, -1], [1, 1], -1),
            ([5], [4], 20),
            ([-1000], [1000], -1000000),
            ([-1000], [-1000], 1000000),
            ([0], [0], 0),
            ([-3, -8], [2, 10], -6),
            ([1, 2, 3], [1, 2, 3], 14),
            ([4, 4, 4], [4, 4], 32),
            ([-5, -1, -2], [-3, -4], 23),
            ([0, -2, 0], [3, 3], 0),
            ([-10, 20, 10, 7], [17, -19, 6, -11, 2, 2], 414),
            ([-15, -11, -18, 4], [8, 17, -12, 3, 6, 5, -18], 504),
            ([-12, 4, 20, 18, 15], [16, -15, -8, -5, 3], 374),
            ([-5, -12, 4, -13, -20, -10, 4], [-8, 8, -13], 388),
            ([-15, 2, 20, -12], [-19, 3, -12, 12], 531),
            ([4, 10, 19, 19, 15, -9, 0], [-18, 3, 11, 5], 341),
        ],
    )
    def test_max_dot_product(self, nums1: list[int], nums2: list[int], expected: int):
        result = run_max_dot_product(Solution, nums1, nums2)
        assert_max_dot_product(result, expected)

    @pytest.mark.parametrize(
        "nums1, nums2, expected",
        [([1000] * 500, [1000] * 500, 500000000), ([-1000] * 500, [1000] * 500, -1000000)],
    )
    def test_max_dot_product_near_limits(self, nums1: list[int], nums2: list[int], expected: int):
        result = run_max_dot_product(Solution, nums1, nums2)
        assert_max_dot_product(result, expected)
