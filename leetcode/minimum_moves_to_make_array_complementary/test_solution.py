import pytest

from leetcode_py import logged_test

from .helpers import assert_min_moves, run_min_moves
from .solution import Solution


class TestMinimumMovesToMakeArrayComplementary:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, limit, expected",
        [
            ([1, 2, 4, 3], 4, 1),
            ([1, 2, 2, 1], 2, 2),
            ([1, 2, 1, 2], 2, 0),
            ([1, 1], 1, 0),
            ([1, 100000], 100000, 0),
            ([1, 1, 1, 1], 5, 0),
            ([1, 1, 5, 5], 5, 0),
            ([1, 5, 1, 5], 5, 0),
            ([1, 1, 5, 1], 5, 1),
            ([1, 1, 1, 10, 10, 10], 10, 0),
            ([10, 1, 1, 10], 10, 2),
            ([3, 3, 3, 3, 1, 1, 3, 3], 3, 2),
            ([3, 1, 2, 3, 2, 2], 4, 1),
            ([4, 6, 4, 1, 1, 3, 6, 6], 6, 3),
            ([8, 8, 5, 4, 4, 5, 9, 5, 10, 2], 10, 3),
            ([3, 2, 1, 2, 1, 3, 3, 1, 3, 2, 2, 3], 3, 5),
            ([6, 11, 6, 12, 5, 13, 5, 17, 12, 8, 13, 9, 16, 18, 7, 17, 8, 18, 11, 18], 20, 8),
        ],
    )
    def test_min_moves(self, nums: list[int], limit: int, expected: int):
        result = run_min_moves(Solution, nums, limit)
        assert_min_moves(result, expected)

    @pytest.mark.parametrize(
        "nums, limit, expected",
        [
            ([1] * 100000, 100000, 0),
            ([1, 100000] * 50000, 100000, 0),
            ([1] * 50000 + [100000] * 25000 + [1] * 25000, 100000, 25000),
        ],
    )
    def test_min_moves_near_limits(self, nums: list[int], limit: int, expected: int):
        result = run_min_moves(Solution, nums, limit)
        assert_min_moves(result, expected)
