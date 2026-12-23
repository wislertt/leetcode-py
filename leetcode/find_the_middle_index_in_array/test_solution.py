import pytest

from leetcode_py import logged_test

from .helpers import assert_find_middle_index, run_find_middle_index
from .solution import Solution


class TestFindTheMiddleIndexInArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([2, 3, -1, 8, 4], 3),
            ([1, -1, 4], 2),
            ([2, 5], -1),
            ([1], 0),
            ([0], 0),
            ([-1000], 0),
            ([0, 0, 0, 0], 0),
            ([1, 0], 0),
            ([0, 1], 1),
            ([1, 7, 3, 6, 5, 6], 3),
            ([1, 2, 3], -1),
            ([2, 1, -1], 0),
            ([-1, -1, 0, 1, 1, 0], 5),
            ([1, 2, 3, 4, 5, 6], -1),
            ([-7, 1, 5, 2, -4, 3, 0], 3),
        ],
    )
    def test_find_middle_index(self, nums: list[int], expected: int):
        result = run_find_middle_index(Solution, nums)
        assert_find_middle_index(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([1000] * 99, 49),
            ([-1000] * 100, -1),
            ([0] * 100, 0),
            ([1000, -1000] * 49 + [1000, 5], -1),
        ],
    )
    def test_find_middle_index_near_limits(self, nums: list[int], expected: int):
        result = run_find_middle_index(Solution, nums)
        assert_find_middle_index(result, expected)
