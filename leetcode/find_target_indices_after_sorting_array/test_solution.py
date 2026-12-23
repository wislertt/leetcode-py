import pytest

from leetcode_py import logged_test

from .helpers import assert_target_indices, run_target_indices
from .solution import Solution


class TestFindTargetIndicesAfterSortingArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, target, expected",
        [
            ([1, 2, 5, 2, 3], 2, [1, 2]),
            ([1, 2, 5, 2, 3], 3, [3]),
            ([1, 2, 5, 2, 3], 5, [4]),
            ([1, 2, 5, 2, 3], 4, []),
            ([1], 1, [0]),
            ([1], 2, []),
            ([100], 100, [0]),
            ([2, 2, 2, 2], 2, [0, 1, 2, 3]),
            ([1, 2, 3, 4, 5], 1, [0]),
            ([1, 2, 3, 4, 5], 5, [4]),
            ([5, 4, 3, 2, 1], 2, [1]),
            ([100, 1, 100, 1], 100, [2, 3]),
            ([3, 3, 3], 1, []),
            ([3, 3, 3], 100, []),
            ([1, 5, 2, 1, 6, 5, 5, 3, 1, 1, 3], 4, []),
            ([2, 4, 1, 2, 3, 5, 5, 2], 5, [6, 7]),
            ([6, 4, 2, 6, 4, 6, 4, 2, 1, 5, 2, 2], 2, [1, 2, 3, 4]),
            ([4, 1, 1, 3, 3, 4, 1, 6, 4, 5], 6, [9]),
        ],
    )
    def test_target_indices(self, nums: list[int], target: int, expected: list[int]):
        result = run_target_indices(Solution, nums, target)
        assert_target_indices(result, expected)

    @pytest.mark.parametrize(
        "nums, target, expected",
        [
            ([100] * 100, 100, list(range(100))),
            (list(range(100, 0, -1)), 100, [99]),
            ([1] * 99 + [100], 1, list(range(99))),
        ],
    )
    def test_target_indices_near_limits(self, nums: list[int], target: int, expected: list[int]):
        result = run_target_indices(Solution, nums, target)
        assert_target_indices(result, expected)
