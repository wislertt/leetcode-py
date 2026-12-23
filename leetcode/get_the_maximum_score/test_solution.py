import pytest

from leetcode_py import logged_test

from .helpers import assert_max_sum, run_max_sum
from .solution import Solution


class TestGetTheMaximumScore:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums1, nums2, expected",
        [
            ([2, 4, 5, 8, 10], [4, 6, 8, 9], 30),
            ([1, 3, 5, 7, 9], [3, 5, 100], 109),
            ([1, 2, 3, 4, 5], [6, 7, 8, 9, 10], 40),
            ([1], [1], 1),
            ([1], [2], 2),
            ([10000000], [1], 10000000),
            ([1, 2, 3], [1, 2, 3], 6),
            ([5], [1, 2, 5], 8),
            ([1, 4, 5, 9, 11], [2, 3, 4, 10, 11], 34),
            ([1, 10, 11, 20], [2, 3, 11, 12], 42),
            ([2, 20, 26, 30, 33, 58], [21, 35, 37, 44, 53, 55], 245),
            ([38, 41, 53, 55], [15, 29, 31, 44, 47], 187),
            ([1, 35, 45, 48, 49, 51, 54, 56], [11, 24, 36, 42, 44, 45], 460),
            ([3, 4, 7, 11, 12, 27, 33, 47], [4, 9, 14, 37, 58], 144),
            ([14, 15, 32, 53, 58], [1, 5, 7, 16, 29, 39, 45, 48], 190),
        ],
    )
    def test_max_sum(self, nums1: list[int], nums2: list[int], expected: int):
        result = run_max_sum(Solution, nums1, nums2)
        assert_max_sum(result, expected)

    @pytest.mark.parametrize(
        "nums1, nums2, expected",
        [
            (list(range(1, 100001)), list(range(1, 100001)), 49965),
            (list(range(1, 200000, 2)), list(range(2, 200001, 2)), 99930),
            (list(range(9900001, 10000001)), list(range(9900001, 10000001)), 43035),
            (list(range(9800002, 10000001, 2)), list(range(9700003, 10000001, 3)), 996874135),
        ],
    )
    def test_max_sum_near_limits(self, nums1: list[int], nums2: list[int], expected: int):
        result = run_max_sum(Solution, nums1, nums2)
        assert_max_sum(result, expected)
