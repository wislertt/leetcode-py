import pytest

from leetcode_py import logged_test

from .helpers import assert_find_closest_number, run_find_closest_number
from .solution import Solution


class TestFindClosestNumberToZero:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([-4, -2, 1, 4, 8], 1),
            ([2, -1, 1], 1),
            ([0], 0),
            ([5], 5),
            ([-5], -5),
            ([-1, 1], 1),
            ([1, -1], 1),
            ([-100000, 100000], 100000),
            ([-100000], -100000),
            ([3, 3, 3], 3),
            ([-3, -2, -2, -7], -2),
            ([1, 2, 3, 4, 5], 1),
            ([-5, -4, -3, -2, -1], -1),
            ([10, -10, 7, -8, 9], 7),
            ([6, -2, 4, 0, -9, 2], 0),
            ([-61, 44, -13, 29, 13, -44, 80], 13),
        ],
    )
    def test_find_closest_number(self, nums: list[int], expected: int):
        result = run_find_closest_number(Solution, nums)
        assert_find_closest_number(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([-100000] * 999 + [100000], 100000),
            ([*range(-1000, -1), 999], -2),
            ([100000] * 999 + [0], 0),
        ],
    )
    def test_find_closest_number_near_limits(self, nums: list[int], expected: int):
        result = run_find_closest_number(Solution, nums)
        assert_find_closest_number(result, expected)
