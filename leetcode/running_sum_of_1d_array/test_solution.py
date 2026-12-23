import pytest

from leetcode_py import logged_test

from .helpers import assert_running_sum, run_running_sum
from .solution import Solution


class TestRunningSumOf1dArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([1, 2, 3, 4], [1, 3, 6, 10]),
            ([1, 1, 1, 1, 1], [1, 2, 3, 4, 5]),
            ([3, 1, 2, 10, 1], [3, 4, 6, 16, 17]),
            ([5], [5]),
            ([-7], [-7]),
            ([0, 0, 0], [0, 0, 0]),
            ([-1, -2, -3], [-1, -3, -6]),
            ([1, -1, 1, -1], [1, 0, 1, 0]),
            ([1000000, 1000000], [1000000, 2000000]),
            ([-1000000, -1000000], [-1000000, -2000000]),
            ([1000000, -1000000], [1000000, 0]),
            ([9, 7, 5, 3, 1], [9, 16, 21, 24, 25]),
            ([4, -2, 8, -5, 0, 6], [4, 2, 10, 5, 5, 11]),
        ],
    )
    def test_running_sum(self, nums: list[int], expected: list[int]):
        result = run_running_sum(Solution, nums)
        assert_running_sum(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([1000000] * 1000, [1000000 * i for i in range(1, 1001)]),
            ([-1000000] * 1000, [-1000000 * i for i in range(1, 1001)]),
        ],
    )
    def test_running_sum_near_limits(self, nums: list[int], expected: list[int]):
        result = run_running_sum(Solution, nums)
        assert_running_sum(result, expected)
