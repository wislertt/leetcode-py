import pytest

from leetcode_py import logged_test

from .helpers import assert_remove_zero_sum_sublists, run_remove_zero_sum_sublists
from .solution import Solution


class TestRemoveZeroSumConsecutiveNodesFromLinkedList:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "head_list, expected_list",
        [
            ([1, 2, -3, 3, 1], [3, 1]),
            ([1, 2, 3, -3, 4], [1, 2, 4]),
            ([1, 2, 3, -3, -2], [1]),
            ([0], []),
            ([5], [5]),
            ([-1000], [-1000]),
            ([1, -1], []),
            ([0, 0, 0], []),
            ([1, 0, 2, 0, 3], [1, 2, 3]),
            ([2, 2, -2, 1, -1, -2], []),
            ([1, 3, 2, -3, -2, 5, 5, -5, 1], [1, 5, 1]),
            ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
            ([-1, -2, 3, -3, 1], [-3, 1]),
            ([5, -3, -2, 7, -7, 4], [4]),
            ([1000, -1000, 1000], [1000]),
            ([1] * 1000, [1] * 1000),
            ([1, -1] * 500, []),
            ([1000] * 500 + [-1000] * 500, []),
            ([1000] * 600 + [-1000] * 400, [1000] * 200),
            (list(range(1, 1001)), list(range(1, 1001))),
        ],
    )
    def test_remove_zero_sum_sublists(self, head_list: list[int], expected_list: list[int]):
        result = run_remove_zero_sum_sublists(Solution, head_list)
        assert_remove_zero_sum_sublists(result, head_list, expected_list)
