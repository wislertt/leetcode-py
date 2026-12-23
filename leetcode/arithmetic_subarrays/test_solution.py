import pytest

from leetcode_py import logged_test

from .helpers import assert_check_arithmetic_subarrays, run_check_arithmetic_subarrays
from .solution import Solution


class TestArithmeticSubarrays:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, left, right, expected",
        [
            ([4, 6, 5, 9, 3, 7], [0, 0, 2], [2, 3, 5], [True, False, True]),
            (
                [-12, -9, -3, -12, -6, 15, 20, -25, -20, -15, -10],
                [0, 1, 6, 4, 8, 7],
                [4, 4, 9, 7, 9, 10],
                [False, True, False, False, True, True],
            ),
            ([1, 2], [0], [1], [True]),
            ([7, 7, 7, 7], [0, 1], [3, 2], [True, True]),
            ([1, 1, 2], [0, 0, 1], [2, 1, 2], [False, True, True]),
            ([3, -1, -5, -9], [0], [3], [True]),
            ([1, 1, 3, 3, 5], [0, 1], [4, 3], [False, False]),
            ([1, 3, 3, 7], [0, 0], [3, 2], [False, False]),
            ([0, 0, 3], [0, 0], [2, 1], [False, True]),
            ([1, 2, 4], [0], [2], [False]),
            ([-100000, 100000, 0], [0, 0], [2, 1], [True, True]),
            ([1, 3, 5, 7, 9], [0, 1, 3], [4, 3, 4], [True, True, True]),
            (
                [-3, -1, 3, 1, 2, 3],
                [2, 1, 4, 2, 4],
                [4, 4, 5, 3, 5],
                [True, False, True, True, True],
            ),
            (
                [0, 3, -2, 3, -2, 1, 1, -2],
                [5, 2, 0, 3, 3],
                [7, 7, 5, 4, 7],
                [False, False, False, True, False],
            ),
            (
                [1, -2, -2, 3, -1, 1, -1, 3, 0, 3],
                [0, 0, 1, 0, 2],
                [5, 4, 9, 4, 5],
                [False, False, False, False, False],
            ),
        ],
    )
    def test_check_arithmetic_subarrays(
        self, nums: list[int], left: list[int], right: list[int], expected: list[bool]
    ):
        result = run_check_arithmetic_subarrays(Solution, nums, left, right)
        assert_check_arithmetic_subarrays(result, expected)

    @pytest.mark.parametrize(
        "nums, left, right, expected",
        [
            (list(range(1000, 0, -2)), [0] * 500, [499] * 500, [True] * 500),
            ([-100000, 100000] * 250, [0] * 500, [499] * 500, [False] * 500),
        ],
    )
    def test_check_arithmetic_subarrays_near_limits(
        self, nums: list[int], left: list[int], right: list[int], expected: list[bool]
    ):
        result = run_check_arithmetic_subarrays(Solution, nums, left, right)
        assert_check_arithmetic_subarrays(result, expected)
