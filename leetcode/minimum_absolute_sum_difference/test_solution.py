import pytest

from leetcode_py import logged_test

from .helpers import assert_min_absolute_sum_diff, run_min_absolute_sum_diff
from .solution import Solution


class TestMinimumAbsoluteSumDifference:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums1, nums2, expected",
        [
            ([1, 7, 5], [2, 3, 5], 3),
            ([2, 4, 6, 8, 10], [2, 4, 6, 8, 10], 0),
            ([1, 10, 4, 4, 2, 7], [9, 3, 5, 1, 7, 4], 20),
            ([1], [1], 0),
            ([1], [100000], 99999),
            ([100000], [1], 99999),
            ([1, 100000], [100000, 1], 99999),
            ([5, 5, 5], [1, 9, 5], 8),
            ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1], 8),
            ([10, 1], [1, 1], 0),
            ([1, 28, 21], [9, 21, 20], 9),
            ([3, 3, 8], [8, 8, 3], 10),
            ([3, 6, 9, 9], [4, 3, 4, 3], 9),
            ([25, 17, 19, 30, 4, 28, 12], [13, 26, 28, 22, 16, 11, 14], 53),
            ([57, 43, 5, 67, 8, 25, 81, 66, 87, 19], [12, 68, 11, 4, 23, 41, 46, 48, 16, 97], 304),
            (
                [4880, 20796, 18567, 87650, 35526, 85896, 13642, 35544, 92085, 18356, 54657, 99062],
                [19305, 11840, 13379, 88017, 3983, 24238, 37925, 63166, 14801, 39069, 5034, 99059],
                245540,
            ),
        ],
    )
    def test_min_absolute_sum_diff(self, nums1: list[int], nums2: list[int], expected: int):
        result = run_min_absolute_sum_diff(Solution, nums1, nums2)
        assert_min_absolute_sum_diff(result, expected)

    @pytest.mark.parametrize(
        "nums1, nums2, expected",
        [
            pytest.param([1] * 100000, [100000] * 100000, 999899937, id="no-useful-swap-over-mod"),
            pytest.param(
                [1] * 99999 + [100000], [100000] * 100000, 999699939, id="one-useful-value-over-mod"
            ),
            pytest.param(
                list(range(1, 100001)), list(range(100000, 0, -1)), 999899973, id="reversed-range"
            ),
        ],
    )
    def test_min_absolute_sum_diff_near_limits(
        self, nums1: list[int], nums2: list[int], expected: int
    ):
        result = run_min_absolute_sum_diff(Solution, nums1, nums2)
        assert_min_absolute_sum_diff(result, expected)
