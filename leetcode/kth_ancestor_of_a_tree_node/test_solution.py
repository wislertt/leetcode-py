from typing import Any

import pytest

from leetcode_py import logged_test

from .helpers import assert_tree_ancestor, run_tree_ancestor
from .solution import TreeAncestor


class TestTreeAncestor:
    @logged_test
    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            (
                ["TreeAncestor", "getKthAncestor", "getKthAncestor", "getKthAncestor"],
                [[7, [-1, 0, 0, 1, 1, 2, 2]], [3, 1], [5, 2], [6, 3]],
                [None, 1, 0, -1],
            ),
            (["TreeAncestor", "getKthAncestor"], [[1, [-1]], [0, 1]], [None, -1]),
            (
                [
                    "TreeAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                ],
                [[2, [-1, 0]], [1, 1], [1, 2], [0, 1], [0, 2]],
                [None, 0, -1, -1, -1],
            ),
            (
                [
                    "TreeAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                ],
                [[5, [-1, 0, 1, 2, 3]], [4, 1], [4, 2], [4, 3], [4, 4], [4, 5]],
                [None, 3, 2, 1, 0, -1],
            ),
            (
                [
                    "TreeAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                ],
                [[5, [-1, 0, 0, 0, 0]], [1, 1], [4, 1], [4, 2], [0, 5]],
                [None, 0, 0, -1, -1],
            ),
            (
                [
                    "TreeAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                ],
                [[5, [-1, 2, 3, 4, 0]], [1, 1], [1, 3], [1, 4], [1, 5]],
                [None, 2, 4, 0, -1],
            ),
            (
                [
                    "TreeAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                ],
                [[8, [-1, 0, 1, 2, 3, 4, 5, 6]], [7, 7], [7, 4], [7, 8], [3, 3]],
                [None, 0, 3, -1, 0],
            ),
            (
                ["TreeAncestor", "getKthAncestor", "getKthAncestor", "getKthAncestor"],
                [[9, [-1, 0, 1, 2, 3, 4, 5, 6, 7]], [8, 8], [8, 9], [8, 5]],
                [None, 0, -1, 3],
            ),
            (
                [
                    "TreeAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                ],
                [[5, [-1, 0, 0, 1, 2]], [3, 2], [3, 2], [4, 1], [4, 3]],
                [None, 0, 0, 2, -1],
            ),
            (
                [
                    "TreeAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                ],
                [[6, [-1, 4, 5, 0, 2, 0]], [4, 1], [5, 2], [0, 4], [4, 4], [5, 3], [3, 4]],
                [None, 2, -1, -1, -1, -1, -1],
            ),
            (
                [
                    "TreeAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                ],
                [[9, [-1, 7, 0, 2, 5, 2, 7, 3, 1]], [2, 2], [7, 3], [0, 5], [8, 1], [0, 4], [0, 1]],
                [None, -1, 0, -1, 1, -1, -1],
            ),
            (
                [
                    "TreeAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                ],
                [
                    [12, [-1, 8, 4, 8, 1, 2, 4, 2, 10, 3, 0, 10]],
                    [4, 2],
                    [9, 1],
                    [5, 3],
                    [10, 5],
                    [6, 4],
                    [9, 4],
                ],
                [None, 8, 3, 1, -1, 10, 0],
            ),
            (
                [
                    "TreeAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                    "getKthAncestor",
                ],
                [
                    [15, [-1, 3, 3, 10, 11, 10, 14, 14, 13, 6, 0, 7, 1, 7, 12]],
                    [3, 4],
                    [9, 4],
                    [12, 5],
                    [5, 3],
                    [12, 4],
                    [4, 5],
                ],
                [None, -1, 1, -1, -1, 0, 1],
            ),
        ],
    )
    def test_tree_ancestor(
        self, operations: list[str], inputs: list[list[Any]], expected: list[int | None]
    ):
        result, _ = run_tree_ancestor(TreeAncestor, operations, inputs)
        assert_tree_ancestor(result, expected)

    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            (
                ["TreeAncestor", *["getKthAncestor"] * 4],
                [
                    [50000, [-1, *range(49999)]],
                    [49999, 49999],
                    [49999, 50000],
                    [49999, 1],
                    [25000, 12345],
                ],
                [None, 0, -1, 49998, 12655],
            ),
            (
                ["TreeAncestor", *["getKthAncestor"] * 50000],
                [[50000, [-1] + [0] * 49999], *[[49999, 1]] * 50000],
                [None, *[0] * 50000],
            ),
        ],
    )
    def test_tree_ancestor_near_limits(
        self, operations: list[str], inputs: list[list[Any]], expected: list[int | None]
    ):
        result, _ = run_tree_ancestor(TreeAncestor, operations, inputs)
        assert_tree_ancestor(result, expected)
