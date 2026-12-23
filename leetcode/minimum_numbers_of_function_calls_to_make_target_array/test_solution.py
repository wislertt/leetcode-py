import pytest

from leetcode_py import logged_test

from .helpers import assert_min_operations, run_min_operations
from .solution import Solution


class TestMinimumNumbersOfFunctionCallsToMakeTargetArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([1, 5], 5),
            ([2, 2], 3),
            ([4, 2, 5], 6),
            ([0], 0),
            ([1], 1),
            ([0, 0, 0], 0),
            ([8], 4),
            ([7], 5),
            ([1, 1, 1, 1], 4),
            ([3, 3, 3], 7),
            ([1, 2, 4, 8, 16], 9),
            ([2, 4, 8, 16], 8),
            ([16, 8, 4, 2, 1], 9),
            ([0, 1000000000], 42),
            ([1000000000], 42),
            ([5, 10, 15, 20, 25], 17),
        ],
    )
    def test_min_operations(self, nums: list[int], expected: int):
        result = run_min_operations(Solution, nums)
        assert_min_operations(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([10**9] * 10**5, 1300029),
            ([0] * 10**5, 0),
            ([2**29 - 1] * 10**5, 2900028),
            (list(range(10**5)), 815040),
        ],
    )
    def test_min_operations_near_limits(self, nums: list[int], expected: int):
        result = run_min_operations(Solution, nums)
        assert_min_operations(result, expected)
