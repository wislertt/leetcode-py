import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_incompatibility, run_minimum_incompatibility
from .solution import Solution


class TestMinimumIncompatibility:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([1, 2, 1, 4], 2, 4),
            ([6, 3, 8, 1, 3, 1, 2, 2], 4, 6),
            ([5, 3, 3, 6, 3, 3], 3, -1),
            ([1], 1, 0),
            ([2, 1], 1, 1),
            ([1, 1], 1, -1),
            ([2, 2], 2, 0),
            ([4, 1, 3, 2], 4, 0),
            ([1, 2, 3, 4], 2, 2),
            ([1, 1, 2, 2, 3, 3], 2, 4),
            ([1, 1, 2, 2, 3, 3], 3, 4),
            ([7, 3, 1, 8, 2, 6, 5, 4], 2, 6),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16], 1, 15),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16], 2, 14),
            ([16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1], 8, 8),
            ([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 16, 0),
            ([1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4], 4, 12),
            ([1, 1, 1, 1, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], 4, -1),
        ],
    )
    def test_minimum_incompatibility(self, nums: list[int], k: int, expected: int):
        result = run_minimum_incompatibility(Solution, nums, k)
        assert_minimum_incompatibility(result, expected)
