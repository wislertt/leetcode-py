import pytest

from leetcode_py import logged_test

from .helpers import assert_find_nearest_right_node, run_find_nearest_right_node
from .solution import Solution


class TestFindNearestRightNodeInBinaryTree:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "root_list, u_val, expected",
        [
            ([1, 2, 3, None, 4, 5, 6], 4, 5),
            ([3, None, 4, 2], 2, None),
            ([1], 1, None),
            ([1, 2, 3], 1, None),
            ([1, 2, 3], 2, 3),
            ([1, 2, 3], 3, None),
            ([5, 4], 4, None),
            ([5, None, 100000], 100000, None),
            ([1, 2, 3, 4, 5, 6, 7], 5, 6),
            ([1, 2, 3, 4, None, None, 7], 4, 7),
            ([1, 2, 3, 4, None, None, 7], 7, None),
            ([1, 2, 3, None, 4, None, 5, 6, None, None, 7], 6, 7),
            ([1, 2, 3, 4, 5, None, 6, None, None, 7, None, 8], 7, 8),
            ([10, 8, 6, 4, 2, 9, 7, 5, 3, 1], 2, 9),
        ],
    )
    def test_find_nearest_right_node(
        self, root_list: list[int | None], u_val: int, expected: int | None
    ):
        result = run_find_nearest_right_node(Solution, root_list, u_val)
        assert_find_nearest_right_node(result, expected)

    @pytest.mark.parametrize(
        "root_list, u_val, expected",
        [
            (list(range(1, 100001)), 65536, 65537),
            (list(range(1, 100001)), 65535, None),
            ([1, *(v for i in range(2, 100001) for v in (None, i))], 100000, None),
        ],
    )
    def test_find_nearest_right_node_near_limits(
        self, root_list: list[int | None], u_val: int, expected: int | None
    ):
        result = run_find_nearest_right_node(Solution, root_list, u_val)
        assert_find_nearest_right_node(result, expected)
