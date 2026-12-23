import pytest

from leetcode_py import logged_test

from .helpers import assert_maximum_score, run_maximum_score
from .solution import Solution


class TestMaximumScoreFromPerformingMultiplicationOperations:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, multipliers, expected",
        [
            ([1, 2, 3], [3, 2, 1], 14),
            ([-5, -3, -3, -2, 7, 1], [-10, -5, 3, 4, 6], 102),
            ([5], [3], 15),
            ([-1000], [1000], -1000000),
            ([1, 2], [1], 2),
            ([1, 2], [-1], -1),
            ([0, 0, 0], [0, 0], 0),
            ([2, 2, 2, 2], [1, 1, 1], 6),
            ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5], 55),
            ([1, 100, 1], [1, 10], 1001),
            ([-1, -2, -3, -4], [4, 3, 2, 1], -20),
            ([1000, -1000, 1000], [-1000, -1000, -1000], -1000000),
            ([7, 17, 19, -10, 7, 15], [-7, 1, -20], 102),
            ([2, 9, -8, 10, -12, 12, -10], [-4, 20, -9, 16, 2, 4], 588),
            ([-9, 6, -7, 3, 3, 6, -17, 6], [13, 18], -9),
            ([-10, -18, 5, -6, -16], [-16, -2, 4, -20, -7], 718),
            ([-18, 20, 4, -18, -12], [9, -17, -17, 0], 504),
        ],
    )
    def test_maximum_score(self, nums: list[int], multipliers: list[int], expected: int):
        result = run_maximum_score(Solution, nums, multipliers)
        assert_maximum_score(result, expected)

    @pytest.mark.parametrize(
        "nums, multipliers, expected",
        [
            ([1000] * 100000, [1000] * 300, 300000000),
            ([-1000] * 100000, [-1000] * 300, 300000000),
            ([-1000] * 100000, [1000] * 300, -300000000),
        ],
    )
    def test_maximum_score_near_limits(
        self, nums: list[int], multipliers: list[int], expected: int
    ):
        result = run_maximum_score(Solution, nums, multipliers)
        assert_maximum_score(result, expected)
