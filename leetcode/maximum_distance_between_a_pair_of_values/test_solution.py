import pytest

from leetcode_py import logged_test

from .helpers import assert_max_distance, run_max_distance
from .solution import Solution


class TestMaximumDistanceBetweenAPairOfValues:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums1, nums2, expected",
        [
            ([55, 30, 5, 4, 2], [100, 20, 10, 10, 5], 2),
            ([2, 2, 2], [10, 10, 1], 1),
            ([30, 29, 19, 5], [25, 25, 25, 25, 25], 2),
            ([1], [1], 0),
            ([2], [1], 0),
            ([1], [100000], 0),
            ([5, 4], [3, 2], 0),
            ([1], [5, 4, 3, 2, 1], 4),
            ([9, 8, 7, 1], [6], 0),
            ([100000, 100000], [100000, 100000, 100000], 2),
            ([20, 18, 15, 13, 2], [23, 19, 19, 14, 14, 13, 10, 4], 3),
            ([20, 17, 15, 11, 7, 7, 4], [24, 20, 19, 15, 14, 13, 5, 2], 2),
            ([19, 19, 18, 17, 17, 12, 6, 1], [25, 18, 16, 15, 4], 0),
            ([18, 9, 5, 5, 4, 3, 1, 1], [23, 5, 4, 1], 0),
            ([20, 18, 13, 12, 7, 7, 3], [20, 18, 16, 12, 10, 8, 5, 1], 1),
        ],
    )
    def test_max_distance(self, nums1: list[int], nums2: list[int], expected: int):
        result = run_max_distance(Solution, nums1, nums2)
        assert_max_distance(result, expected)

    @pytest.mark.parametrize(
        "nums1, nums2, expected",
        [
            ([1] * 100000, [100000] * 100000, 99999),
            ([100000] * 100000, [1] * 100000, 0),
            (list(range(100000, 0, -1)), list(range(100000, 0, -1)), 0),
            ([1], [1] * 100000, 99999),
        ],
    )
    def test_max_distance_near_limits(self, nums1: list[int], nums2: list[int], expected: int):
        result = run_max_distance(Solution, nums1, nums2)
        assert_max_distance(result, expected)
