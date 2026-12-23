import pytest

from leetcode_py import logged_test

from .helpers import assert_get_max_len, run_get_max_len
from .solution import Solution


class TestMaximumLengthOfSubarrayWithPositiveProduct:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([1, -2, -3, 4], 4),
            ([0, 1, -2, -3, -4], 3),
            ([-1, -2, -3, 0, 1], 2),
            ([5], 1),
            ([-5], 0),
            ([0], 0),
            ([0, 0, 0], 0),
            ([-1, 2], 1),
            ([1, 2, 3, 5, 6], 5),
            ([-1, -1, -1, -1, -1], 4),
            ([1000000000, -1000000000, -1000000000], 3),
            ([-3, -2, -2, -3, -2, 4], 5),
            ([-4, -4, -2, 3, 4, -2, 0, 0, -1], 6),
            ([0, -3, 4, 2, 4, 3, -2, 2, 3, -1, 3, 2], 10),
            ([4, 1, -4, -2, -2, 4, 2, 3, 0, 0, -4, 3, 1, 2, -4, 3, 2, 2, 2, 2], 10),
        ],
    )
    def test_get_max_len(self, nums: list[int], expected: int):
        result = run_get_max_len(Solution, nums)
        assert_get_max_len(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [([1] * 100000, 100000), ([-1] * 100000, 100000), ([-1] * 99999, 99998), ([0] * 100000, 0)],
    )
    def test_get_max_len_near_limits(self, nums: list[int], expected: int):
        result = run_get_max_len(Solution, nums)
        assert_get_max_len(result, expected)
