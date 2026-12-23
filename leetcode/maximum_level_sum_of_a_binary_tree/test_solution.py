import pytest

from leetcode_py import logged_test

from .helpers import assert_max_level_sum, run_max_level_sum
from .solution import Solution


class TestMaximumLevelSumOfABinaryTree:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "root_list, expected",
        [
            ([1, 7, 0, 7, -8, None, None], 2),
            ([989, None, 10250, 98693, -89388, None, None, None, -32127], 2),
            ([1], 1),
            ([-100000], 1),
            ([0, 0, 0, 0, 0], 1),
            ([5, 2, 3], 1),
            ([1, 2, 3, 4, 5, 6, 7], 3),
            ([-5, -2, -2, -1, -1, -1, -1], 2),
            ([-3, -1, None, -2], 2),
            ([-10, None, -20, None, -5], 3),
            ([1, 4, 4, 8, None, None, 0], 2),
            ([100000, 100000, 100000, -100000, -100000], 2),
            ([3, -9, 20, None, None, 15, 7], 3),
            ([15, 2, 16, -18, -11, 11, -11, -1, 4], 2),
            ([-16, 13, -7, 9, 18, 0, 13, -14, -16, -3, 12, -5, -10, 9], 3),
        ],
    )
    def test_max_level_sum(self, root_list: list[int | None], expected: int):
        result = run_max_level_sum(Solution, root_list)
        assert_max_level_sum(result, expected)

    @pytest.mark.parametrize(
        "root_list, expected",
        [
            ([-1, None] * 9999 + [5], 10000),
            ([-1] + [-1, None] * 9998 + [5], 10000),
            ([1, None] * 10000, 1),
            ([100000] * 10000, 13),
        ],
    )
    def test_max_level_sum_near_limits(self, root_list: list[int | None], expected: int):
        result = run_max_level_sum(Solution, root_list)
        assert_max_level_sum(result, expected)
