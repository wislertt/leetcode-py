import pytest

from leetcode_py import logged_test

from .helpers import assert_min_abs_difference, run_min_abs_difference
from .solution import Solution


class TestClosestSubsequenceSum:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, goal, expected",
        [
            ([5, -7, 3, 5], 6, 0),
            ([7, -9, 15, -2], -5, 1),
            ([1, 2, 3], -7, 7),
            ([1], 0, 0),
            ([1], 1, 0),
            ([-5], -9, 4),
            ([10000000], -1000000000, 1000000000),
            ([-10000000], 1000000000, 1000000000),
            ([0, 0, 0], 5, 5),
            ([3, 3, 3, 3], 8, 1),
            ([1, 2, 4, 8, 16], 23, 0),
            ([-8, -4, -2, -1], -11, 0),
            ([10, 20, 30, 40, 50], 74, 4),
            ([100, -100, 57, -23, 8], 41, 1),
            ([544, -257, 919, -44, -49, 958], -2365, 2015),
            ([-573, -576, -249, -524, -842, -104, 757, -858, -535], -2400, 3),
            ([671, -808, 338, 680, 804, -512, 380, -611, -769, 517, 310, -114], 213, 0),
            (
                [-705, 465, 289, -725, -115, -590, -568, -179, 576, 509, 434, -871, 740, -173, 898],
                1493,
                0,
            ),
        ],
    )
    def test_min_abs_difference(self, nums: list[int], goal: int, expected: int):
        result = run_min_abs_difference(Solution, nums, goal)
        assert_min_abs_difference(result, expected)

    @pytest.mark.parametrize(
        "nums, goal, expected",
        [
            pytest.param([10**7] * 40, 10**9, 600000000, id="all-max"),
            pytest.param([-(10**7)] * 40, -(10**9), 600000000, id="all-min"),
            pytest.param([10**7, -(10**7)] * 20, 5 * 10**6, 5000000, id="alternating-extremes"),
            pytest.param(
                [2**i for i in range(24)] + [-(2**i) for i in range(16)],
                12_345_678,
                0,
                id="powers-of-two",
            ),
            pytest.param(
                [(i * i * 15838 + i * 209458) % 19_999_998 - 9_999_999 for i in range(40)],
                123_456_789,
                72677397,
                id="scattered",
            ),
        ],
    )
    def test_min_abs_difference_near_limits(self, nums: list[int], goal: int, expected: int):
        result = run_min_abs_difference(Solution, nums, goal)
        assert_min_abs_difference(result, expected)
