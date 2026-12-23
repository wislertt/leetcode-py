import pytest

from leetcode_py import logged_test

from .helpers import assert_can_be_increasing, run_can_be_increasing
from .solution import Solution


class TestRemoveOneElementToMakeTheArrayStrictlyIncreasing:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([1, 2, 10, 5, 7], True),
            ([2, 3, 1, 2], False),
            ([1, 1, 1], False),
            ([1, 2], True),
            ([2, 1], True),
            ([1, 1], True),
            ([1, 2, 3], True),
            ([10, 1, 2, 3], True),
            ([1, 2, 3, 1], True),
            ([105, 924, 32, 968], True),
            ([1, 5, 3, 4], True),
            ([3, 4, 2, 5], True),
            ([1, 3, 2, 2], False),
            ([1, 2, 2, 3], True),
            ([5, 4, 3], False),
            ([1, 5, 1, 2], False),
            ([1000, 1, 1000], True),
            ([2, 3, 1, 4, 3], False),
        ],
    )
    def test_can_be_increasing(self, nums: list[int], expected: bool):
        result = run_can_be_increasing(Solution, nums)
        assert_can_be_increasing(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            (list(range(1, 1001)), True),
            ([*range(1, 1000), 1], True),
            ([1000] * 1000, False),
            ([*range(1, 999), 1, 1], False),
        ],
    )
    def test_can_be_increasing_near_limits(self, nums: list[int], expected: bool):
        result = run_can_be_increasing(Solution, nums)
        assert_can_be_increasing(result, expected)
