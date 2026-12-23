import pytest

from leetcode_py import logged_test

from .helpers import assert_min_sum_of_lengths, run_min_sum_of_lengths
from .solution import Solution


class TestFindTwoNonOverlappingSubArraysEachWithTargetSum:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, target, expected",
        [
            ([3, 2, 2, 4, 3], 3, 2),
            ([7, 3, 4, 7], 7, 2),
            ([4, 3, 2, 6, 2, 3, 4], 6, -1),
            ([1], 1, -1),
            ([5], 4, -1),
            ([1, 1], 1, 2),
            ([3, 1, 1, 1, 5, 1, 2, 1], 3, 3),
            ([1, 6, 1], 7, -1),
            ([1, 1, 1, 2, 2, 2, 4, 4], 6, 6),
            ([2, 1, 3, 3, 2, 3, 1], 6, 5),
            ([1000, 1000], 1000, 2),
            ([1, 2, 3, 4, 5, 6], 100, -1),
            ([4, 2, 4, 4, 3, 2, 1, 1, 1, 4, 4, 2, 3], 5, 4),
            ([2, 3, 1, 1, 2, 3, 3, 2], 3, 2),
            ([3, 2, 3, 1, 4, 3, 2, 4], 5, 4),
            ([3, 2, 1, 2, 2, 3, 3, 1, 4, 4, 3, 2, 2], 6, 5),
            ([2, 3, 2, 1, 1, 2], 5, -1),
            ([1, 3, 1, 1, 1, 1, 1, 1, 3], 8, -1),
        ],
    )
    def test_min_sum_of_lengths(self, arr: list[int], target: int, expected: int):
        result = run_min_sum_of_lengths(Solution, arr, target)
        assert_min_sum_of_lengths(result, expected)

    @pytest.mark.parametrize(
        "arr, target, expected",
        [
            ([1] * 100000, 1, 2),
            ([1] * 100000, 50000, 100000),
            ([1] * 100000, 50001, -1),
            ([1000] * 100000, 100000000, -1),
            ([1000] * 100000, 50000000, 100000),
        ],
    )
    def test_min_sum_of_lengths_near_limits(self, arr: list[int], target: int, expected: int):
        result = run_min_sum_of_lengths(Solution, arr, target)
        assert_min_sum_of_lengths(result, expected)
