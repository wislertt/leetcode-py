import pytest

from leetcode_py import logged_test

from .helpers import assert_max_jumps, run_max_jumps
from .solution import Solution


class TestJumpGameV:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, d, expected",
        [
            ([6, 4, 14, 6, 8, 13, 9, 7, 10, 6, 12], 2, 4),
            ([3, 3, 3, 3, 3], 3, 1),
            ([7, 6, 5, 4, 3, 2, 1], 1, 7),
            ([5], 1, 1),
            ([100000], 1, 1),
            ([1, 2], 1, 2),
            ([2, 1], 2, 2),
            ([1, 2, 3, 4, 5], 1, 5),
            ([7, 1, 7, 1, 7, 1], 2, 2),
            ([10, 1, 9, 2, 8, 3], 6, 4),
            ([1, 100000, 1], 1, 2),
            ([9, 2, 5, 3, 8, 1, 7], 3, 3),
            ([12, 28, 28, 18, 6, 9], 1, 3),
            ([25, 4, 21, 18, 4, 27, 17, 25, 24], 3, 4),
            ([28, 9, 18, 28, 28, 14, 9, 1, 6, 1, 24, 24], 5, 5),
            ([27, 7, 21, 11, 6, 13, 27, 21, 29, 14, 14, 3, 1, 30, 17, 14], 7, 7),
        ],
    )
    def test_max_jumps(self, arr: list[int], d: int, expected: int):
        result = run_max_jumps(Solution, arr, d)
        assert_max_jumps(result, expected)

    @pytest.mark.parametrize(
        "arr, d, expected",
        [
            (list(range(1, 1001)), 1, 1000),
            (list(range(1000, 0, -1)), 1000, 1000),
            ([100000] * 1000, 1000, 1),
            ([2, 1] * 500, 1000, 2),
        ],
    )
    def test_max_jumps_near_limits(self, arr: list[int], d: int, expected: int):
        result = run_max_jumps(Solution, arr, d)
        assert_max_jumps(result, expected)
