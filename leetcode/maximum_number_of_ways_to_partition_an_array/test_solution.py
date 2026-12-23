import pytest

from leetcode_py import logged_test

from .helpers import assert_ways_to_partition, run_ways_to_partition
from .solution import Solution


class TestMaximumNumberOfWaysToPartitionAnArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([2, -1, 2], 3, 1),
            ([0, 0, 0], 1, 2),
            ([22, 4, -25, -20, -15, 15, -16, 7, 19, -10, 0, -13, -14], -33, 4),
            ([1, 1], 0, 1),
            ([1, 2], 3, 0),
            ([5, -5], 5, 1),
            ([-100000, 100000], -100000, 1),
            ([1, 2, 3, 4, 5], 0, 0),
            ([0, 0, 0, 7, 0, 0], 0, 5),
            ([3, 3, 3, 3], 3, 1),
            ([1, -1, 1, -1, 1, -1], 1, 3),
            ([-3, -2, -1, 1, 2, 3], 6, 0),
            ([1, -1, 1, 0, -1], 1, 3),
            ([-2, 0, 1, 2, -1, -2, 1, 1], -2, 2),
            ([-2, -2, -1, 1, -2, 1, -2, 2, -2, 2, 2], -2, 1),
            ([3, -2, 3, -2, -3, 2, -2, 3, 3, 2, 0, 0, -1, 1, -3, 1], -3, 3),
        ],
    )
    def test_ways_to_partition(self, nums: list[int], k: int, expected: int):
        result = run_ways_to_partition(Solution, nums, k)
        assert_ways_to_partition(result, expected)

    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([0] * 100000, 0, 99999),
            ([0] * 100000, 100000, 99999),
            ([100000] * 100000, -100000, 2),
            ([-100000] * 100000, 100000, 2),
            ([1, -1] * 50000, 0, 49999),
            ([0] * 50000 + [100000] + [0] * 49999, 0, 99999),
        ],
    )
    def test_ways_to_partition_near_limits(self, nums: list[int], k: int, expected: int):
        result = run_ways_to_partition(Solution, nums, k)
        assert_ways_to_partition(result, expected)
