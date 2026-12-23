import pytest

from leetcode_py import logged_test

from .helpers import assert_correct_binary_tree, run_correct_binary_tree
from .solution import Solution


class TestCorrectABinaryTree:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "root_list, from_node, to_node, expected_list",
        [
            ([1, 2, 3], 2, 3, [1, None, 3]),
            (
                [8, 3, 1, 7, None, 9, 4, 2, None, None, None, 5, 6],
                7,
                4,
                [8, 3, 1, None, None, 9, 4, None, None, 5, 6],
            ),
            ([1, 2, 3, 4, None, None, 5], 4, 5, [1, 2, 3, None, None, None, 5]),
            ([0, -1, 1, None, None, -2, 2], -1, 1, [0, None, 1, -2, 2]),
            ([1000000000, -1000000000, 0], -1000000000, 0, [1000000000, None, 0]),
            ([1, 2, 3, None, None, 4, 5], 2, 3, [1, None, 3, 4, 5]),
            ([1, 2, 3, 4, None, 5, 6, 7, None, 8], 4, 6, [1, 2, 3, None, None, 5, 6, 8]),
            (
                [5, 4, 6, 3, None, None, 7, 2, None, None, 8],
                2,
                8,
                [5, 4, 6, 3, None, None, 7, None, None, None, 8],
            ),
            (
                [10, -21, -11, None, None, -44, 73, None, None, 47],
                -21,
                -11,
                [10, None, -11, -44, 73, None, None, 47],
            ),
            (
                [11, 86, 80, 49, -33, None, None, None, None, 28],
                49,
                -33,
                [11, 86, 80, None, -33, None, None, 28],
            ),
            (
                [56, -16, -10, None, 54, None, -39, -47, None, 75, None, None, None, None, 58],
                54,
                -39,
                [56, -16, -10, None, None, None, -39, 75, None, None, 58],
            ),
            (
                [21, 91, -28, -40, -1, None, -35, None, None, None, None, -11],
                -40,
                -35,
                [21, 91, -28, None, -1, None, -35, None, None, -11],
            ),
            (
                [
                    28,
                    -7,
                    70,
                    47,
                    None,
                    -27,
                    -47,
                    -22,
                    -42,
                    None,
                    None,
                    None,
                    None,
                    None,
                    None,
                    None,
                    72,
                ],
                -27,
                -47,
                [28, -7, 70, 47, None, None, -47, -22, -42, None, None, None, None, None, 72],
            ),
            (
                [-16, 62, -45, -44, 1, 71, 12, None, None, None, None, None, None, 99],
                1,
                12,
                [-16, 62, -45, -44, None, 71, 12, None, None, None, None, 99],
            ),
            (
                [97, 31, -20, None, None, None, -48, None, 78],
                31,
                -20,
                [97, None, -20, None, -48, None, 78],
            ),
            (
                [
                    -2,
                    -4,
                    82,
                    1,
                    52,
                    81,
                    60,
                    50,
                    53,
                    None,
                    None,
                    None,
                    None,
                    73,
                    88,
                    None,
                    None,
                    33,
                    93,
                    None,
                    None,
                    None,
                    49,
                ],
                52,
                60,
                [
                    -2,
                    -4,
                    82,
                    1,
                    None,
                    81,
                    60,
                    50,
                    53,
                    None,
                    None,
                    73,
                    88,
                    None,
                    None,
                    33,
                    93,
                    None,
                    None,
                    None,
                    49,
                ],
            ),
        ],
    )
    def test_correct_binary_tree(
        self,
        root_list: list[int | None],
        from_node: int,
        to_node: int,
        expected_list: list[int | None],
    ):
        result = run_correct_binary_tree(Solution, root_list, from_node, to_node)
        assert_correct_binary_tree(result, expected_list)

    @pytest.mark.parametrize(
        "root_list, from_node, to_node, expected_list",
        [
            (
                [0, 1, 2, *[v for i in range(3, 10000) for v in (i, None)]],
                9997,
                9998,
                [0, 1, 2, *[v for i in range(3, 9997) for v in (i, None)], None, None, 9998],
            ),
            (
                [0, 1, 2, *[v for i in range(3, 10000) for v in (i, None)]],
                1,
                2,
                [0, None, 2, *[v for i in range(4, 9999, 2) for v in (i, None)][:-1]],
            ),
            (list(range(1, 10001)), 5000, 5001, [*range(1, 5000), None, *range(5001, 10000)]),
        ],
    )
    def test_correct_binary_tree_near_limits(
        self,
        root_list: list[int | None],
        from_node: int,
        to_node: int,
        expected_list: list[int | None],
    ):
        result = run_correct_binary_tree(Solution, root_list, from_node, to_node)
        assert_correct_binary_tree(result, expected_list)
