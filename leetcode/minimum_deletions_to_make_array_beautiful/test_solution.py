import pytest

from leetcode_py import logged_test

from .helpers import assert_min_deletion, run_min_deletion
from .solution import Solution


class TestMinimumDeletionsToMakeArrayBeautiful:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([1, 1, 2, 3, 5], 1),
            ([1, 1, 2, 2, 3, 3], 2),
            ([7], 1),
            ([0, 0], 2),
            ([0, 100000], 0),
            ([4, 4, 4, 4, 4], 5),
            ([1, 2, 3, 4, 5, 6], 0),
            ([6, 5, 4, 3, 2], 1),
            ([1, 2, 2, 3], 0),
            ([1, 1, 1, 2, 2, 2], 4),
            ([2, 1, 2, 1, 2, 1, 2], 1),
            ([100000, 100000, 0, 0, 100000], 1),
            ([2, 1, 0, 1, 0, 2, 0, 2], 0),
            ([3, 2, 2, 1, 2, 2, 1, 3, 2, 1, 3], 1),
            ([1, 2, 0, 2, 2, 2, 1, 0, 1, 2, 1, 2, 2, 0], 2),
            ([3, 4, 0, 0, 2, 2, 4, 3, 3, 2, 0, 0, 4, 4, 4, 4, 1, 4, 4, 0], 6),
        ],
    )
    def test_min_deletion(self, nums: list[int], expected: int):
        result = run_min_deletion(Solution, nums)
        assert_min_deletion(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([5] * 100000, 100000),
            (list(range(100000)), 0),
            (list(range(99999)), 1),
            ([0, 1] * 50000, 0),
            ([v // 2 for v in range(100000)], 2),
        ],
    )
    def test_min_deletion_near_limits(self, nums: list[int], expected: int):
        result = run_min_deletion(Solution, nums)
        assert_min_deletion(result, expected)
