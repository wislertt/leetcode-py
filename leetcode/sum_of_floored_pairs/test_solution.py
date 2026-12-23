import pytest

from leetcode_py import logged_test

from .helpers import assert_sum_of_floored_pairs, run_sum_of_floored_pairs
from .solution import Solution


class TestSumOfFlooredPairs:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([2, 5, 9], 10),
            ([7, 7, 7, 7, 7, 7, 7], 49),
            ([1], 1),
            ([100000], 1),
            ([1, 100000], 100002),
            ([1, 1, 1], 9),
            ([1, 2, 3, 4, 5], 27),
            ([5, 4, 3, 2, 1], 27),
            ([2, 2, 4, 4, 8, 8], 44),
            ([3, 7, 11, 13, 17, 19], 38),
            ([100000, 99999, 50000, 49999, 1], 300012),
            ([6, 1, 6, 3, 1, 12], 76),
            ([19, 15, 19, 15, 10, 5, 18, 3, 21], 93),
            ([29, 18, 26, 11, 6, 6, 21, 20, 9, 21, 23], 111),
            ([24, 6, 10, 20, 4, 17, 23, 5, 5, 18], 117),
            ([82444, 91459, 78907, 94845, 1509, 6571, 24884, 74359], 394),
        ],
    )
    def test_sum_of_floored_pairs(self, nums: list[int], expected: int):
        result = run_sum_of_floored_pairs(Solution, nums)
        assert_sum_of_floored_pairs(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([1] * 100000, 999999937),
            ([100000] * 100000, 999999937),
            ([1] * 50000 + [100000] * 50000, 998249972),
            ([1] * 99999 + [100000], 999699869),
            (list(range(1, 100001)), 837975693),
        ],
    )
    def test_sum_of_floored_pairs_near_limits(self, nums: list[int], expected: int):
        result = run_sum_of_floored_pairs(Solution, nums)
        assert_sum_of_floored_pairs(result, expected)
