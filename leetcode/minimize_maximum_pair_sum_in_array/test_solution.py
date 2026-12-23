import pytest

from leetcode_py import logged_test

from .helpers import assert_min_pair_sum, run_min_pair_sum
from .solution import Solution


class TestMinimizeMaximumPairSumInArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([3, 5, 2, 3], 7),
            ([3, 5, 4, 2, 4, 6], 8),
            ([1, 1], 2),
            ([100000, 100000], 200000),
            ([1, 100000], 100001),
            ([4, 4, 4, 4], 8),
            ([1, 2, 3, 4, 5, 6], 7),
            ([6, 5, 4, 3, 2, 1], 7),
            ([1, 1, 1, 100000], 100001),
            ([1, 100000, 100000, 100000], 200000),
            ([4, 1, 5, 1, 2, 5, 1, 5, 5, 4], 8),
            ([3, 6, 5, 3], 9),
            ([12, 18, 6, 9, 7, 17], 24),
            ([23, 37, 31, 37, 29, 5, 47, 20], 60),
            ([69544, 4861, 84774, 30250, 27484, 49517, 56021, 53587, 43014, 18857], 92531),
        ],
    )
    def test_min_pair_sum(self, nums: list[int], expected: int):
        result = run_min_pair_sum(Solution, nums)
        assert_min_pair_sum(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([1] * 100000, 2),
            ([100000] * 100000, 200000),
            (list(range(1, 100001)), 100001),
            (list(range(100000, 0, -1)), 100001),
            ([1] * 99999 + [100000], 100001),
        ],
    )
    def test_min_pair_sum_near_limits(self, nums: list[int], expected: int):
        result = run_min_pair_sum(Solution, nums)
        assert_min_pair_sum(result, expected)
