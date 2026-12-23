import pytest

from leetcode_py import logged_test

from .helpers import assert_maximum_and_sum, run_maximum_and_sum
from .solution import Solution


class TestMaximumAndSumOfArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, num_slots, expected",
        [
            ([1, 2, 3, 4, 5, 6], 3, 9),
            ([1, 3, 10, 4, 7, 1], 9, 24),
            ([1], 1, 1),
            ([2], 1, 0),
            ([15, 15], 1, 2),
            ([15], 9, 9),
            ([8], 9, 8),
            ([5, 5, 5, 5], 2, 2),
            ([1, 2, 3, 4], 2, 5),
            ([4, 3, 2, 1], 2, 5),
            ([8, 8, 8, 8, 8, 8], 8, 16),
            ([14, 7, 9, 8, 15, 3, 2, 1], 4, 18),
            ([15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15], 9, 90),
            ([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 9, 10),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 1, 2, 3], 9, 90),
            ([15, 5, 1, 7], 3, 8),
            ([1, 5, 8, 6, 11, 8, 1, 11], 5, 17),
            ([5, 6, 7, 8, 12, 7, 7], 7, 35),
            ([3, 15, 13, 12, 12, 15, 11, 4, 15, 15], 9, 67),
        ],
    )
    def test_maximum_and_sum(self, nums: list[int], num_slots: int, expected: int):
        result = run_maximum_and_sum(Solution, nums, num_slots)
        assert_maximum_and_sum(result, expected)
