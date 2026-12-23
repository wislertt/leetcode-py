import pytest

from leetcode_py import logged_test

from .helpers import assert_copy_random_binary_tree, run_copy_random_binary_tree
from .solution import Solution


class TestCloneBinaryTreeWithRandomPointer:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nodes, expected",
        [
            ([[1, None], None, [4, 3], [7, 0]], [[1, None], None, [4, 3], [7, 0]]),
            (
                [[1, 4], None, [1, 0], None, [1, 5], [1, 5]],
                [[1, 4], None, [1, 0], None, [1, 5], [1, 5]],
            ),
            (
                [[1, 6], [2, 5], [3, 4], [4, 3], [5, 2], [6, 1], [7, 0]],
                [[1, 6], [2, 5], [3, 4], [4, 3], [5, 2], [6, 1], [7, 0]],
            ),
            ([], []),
            ([[1, None]], [[1, None]]),
            ([[1000000, 0]], [[1000000, 0]]),
            ([[1, 1], [2, 0]], [[1, 1], [2, 0]]),
            ([[1, None], [2, None], [3, None]], [[1, None], [2, None], [3, None]]),
            ([[5, 0], [5, 1], [5, 2]], [[5, 0], [5, 1], [5, 2]]),
            ([[1, 3], [2, None], None, [3, 0]], [[1, 3], [2, None], None, [3, 0]]),
            ([[2, 2], None, [2, 2]], [[2, 2], None, [2, 2]]),
            ([[9, 3], [8, 3], [7, 3], [6, 3]], [[9, 3], [8, 3], [7, 3], [6, 3]]),
            (
                [
                    [46, 3],
                    [87, 7],
                    [80, 6],
                    [12, 5],
                    None,
                    [15, None],
                    [60, None],
                    [88, 7],
                    None,
                    None,
                    [18, 2],
                ],
                [
                    [46, 3],
                    [87, 7],
                    [80, 6],
                    [12, 5],
                    None,
                    [15, None],
                    [60, None],
                    [88, 7],
                    None,
                    None,
                    [18, 2],
                ],
            ),
            (
                [
                    [34, 7],
                    [15, 7],
                    [88, 6],
                    [19, 11],
                    None,
                    None,
                    [33, 7],
                    [37, 18],
                    None,
                    None,
                    [33, 10],
                    [26, 13],
                    None,
                    [9, 18],
                    None,
                    None,
                    None,
                    None,
                    [58, 11],
                    [77, 2],
                    [25, None],
                ],
                [
                    [34, 7],
                    [15, 7],
                    [88, 6],
                    [19, 11],
                    None,
                    None,
                    [33, 7],
                    [37, 18],
                    None,
                    None,
                    [33, 10],
                    [26, 13],
                    None,
                    [9, 18],
                    None,
                    None,
                    None,
                    None,
                    [58, 11],
                    [77, 2],
                    [25, None],
                ],
            ),
            (
                [
                    [71, 18],
                    [24, 19],
                    None,
                    [4, None],
                    [94, 21],
                    None,
                    [78, 19],
                    None,
                    [95, 24],
                    None,
                    None,
                    [94, 26],
                    [84, 0],
                    [61, 19],
                    [81, 6],
                    None,
                    [22, 1],
                    [8, 23],
                    [24, 1],
                    [88, 18],
                    [83, 23],
                    [44, 16],
                    [21, 23],
                    [48, 14],
                    [1, 13],
                    None,
                    [71, 12],
                ],
                [
                    [71, 18],
                    [24, 19],
                    None,
                    [4, None],
                    [94, 21],
                    None,
                    [78, 19],
                    None,
                    [95, 24],
                    None,
                    None,
                    [94, 26],
                    [84, 0],
                    [61, 19],
                    [81, 6],
                    None,
                    [22, 1],
                    [8, 23],
                    [24, 1],
                    [88, 18],
                    [83, 23],
                    [44, 16],
                    [21, 23],
                    [48, 14],
                    [1, 13],
                    None,
                    [71, 12],
                ],
            ),
        ],
    )
    def test_copy_random_binary_tree(
        self, nodes: list[list[int | None] | None], expected: list[list[int | None] | None]
    ):
        result = run_copy_random_binary_tree(Solution, nodes)
        assert_copy_random_binary_tree(result, expected)

    @pytest.mark.parametrize(
        "nodes, expected",
        [
            pytest.param(
                [[i + 1, 999 - i] for i in range(1000)],
                [[i + 1, 999 - i] for i in range(1000)],
                id="complete-1000",
            ),
            pytest.param(
                [[1, 1998], *([None, [10**6, 0]] * 999)],
                [[1, 1998], *([None, [10**6, 0]] * 999)],
                id="right-chain-random-to-ends",
            ),
            pytest.param(
                [[1, 2], *(x for k in range(1, 1000) for x in (None, [k, min(2 * k + 2, 1998)]))],
                [[1, 2], *(x for k in range(1, 1000) for x in (None, [k, min(2 * k + 2, 1998)]))],
                id="right-chain-random-forward",
            ),
        ],
    )
    def test_copy_random_binary_tree_near_limits(
        self, nodes: list[list[int | None] | None], expected: list[list[int | None] | None]
    ):
        result = run_copy_random_binary_tree(Solution, nodes)
        assert_copy_random_binary_tree(result, expected)
