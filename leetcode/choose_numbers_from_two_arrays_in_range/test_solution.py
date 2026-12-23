import pytest

from leetcode_py import logged_test

from .helpers import assert_count_subranges, run_count_subranges
from .solution import Solution


class TestChooseNumbersFromTwoArraysInRange:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums1, nums2, expected",
        [
            ([1, 2, 5], [2, 6, 3], 3),
            ([0, 1], [1, 0], 4),
            ([1], [1], 0),
            ([0], [0], 2),
            ([0], [5], 1),
            ([100], [0], 1),
            ([1, 1], [1, 1], 2),
            ([1, 2, 3, 4], [1, 2, 3, 4], 4),
            ([100, 100, 100], [100, 100, 100], 4),
            ([0, 0, 0], [0, 0, 0], 22),
            ([10, 1, 1], [1, 1, 10], 2),
            ([1, 0, 2, 3, 3], [1, 1, 0, 1, 3], 15),
            ([1, 0, 2, 3, 5, 0, 1], [3, 4, 4, 4, 4, 2, 1], 25),
            ([1, 2, 0, 3, 4, 1, 4, 1, 4], [3, 0, 3, 4, 2, 0, 2, 2, 4], 129),
            ([7, 1, 10, 5, 0, 4, 10, 5, 9, 0], [8, 4, 2, 3, 3, 8, 9, 2, 7, 9], 130),
            ([0, 0, 2, 0, 2, 2, 0, 1, 2, 0, 1], [0, 1, 0, 2, 0, 1, 2, 2, 0, 1, 1], 1029),
            (
                [26, 45, 49, 58, 3, 92, 92, 75, 24, 25, 14, 100],
                [27, 59, 6, 24, 83, 64, 38, 39, 22, 7, 66, 3],
                38,
            ),
        ],
    )
    def test_count_subranges(self, nums1: list[int], nums2: list[int], expected: int):
        result = run_count_subranges(Solution, nums1, nums2)
        assert_count_subranges(result, expected)

    @pytest.mark.parametrize(
        "nums1, nums2, expected",
        [
            ([0] * 100, [0] * 100, 905484915),
            ([100] * 100, [100] * 100, 194848022),
            ([100] * 100, [0] * 100, 5050),
        ],
    )
    def test_count_subranges_near_limits(self, nums1: list[int], nums2: list[int], expected: int):
        result = run_count_subranges(Solution, nums1, nums2)
        assert_count_subranges(result, expected)
