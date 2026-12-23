import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_difference, run_minimum_difference
from .solution import Solution


class TestMinimumDifferenceInSumsAfterRemovalOfElements:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([3, 1, 2], -1),
            ([7, 9, 5, 8, 1, 3], 1),
            ([1, 1, 1], 0),
            ([1, 2, 3], -2),
            ([100000, 1, 1], 0),
            ([1, 1, 100000], -99999),
            ([1, 100000, 1], -99999),
            ([1, 2, 3, 4, 5, 6], -8),
            ([6, 5, 4, 3, 2, 1], 4),
            ([5, 5, 5, 5, 5, 5, 5, 5, 5], 0),
            (
                [16, 46, 43, 41, 42, 14, 36, 49, 50, 28, 38, 25, 17, 5, 18, 11, 14, 21, 23, 39, 23],
                -14,
            ),
            ([17, 15, 10, 14, 6, 7], 4),
            ([14, 12, 13, 7, 12, 10, 8, 4, 18], -8),
            ([14, 5, 5, 15, 4, 10, 19, 14, 10, 8, 10, 10], -29),
            ([17, 19, 5, 4, 17, 8, 9, 8, 2, 8, 16, 12, 17, 18, 2], -44),
        ],
    )
    def test_minimum_difference(self, nums: list[int], expected: int):
        result = run_minimum_difference(Solution, nums)
        assert_minimum_difference(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([100000] * 300000, 0),
            ([1] * 100000 + [50] * 100000 + [100000] * 100000, -9999900000),
            ([100000] * 100000 + [50] * 100000 + [1] * 100000, 4900000),
        ],
    )
    def test_minimum_difference_near_limits(self, nums: list[int], expected: int):
        result = run_minimum_difference(Solution, nums)
        assert_minimum_difference(result, expected)
