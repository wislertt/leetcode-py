import pytest

from leetcode_py import logged_test

from .helpers import assert_max_value_after_reverse, run_max_value_after_reverse
from .solution import Solution


class TestReverseSubarrayToMaximizeArrayValue:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([2, 3, 1, 5, 4], 10),
            ([2, 4, 9, 24, 2, 1, 10], 68),
            ([1, 2], 1),
            ([7, 7], 0),
            ([-100000, 100000], 200000),
            ([5, 5, 5, 5], 0),
            ([1, 2, 3, 4, 5], 8),
            ([5, 4, 3, 2, 1], 8),
            ([1, 100, 2, 99], 295),
            ([10, 11, 0, 1, 20, 21], 71),
            ([-5, -1, -9, -3, -7], 22),
            ([0, 0, 100000, -100000, 0, 0], 400000),
            ([3, 3, 8, 8, 1, 1, 9], 34),
            ([-28, -29, -10, 44, -22, -37, -27, 19], 257),
            ([19, 19, 0, 19, 44, 8, 9, 40, -46, 32, 35, -3], 382),
        ],
    )
    def test_max_value_after_reverse(self, nums: list[int], expected: int):
        result = run_max_value_after_reverse(Solution, nums)
        assert_max_value_after_reverse(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            pytest.param(list(range(-15000, 15000)), 89993, id="increasing"),
            pytest.param([100000] * 30000, 0, id="all-equal"),
            pytest.param([-35000, 35000] * 15000, 2099930000, id="alternating"),
            pytest.param(
                [(i * 7919) % 200001 - 100000 for i in range(30000)], 456531880, id="scattered"
            ),
        ],
    )
    def test_max_value_after_reverse_near_limits(self, nums: list[int], expected: int):
        result = run_max_value_after_reverse(Solution, nums)
        assert_max_value_after_reverse(result, expected)
