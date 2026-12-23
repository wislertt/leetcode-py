from typing import Any

import pytest

from leetcode_py import logged_test

from .helpers import assert_find_sum_pairs, run_find_sum_pairs
from .solution import FindSumPairs


class TestFindingPairsWithACertainSum:
    @logged_test
    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            (
                ["FindSumPairs", "count", "add", "count", "count", "add", "add", "count"],
                [
                    [[1, 1, 2, 2, 2, 3], [1, 4, 5, 2, 5, 4]],
                    [7],
                    [3, 2],
                    [8],
                    [4],
                    [0, 1],
                    [1, 1],
                    [7],
                ],
                [None, 8, None, 2, 1, None, None, 11],
            ),
            (
                ["FindSumPairs", "count", "count", "count"],
                [[[1], [1]], [2], [1], [3]],
                [None, 1, 0, 0],
            ),
            (
                ["FindSumPairs", "add", "count", "count"],
                [[[1], [1]], [0, 1], [2], [3]],
                [None, None, 0, 1],
            ),
            (
                ["FindSumPairs", "count", "add", "count", "count"],
                [[[5, 5, 5], [3, 3]], [8], [0, 1], [8], [9]],
                [None, 6, None, 3, 3],
            ),
            (
                ["FindSumPairs", "count", "count", "count"],
                [[[1, 2, 3], [4, 5, 6]], [100], [1], [7]],
                [None, 0, 0, 3],
            ),
            (
                ["FindSumPairs", "count", "add", "count", "count"],
                [[[1, 2, 3, 4], [1, 2, 3, 4]], [5], [0, 3], [5], [8]],
                [None, 4, None, 4, 2],
            ),
            (
                ["FindSumPairs", "count", "add", "count"],
                [[[1000000000], [100000]], [1000000000], [0, 100000], [1000000000]],
                [None, 0, None, 0],
            ),
            (
                ["FindSumPairs", "count", "add", "count"],
                [[[999900000], [100000, 1]], [1000000000], [1, 100000], [1000000000]],
                [None, 1, None, 1],
            ),
            (
                ["FindSumPairs", "count", "add", "add", "count", "count", "count"],
                [[[4, 1, 3], [2, 2, 2]], [5], [1, 1], [1, 1], [5], [6], [7]],
                [None, 3, None, None, 3, 2, 1],
            ),
            (
                ["FindSumPairs", "add", "add", "count", "count", "count"],
                [[[2, 7], [3]], [0, 5], [0, 5], [15], [20], [13]],
                [None, None, None, 1, 1, 0],
            ),
            (
                ["FindSumPairs", "count", "count", "count", "count", "count", "count"],
                [[[5, 5, 4], [4, 2, 2, 2]], [4], [2], [2], [2], [3], [7]],
                [None, 0, 0, 0, 0, 0, 6],
            ),
            (
                ["FindSumPairs", "add", "add", "add", "count", "add", "count", "add", "count"],
                [
                    [[3, 2, 3, 2, 1], [2, 4, 4, 3, 3]],
                    [0, 1],
                    [2, 2],
                    [1, 3],
                    [7],
                    [4, 1],
                    [10],
                    [3, 1],
                    [8],
                ],
                [None, None, None, None, 1, None, 2, None, 3],
            ),
            (
                [
                    "FindSumPairs",
                    "count",
                    "count",
                    "count",
                    "count",
                    "add",
                    "add",
                    "add",
                    "add",
                    "count",
                    "count",
                ],
                [
                    [[1, 5, 1, 3, 5, 2], [2, 5, 3, 2, 2, 2, 3, 1]],
                    [7],
                    [2],
                    [10],
                    [9],
                    [7, 2],
                    [1, 2],
                    [3, 1],
                    [7, 2],
                    [7],
                    [3],
                ],
                [None, 9, 2, 2, 0, None, None, None, None, 7, 6],
            ),
            (
                [
                    "FindSumPairs",
                    "count",
                    "count",
                    "add",
                    "add",
                    "add",
                    "count",
                    "count",
                    "add",
                    "count",
                    "count",
                    "add",
                    "count",
                ],
                [
                    [[1, 1, 2, 2, 5, 4, 1, 5], [3, 5, 1, 1, 5, 5]],
                    [7],
                    [5],
                    [5, 1],
                    [1, 1],
                    [2, 1],
                    [7],
                    [4],
                    [0, 1],
                    [5],
                    [3],
                    [1, 3],
                    [2],
                ],
                [None, 7, 4, None, None, None, 11, 5, None, 4, 5, None, 3],
            ),
        ],
    )
    def test_find_sum_pairs(
        self, operations: list[str], inputs: list[list[Any]], expected: list[int | None]
    ):
        result, _ = run_find_sum_pairs(FindSumPairs, operations, inputs)
        assert_find_sum_pairs(result, expected)

    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            (
                ["FindSumPairs"] + ["count"] * 1000,
                [[[1] * 1000, [1] * 100000]] + [[2]] * 1000,
                [None] + [100000000] * 1000,
            ),
            (
                ["FindSumPairs"] + ["add"] * 1000 + ["count"],
                [[[1] * 1000, [1] * 100000]] + [[99999, 100000]] * 1000 + [[2]],
                [None] * 1001 + [99999000],
            ),
        ],
    )
    def test_find_sum_pairs_near_limits(
        self, operations: list[str], inputs: list[list[Any]], expected: list[int | None]
    ):
        result, _ = run_find_sum_pairs(FindSumPairs, operations, inputs)
        assert_find_sum_pairs(result, expected)
