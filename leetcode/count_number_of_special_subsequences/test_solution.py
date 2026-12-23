import pytest

from leetcode_py import logged_test

from .helpers import assert_count_special_subsequences, run_count_special_subsequences
from .solution import Solution


class TestCountNumberOfSpecialSubsequences:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([0, 1, 2, 2], 3),
            ([2, 2, 0, 0], 0),
            ([0, 1, 2, 0, 1, 2], 7),
            ([0], 0),
            ([2], 0),
            ([0, 1, 2], 1),
            ([2, 1, 0], 0),
            ([0, 1, 2, 0], 1),
            ([0, 0, 1, 1, 1, 2], 21),
            ([1, 1, 2, 2], 0),
            ([0, 0, 0, 0], 0),
            ([0, 0, 1, 1, 2, 2], 27),
            ([2, 0, 0, 2, 2, 1, 1, 0], 0),
            ([0, 1, 1, 1, 0, 0, 1, 1, 0, 2, 2], 147),
            ([1, 1, 1, 1, 2, 1, 0, 1, 1, 1, 0, 2, 1, 0], 7),
        ],
    )
    def test_count_special_subsequences(self, nums: list[int], expected: int):
        result = run_count_special_subsequences(Solution, nums)
        assert_count_special_subsequences(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([0] * 33334 + [1] * 33333 + [2] * 33333, 990332613),
            ([0, 1, 2] * 33333, 629845175),
            ([2] * 100000, 0),
        ],
    )
    def test_count_special_subsequences_near_limits(self, nums: list[int], expected: int):
        result = run_count_special_subsequences(Solution, nums)
        assert_count_special_subsequences(result, expected)
