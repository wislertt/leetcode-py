import pytest

from leetcode_py import logged_test

from .helpers import assert_sum_of_unique, run_sum_of_unique
from .solution import Solution


class TestSumOfUniqueElements:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([1, 2, 3, 2], 4),
            ([1, 1, 1, 1, 1], 0),
            ([1, 2, 3, 4, 5], 15),
            ([1], 1),
            ([100], 100),
            ([7, 7], 0),
            ([1, 100], 101),
            ([5, 4, 3, 2, 1], 15),
            ([2, 2, 3, 3, 4], 4),
            ([10, 6, 9, 6, 9, 6], 10),
            ([100] * 100, 0),
            (list(range(1, 101)), 5050),
            ([8, 2, 2, 4, 2, 5, 7, 4, 10, 7], 23),
            ([4, 10, 1, 1, 5, 6, 9, 7], 41),
            ([7, 8, 6, 8, 1, 7], 7),
            ([7, 6, 5, 6, 7, 1, 3, 8, 6, 1, 9, 9], 16),
            ([8, 1, 5, 4, 8, 5, 3, 8], 8),
        ],
    )
    def test_sum_of_unique(self, nums: list[int], expected: int):
        result = run_sum_of_unique(Solution, nums)
        assert_sum_of_unique(result, expected)
