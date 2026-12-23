import pytest

from leetcode_py import logged_test

from .helpers import assert_halve_array, run_halve_array
from .solution import Solution


class TestMinimumOperationsToHalveArraySum:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([5, 19, 8, 1], 3),
            ([3, 8, 20], 3),
            ([1], 1),
            ([10000000], 1),
            ([1, 1], 2),
            ([1, 1, 1, 1, 1], 5),
            ([100, 1, 1, 1], 2),
            ([6, 6, 6], 3),
            ([1, 2, 3, 4, 5], 5),
            ([64, 32, 16, 8, 4, 2, 1], 3),
            ([10000000, 1, 10000000], 3),
            ([8, 49, 14, 2], 2),
            ([14, 30, 4, 11, 44], 4),
            ([14, 46, 46, 6, 8, 50], 5),
            ([2, 30, 21, 39, 40, 37], 6),
        ],
    )
    def test_halve_array(self, nums: list[int], expected: int):
        result = run_halve_array(Solution, nums)
        assert_halve_array(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([10000000] * 100000, 100000),
            ([1] * 100000, 100000),
            ([10000000, *[1] * 99999], 2),
            (list(range(1, 100001)), 77526),
        ],
    )
    def test_halve_array_near_limits(self, nums: list[int], expected: int):
        result = run_halve_array(Solution, nums)
        assert_halve_array(result, expected)
