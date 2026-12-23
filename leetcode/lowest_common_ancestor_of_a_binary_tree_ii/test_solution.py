import pytest

from leetcode_py import logged_test

from .helpers import assert_lowest_common_ancestor, run_lowest_common_ancestor
from .solution import Solution


class TestLowestCommonAncestorOfABinaryTreeII:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "root_list, p_val, q_val, expected_val",
        [
            ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 1, 3),
            ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 4, 5),
            ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 10, None),
            ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 10, 4, None),
            ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 10, 11, None),
            ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 7, 4, 2),
            ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 6, 8, 3),
            ([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 3, 8, 3),
            ([1], 1, 2, None),
            ([1, 2], 1, 2, 1),
            ([2, 1], 2, 1, 2),
            ([1, None, 2, None, 3], 2, 3, 2),
            ([4, 2, 6, 1, 3, 5, 7], 1, 7, 4),
            ([4, 2, 6, 1, 3, 5, 7], 5, 7, 6),
            ([-1000000000, 1000000000, 0], 1000000000, 0, -1000000000),
            ([10, 5, 15, 3, 7, None, 18], 18, 15, 15),
        ],
    )
    def test_lowest_common_ancestor(
        self, root_list: list[int | None], p_val: int, q_val: int, expected_val: int | None
    ):
        result = run_lowest_common_ancestor(Solution, root_list, p_val, q_val)
        assert_lowest_common_ancestor(result, expected_val)

    @pytest.mark.parametrize(
        "root_list, p_val, q_val, expected_val",
        [
            ([0, *[x for i in range(1, 10000) for x in (None, i)]], 9999, 5000, 5000),
            ([0, *[x for i in range(1, 10000) for x in (None, i)]], 9999, 10000, None),
            ([*range(10000)], 9999, 9998, 311),
            ([*range(10000)], 8191, 6, 0),
        ],
    )
    def test_lowest_common_ancestor_near_limits(
        self, root_list: list[int | None], p_val: int, q_val: int, expected_val: int | None
    ):
        result = run_lowest_common_ancestor(Solution, root_list, p_val, q_val)
        assert_lowest_common_ancestor(result, expected_val)
