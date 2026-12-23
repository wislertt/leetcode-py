import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_difference, run_minimum_difference
from .solution import Solution


class TestPartitionArrayIntoTwoArraysToMinimizeSumDifference:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([3, 9, 7, 3], 2),
            ([-36, 36], 72),
            ([2, -1, 0, 4, -2, -9], 0),
            ([0, 0], 0),
            ([5, 5], 0),
            ([-10000000, 10000000], 20000000),
            ([1, 2, 3, 4], 0),
            ([1, 1, 1, 100], 99),
            ([-5, -5, -5, -5, -5, -5], 0),
            ([1, 2, 4, 8, 16, 32], 7),
            ([100, 1, 1, 1, 1, 1, 1, 100], 0),
            ([7, -3, 12, 0, -8, 5, 9, -1, 4, 6], 1),
            ([76, 8, 45, 20, 74, 84, 28, 1], 2),
            ([373, -28, 669, 80, -570, 90, 484, -245, 188, 460, 842, 146], 3),
            (
                [
                    5328375,
                    3646900,
                    2156500,
                    7659420,
                    3293757,
                    -590652,
                    377168,
                    5780608,
                    -9927288,
                    -3987401,
                    489341,
                    -4096813,
                    -8607014,
                    4495182,
                ],
                25355,
            ),
        ],
    )
    def test_minimum_difference(self, nums: list[int], expected: int):
        result = run_minimum_difference(Solution, nums)
        assert_minimum_difference(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            pytest.param([10**7] * 30, 0, id="all-max"),
            pytest.param([-(10**7)] * 15 + [10**7] * 15, 20000000, id="split-extremes"),
            pytest.param([10**7] + [-(10**7)] * 29, 20000000, id="one-positive"),
            pytest.param([2**i for i in range(23)] + [0] * 7, 255, id="powers-of-two"),
            pytest.param(list(range(-15, 15)), 1, id="consecutive"),
            pytest.param(
                [(i * 7919993) % 19999999 - 9999999 for i in range(30)], 79016, id="scattered"
            ),
        ],
    )
    def test_minimum_difference_near_limits(self, nums: list[int], expected: int):
        result = run_minimum_difference(Solution, nums)
        assert_minimum_difference(result, expected)
