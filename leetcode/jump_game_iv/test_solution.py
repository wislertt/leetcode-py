import pytest

from leetcode_py import logged_test

from .helpers import assert_min_jumps, run_min_jumps
from .solution import Solution


class TestJumpGameIV:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, expected",
        [
            ([100, -23, -23, 404, 100, 23, 23, 23, 3, 404], 3),
            ([7], 0),
            ([7, 6, 9, 6, 9, 6, 9, 7], 1),
            ([1, 2], 1),
            ([5, 5], 1),
            ([1, 2, 3, 4, 5], 4),
            ([5, 4, 3, 2, 1], 4),
            ([6, 1, 9], 2),
            ([11, 22, 7, 7, 7, 7, 7, 7, 7, 22, 13], 3),
            ([-100000000, 100000000, -100000000], 1),
            ([1, 2, 3, 1, 4, 5], 3),
            ([0, 8, 3, 8, 0, 2, 2, 9, 3, 6], 4),
            ([3, 4, 4, -1, 1, -3, 1], 5),
            ([-3, -2, 4, 1, 4, 1, 1, 4, -3, 0, -2, -2, 2], 3),
            ([-3, 1, -1, -2, -3, 3, 4, -3, 3], 2),
            ([0, -2, 1, -2, -1, 0, 0, -1, -3, 3], 4),
            ([4, 2, 1, -2, 3, -4, -2, 0, -3, -1, 0], 6),
        ],
    )
    def test_min_jumps(self, arr: list[int], expected: int):
        result = run_min_jumps(Solution, arr)
        assert_min_jumps(result, expected)

    @pytest.mark.parametrize(
        "arr, expected",
        [
            ([7] * 50000, 1),
            (list(range(50000)), 49999),
            ([7] * 49999 + [11], 2),
            ([5, 9] * 25000, 2),
            ([*range(25000), *range(25000)], 3),
        ],
    )
    def test_min_jumps_near_limits(self, arr: list[int], expected: int):
        result = run_min_jumps(Solution, arr)
        assert_min_jumps(result, expected)
