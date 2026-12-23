import pytest

from leetcode_py import logged_test

from .helpers import assert_move_sub_tree, run_move_sub_tree
from .solution import Solution


class TestMoveSubTreeOfNAryTree:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "root_list, p, q, expected_list",
        [
            (
                [1, None, 2, 3, None, 4, 5, None, 6, None, 7, 8],
                4,
                1,
                [1, None, 2, 3, 4, None, 5, None, 6, None, 7, 8],
            ),
            (
                [1, None, 2, 3, None, 4, 5, None, 6, None, 7, 8],
                7,
                4,
                [1, None, 2, 3, None, 4, 5, None, 6, None, 7, 8],
            ),
            (
                [1, None, 2, 3, None, 4, 5, None, 6, None, 7, 8],
                3,
                8,
                [1, None, 2, None, 4, 5, None, 7, 8, None, None, None, 3, None, 6],
            ),
            ([1, None, 2, 3, None, 4], 1, 4, [4, None, 1, None, 2, 3]),
            ([1, None, 2], 2, 1, [1, None, 2]),
            ([1, None, 2], 1, 2, [2, None, 1]),
            ([1, None, 2, 3], 2, 3, [1, None, 3, None, 2]),
            ([1, None, 2, 3], 3, 1, [1, None, 2, 3]),
            ([1, None, 2, None, 3], 3, 1, [1, None, 2, 3]),
            ([1, None, 2, None, 3], 2, 3, [1, None, 3, None, 2]),
            (
                [1, None, 2, 3, None, 4, 5, None, 6, None, 7, 8],
                2,
                7,
                [1, None, 7, 3, None, 2, None, 6, None, 4, 5, None, None, 8],
            ),
            (
                [1, None, 2, 3, None, 4, 5, None, 6, None, 7, 8],
                1,
                6,
                [6, None, 1, None, 2, 3, None, 4, 5, None, None, 7, 8],
            ),
            (
                [1, None, 2, 3, None, 4, 5, None, 6, None, 7, 8],
                2,
                4,
                [1, None, 4, 3, None, 7, 8, 2, None, 6, None, None, None, 5],
            ),
            (
                [1, None, 2, 3, None, 4, 5, None, 6, None, 7, 8],
                8,
                2,
                [1, None, 2, 3, None, 4, 5, 8, None, 6, None, 7],
            ),
            (
                [1, None, 2, 3, 4, None, None, 5, None, 6],
                4,
                5,
                [1, None, 2, 3, None, None, 5, None, 4, None, 6],
            ),
            (
                [1, None, 2, 3, 4, 7, 8, None, None, 6, None, 5, None, None, None, None, 9],
                2,
                6,
                [1, None, 3, 4, 7, 8, None, 6, None, 5, None, None, None, 2, None, 9],
            ),
            (
                [
                    1,
                    None,
                    2,
                    5,
                    9,
                    None,
                    3,
                    4,
                    10,
                    None,
                    7,
                    None,
                    None,
                    None,
                    6,
                    8,
                    None,
                    None,
                    None,
                    11,
                    None,
                    12,
                ],
                11,
                1,
                [
                    1,
                    None,
                    2,
                    5,
                    9,
                    11,
                    None,
                    3,
                    4,
                    10,
                    None,
                    7,
                    None,
                    None,
                    None,
                    None,
                    6,
                    8,
                    None,
                    None,
                    None,
                    None,
                    12,
                ],
            ),
            (
                [
                    1,
                    None,
                    2,
                    3,
                    7,
                    None,
                    4,
                    9,
                    None,
                    5,
                    6,
                    10,
                    14,
                    None,
                    12,
                    None,
                    8,
                    None,
                    None,
                    13,
                    15,
                    None,
                    None,
                    11,
                ],
                4,
                3,
                [
                    1,
                    None,
                    2,
                    3,
                    7,
                    None,
                    9,
                    None,
                    5,
                    6,
                    10,
                    14,
                    4,
                    None,
                    12,
                    None,
                    None,
                    13,
                    15,
                    None,
                    None,
                    11,
                    None,
                    None,
                    8,
                ],
            ),
        ],
    )
    def test_move_sub_tree(
        self, root_list: list[int | None], p: int, q: int, expected_list: list[int | None]
    ):
        result = run_move_sub_tree(Solution, root_list, p, q)
        assert_move_sub_tree(result, expected_list)

    @pytest.mark.parametrize(
        "root_list, p, q, expected_list",
        [
            ([1, None, *range(2, 1001)], 2, 3, [1, None, *range(3, 1001), None, 2]),
            (
                [x for v in range(1, 1001) for x in (v, None)][:-1],
                2,
                1000,
                [1, None, 1000, None, *[x for v in range(2, 1000) for x in (v, None)][:-1]],
            ),
            (
                [x for v in range(1, 1001) for x in (v, None)][:-1],
                1000,
                1,
                [
                    1,
                    None,
                    2,
                    1000,
                    None,
                    3,
                    None,
                    None,
                    *[x for v in range(4, 1000) for x in (v, None)][:-1],
                ],
            ),
        ],
    )
    def test_move_sub_tree_near_limits(
        self, root_list: list[int | None], p: int, q: int, expected_list: list[int | None]
    ):
        result = run_move_sub_tree(Solution, root_list, p, q)
        assert_move_sub_tree(result, expected_list)
