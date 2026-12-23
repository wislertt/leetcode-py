import pytest

from leetcode_py import logged_test

from .helpers import assert_min_operations, run_min_operations
from .solution import Solution


class TestEqualSumArraysWithMinimumNumberOfOperations:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums1, nums2, expected",
        [
            ([1, 2, 3, 4, 5, 6], [1, 1, 2, 2, 2, 2], 3),
            ([1, 1, 1, 1, 1, 1, 1], [6], -1),
            ([6, 6], [1], 3),
            ([1], [1], 0),
            ([1], [6], 1),
            ([6], [1], 1),
            ([1, 1, 1, 1, 1, 1], [6], 0),
            ([3, 4], [5, 2], 0),
            ([5, 6, 4, 3, 1, 2], [6, 3, 3, 1, 4, 5, 3, 4, 1, 3, 4], 4),
            ([1, 2, 3], [6, 6, 6], 3),
            ([4], [1, 1, 1, 1], 0),
            ([2, 2, 2], [5, 5], 1),
            ([6, 6, 6, 6], [1, 1, 1, 1], 4),
            ([1, 1, 4, 4, 3, 5, 2], [6, 5], 3),
            ([2, 5, 1, 6, 5], [3, 2, 2, 2, 1, 6, 1], 1),
            ([3], [6, 4, 3, 2, 5], 5),
            ([4, 2, 4, 6], [6, 3, 6, 6, 4], 2),
            ([1, 1, 2, 1, 3, 3], [2, 4, 2], 1),
        ],
    )
    def test_min_operations(self, nums1: list[int], nums2: list[int], expected: int):
        result = run_min_operations(Solution, nums1, nums2)
        assert_min_operations(result, expected)

    @pytest.mark.parametrize(
        "nums1, nums2, expected",
        [
            ([6] * 100000, [1] * 100000, 100000),
            ([1] * 100000, [6], -1),
            ([1] * 100000, [6] * 16667, 1),
            ([1, 2, 3, 4, 5, 6] * 16666, [6, 5, 4, 3, 2, 1] * 16666, 0),
        ],
    )
    def test_min_operations_near_limits(self, nums1: list[int], nums2: list[int], expected: int):
        result = run_min_operations(Solution, nums1, nums2)
        assert_min_operations(result, expected)
