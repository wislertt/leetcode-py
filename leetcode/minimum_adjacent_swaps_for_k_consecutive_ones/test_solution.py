import pytest

from leetcode_py import logged_test

from .helpers import assert_min_moves, run_min_moves
from .solution import Solution


class TestMinimumAdjacentSwapsForKConsecutiveOnes:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([1, 0, 0, 1, 0, 1], 2, 1),
            ([1, 0, 0, 0, 0, 0, 1, 1], 3, 5),
            ([1, 1, 0, 1], 2, 0),
            ([1], 1, 0),
            ([0, 0, 1, 0, 0], 1, 0),
            ([1, 0, 1], 2, 1),
            ([1, 1, 1, 1], 4, 0),
            ([1, 0, 0, 0, 0, 0, 0, 1], 2, 6),
            ([1, 0, 1, 0, 1, 0, 1], 4, 4),
            ([0, 1, 0, 0, 1, 0, 0, 1, 0], 3, 4),
            ([1, 1, 0, 0, 0, 0, 1, 1, 1], 5, 8),
            ([1, 1, 1, 0, 0, 1, 0, 0, 0, 1, 1], 4, 2),
            ([0, 0, 0, 1, 0, 0, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 0, 1], 7, 3),
            ([1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1, 0, 1], 7, 3),
            ([0, 0, 0, 1, 0, 0, 0, 0, 1, 1, 0, 1, 1, 0, 1, 1], 7, 9),
            ([1, 1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 1, 1, 0, 0], 8, 25),
        ],
    )
    def test_min_moves(self, nums: list[int], k: int, expected: int):
        result = run_min_moves(Solution, nums, k)
        assert_min_moves(result, expected)

    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([1] + [0] * 99998 + [1], 2, 99998),
            ([1] * 100000, 100000, 0),
            ([1, 0] * 50000, 50000, 625000000),
            ([1] * 25000 + [0] * 50000 + [1] * 25000, 50000, 1250000000),
            ([0] * 99999 + [1], 1, 0),
        ],
    )
    def test_min_moves_near_limits(self, nums: list[int], k: int, expected: int):
        result = run_min_moves(Solution, nums, k)
        assert_min_moves(result, expected)
