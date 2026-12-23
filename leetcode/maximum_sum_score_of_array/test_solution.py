import pytest

from leetcode_py import logged_test

from .helpers import assert_maximum_sum_score, run_maximum_sum_score
from .solution import Solution


class TestMaximumSumScoreOfArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([4, 3, -2, 5], 10),
            ([-3, -5], -3),
            ([0], 0),
            ([7], 7),
            ([-7], -7),
            ([100000], 100000),
            ([-100000], -100000),
            ([0, 0, 0], 0),
            ([1, 2, 3, 4, 5], 15),
            ([5, 4, 3, 2, 1], 15),
            ([-1, -2, -3], -1),
            ([-3, -2, -1], -1),
            ([10, -100, 10], 10),
            ([-5, 8, -5], 3),
            ([2, 2, -10, 2, 2], 4),
            ([-16, -6, -10, -2, -17, -19, -20, 4, -12], -8),
            ([-17, 2, 14, 7, 13, 0, 15, 2, 3], 56),
            ([3, -9, 2, 11, 12, 18, -15, 13], 41),
            ([7, 13, -15, -5], 20),
            ([-4, -19, 17, -12, -15, -18, 14, -3, -16], -4),
        ],
    )
    def test_maximum_sum_score(self, nums: list[int], expected: int):
        result = run_maximum_sum_score(Solution, nums)
        assert_maximum_sum_score(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            pytest.param([100000] * 100000, 10000000000, id="all-max"),
            pytest.param([-100000] * 100000, -100000, id="all-min"),
            pytest.param([100000, -100000] * 50000, 100000, id="alternating"),
        ],
    )
    def test_maximum_sum_score_near_limits(self, nums: list[int], expected: int):
        result = run_maximum_sum_score(Solution, nums)
        assert_maximum_sum_score(result, expected)
