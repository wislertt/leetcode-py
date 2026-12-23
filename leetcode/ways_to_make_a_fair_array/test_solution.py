import pytest

from leetcode_py import logged_test

from .helpers import assert_ways_to_make_fair, run_ways_to_make_fair
from .solution import Solution


class TestWaysToMakeAFairArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([2, 1, 6, 4], 1),
            ([1, 1, 1], 3),
            ([1, 2, 3], 0),
            ([1], 1),
            ([10000], 1),
            ([5, 5], 0),
            ([1, 2], 0),
            ([4, 4, 4, 4], 0),
            ([4, 4, 4, 4, 4], 5),
            ([6, 1, 7, 4, 1], 0),
            ([1, 2, 3, 4, 5], 0),
            ([3, 3, 7, 7, 9], 1),
            ([10000, 1, 10000], 1),
            ([2, 2, 5, 3, 3, 8, 8], 1),
        ],
    )
    def test_ways_to_make_fair(self, nums: list[int], expected: int):
        result = run_ways_to_make_fair(Solution, nums)
        assert_ways_to_make_fair(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [([10000] * 99999, 99999), ([10000] * 100000, 0), ([1] * 99999 + [10000], 0)],
    )
    def test_ways_to_make_fair_near_limits(self, nums: list[int], expected: int):
        result = run_ways_to_make_fair(Solution, nums)
        assert_ways_to_make_fair(result, expected)
