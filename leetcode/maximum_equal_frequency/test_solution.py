import pytest

from leetcode_py import logged_test

from .helpers import assert_max_equal_freq, run_max_equal_freq
from .solution import Solution


class TestMaximumEqualFrequency:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([2, 2, 1, 1, 5, 3, 3, 5], 7),
            ([1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 5], 13),
            ([1, 1], 2),
            ([1, 2], 2),
            ([100000, 1], 2),
            ([1, 1, 2], 3),
            ([1, 2, 2], 3),
            ([1, 1, 2, 2], 3),
            ([1, 2, 3, 4, 5], 5),
            ([7, 7, 7, 7, 7], 5),
            ([1, 1, 1, 2, 2, 2], 5),
            ([1, 1, 1, 1, 2, 2, 2, 3, 3, 3], 10),
            ([1, 2, 2, 3, 3, 4, 4], 7),
            ([1, 1, 1, 2, 2, 3, 3, 3, 3], 7),
            ([10, 2, 8, 9, 3, 8, 1, 5, 2, 3, 7, 6], 8),
            ([1, 2, 3, 1, 2, 3, 4, 4, 4, 4, 1, 2, 3], 13),
            ([4, 3, 3, 3, 1, 3, 2, 3, 2, 3, 2, 3, 1], 4),
            ([3, 3, 4, 3, 1, 1, 1, 4, 1, 3, 3, 2, 2, 3, 2, 3, 3], 7),
            ([4, 4, 2, 1, 3, 3, 1, 3, 2, 1, 4, 4, 4, 2], 9),
            ([1, 4, 4, 4, 4, 2, 3, 2, 1, 4, 4, 3], 5),
        ],
    )
    def test_max_equal_freq(self, nums: list[int], expected: int):
        result = run_max_equal_freq(Solution, nums)
        assert_max_equal_freq(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([7] * 100000, 100000),
            (list(range(1, 100001)), 100000),
            (list(range(1, 50001)) * 2, 99999),
            ([1] * 50000 + [2] * 50000, 99999),
            (list(range(1, 50000)) * 2 + [100000], 99999),
            ([1] * 3 + [2] * 3 + [3] * 99994, 10),
        ],
    )
    def test_max_equal_freq_near_limits(self, nums: list[int], expected: int):
        result = run_max_equal_freq(Solution, nums)
        assert_max_equal_freq(result, expected)
