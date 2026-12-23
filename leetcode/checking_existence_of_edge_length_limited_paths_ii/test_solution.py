from typing import Any

import pytest

from leetcode_py import logged_test

from .helpers import assert_distance_limited_paths, run_distance_limited_paths
from .solution import DistanceLimitedPathsExist


class TestCheckingExistenceOfEdgeLengthLimitedPathsII:
    @logged_test
    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            (
                ["DistanceLimitedPathsExist", "query", "query", "query", "query"],
                [
                    [6, [[0, 2, 4], [0, 3, 2], [1, 2, 3], [2, 3, 1], [4, 5, 5]]],
                    [2, 3, 2],
                    [1, 3, 3],
                    [2, 0, 3],
                    [0, 5, 6],
                ],
                [None, True, False, True, False],
            ),
            (
                ["DistanceLimitedPathsExist", "query", "query"],
                [[2, []], [0, 1, 1], [1, 0, 1000000000]],
                [None, False, False],
            ),
            (
                ["DistanceLimitedPathsExist", "query", "query", "query"],
                [[2, [[0, 1, 1]]], [0, 1, 1], [0, 1, 2], [1, 0, 2]],
                [None, False, True, True],
            ),
            (
                ["DistanceLimitedPathsExist", "query"],
                [[2, [[1, 0, 1000000000]]], [0, 1, 1000000000]],
                [None, False],
            ),
            (
                ["DistanceLimitedPathsExist", "query", "query"],
                [[2, [[0, 1, 999999999]]], [0, 1, 1000000000], [0, 1, 999999999]],
                [None, True, False],
            ),
            (
                ["DistanceLimitedPathsExist", "query", "query"],
                [[2, [[0, 1, 9], [0, 1, 3], [1, 0, 7]]], [0, 1, 3], [0, 1, 4]],
                [None, False, True],
            ),
            (
                ["DistanceLimitedPathsExist", "query", "query", "query", "query"],
                [
                    [4, [[0, 1, 1], [1, 2, 2], [2, 3, 3]]],
                    [0, 3, 4],
                    [0, 3, 3],
                    [0, 2, 3],
                    [0, 2, 2],
                ],
                [None, True, False, True, False],
            ),
            (
                ["DistanceLimitedPathsExist", "query", "query", "query", "query"],
                [
                    [6, [[0, 1, 4], [1, 2, 4], [3, 4, 4], [4, 5, 4]]],
                    [0, 2, 5],
                    [0, 2, 4],
                    [2, 3, 100],
                    [3, 5, 5],
                ],
                [None, True, False, False, True],
            ),
            (
                ["DistanceLimitedPathsExist", "query", "query", "query", "query"],
                [
                    [5, [[0, 1, 8], [0, 2, 6], [0, 3, 4], [0, 4, 2]]],
                    [4, 3, 5],
                    [4, 1, 8],
                    [4, 1, 9],
                    [1, 2, 9],
                ],
                [None, True, False, True, True],
            ),
            (
                ["DistanceLimitedPathsExist", "query", "query", "query", "query"],
                [
                    [4, [[0, 1, 2], [2, 3, 2], [1, 2, 9]]],
                    [0, 3, 9],
                    [0, 3, 10],
                    [0, 1, 3],
                    [1, 2, 3],
                ],
                [None, False, True, True, False],
            ),
            (["DistanceLimitedPathsExist"], [[3, [[0, 1, 5]]]], [None]),
            (
                ["DistanceLimitedPathsExist", "query", "query", "query", "query", "query"],
                [
                    [4, [[0, 1, 16], [0, 2, 8], [1, 2, 1], [2, 3, 16]]],
                    [0, 2, 17],
                    [0, 1, 4],
                    [1, 2, 13],
                    [0, 3, 3],
                    [2, 0, 6],
                ],
                [None, True, False, True, False, False],
            ),
            (
                ["DistanceLimitedPathsExist", "query", "query", "query", "query", "query", "query"],
                [
                    [5, [[0, 1, 19], [2, 1, 2], [1, 0, 3], [3, 1, 9], [3, 4, 12], [0, 4, 14]]],
                    [4, 3, 20],
                    [2, 3, 20],
                    [4, 3, 20],
                    [4, 2, 13],
                    [3, 4, 14],
                    [0, 3, 15],
                ],
                [None, True, True, True, True, True, True],
            ),
            (
                ["DistanceLimitedPathsExist", "query", "query", "query", "query", "query", "query"],
                [
                    [6, [[5, 0, 9], [4, 5, 11], [4, 1, 7], [1, 5, 14], [1, 5, 14], [4, 2, 4]]],
                    [0, 4, 10],
                    [0, 2, 12],
                    [1, 5, 12],
                    [2, 0, 15],
                    [3, 0, 12],
                    [4, 5, 22],
                ],
                [None, False, True, True, True, False, True],
            ),
            (
                ["DistanceLimitedPathsExist", "query", "query", "query", "query", "query", "query"],
                [
                    [
                        8,
                        [
                            [7, 1, 1],
                            [3, 6, 6],
                            [7, 4, 7],
                            [5, 7, 9],
                            [0, 4, 9],
                            [7, 5, 5],
                            [4, 5, 4],
                            [5, 7, 15],
                        ],
                    ],
                    [2, 7, 3],
                    [3, 0, 22],
                    [0, 5, 7],
                    [3, 7, 12],
                    [7, 2, 19],
                    [0, 4, 8],
                ],
                [None, False, False, False, False, False, False],
            ),
            (
                ["DistanceLimitedPathsExist", "query", "query", "query", "query", "query", "query"],
                [
                    [
                        10,
                        [
                            [4, 2, 7],
                            [4, 2, 7],
                            [2, 3, 12],
                            [1, 3, 19],
                            [1, 7, 7],
                            [0, 3, 10],
                            [8, 0, 17],
                            [2, 5, 19],
                            [7, 6, 7],
                            [1, 7, 16],
                            [5, 7, 16],
                            [1, 8, 19],
                        ],
                    ],
                    [4, 8, 1],
                    [5, 8, 2],
                    [1, 6, 6],
                    [8, 2, 2],
                    [7, 4, 9],
                    [9, 2, 6],
                ],
                [None, False, False, False, False, False, False],
            ),
        ],
    )
    def test_distance_limited_paths(
        self, operations: list[str], inputs: list[list[Any]], expected: list[bool | None]
    ):
        result, _ = run_distance_limited_paths(DistanceLimitedPathsExist, operations, inputs)
        assert_distance_limited_paths(result, expected)

    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            pytest.param(
                ["DistanceLimitedPathsExist"] + ["query"] * 9999,
                [[10000, [[i, i + 1, i + 1] for i in range(9999)]]]
                + [[0, i, i + i % 2] for i in range(1, 10000)],
                [None] + [i % 2 == 1 for i in range(1, 10000)],
                id="long-chain",
            ),
            pytest.param(
                ["DistanceLimitedPathsExist"] + ["query"] * 10000,
                [[10000, [[0, i % 9999 + 1, 10**9 - (i % 9999 + 1) % 2] for i in range(10000)]]]
                + [[1, i % 9998 + 2, 10**9] for i in range(10000)],
                [None] + [i % 2 == 1 for i in range(10000)],
                id="big-star",
            ),
        ],
    )
    def test_distance_limited_paths_near_limits(
        self, operations: list[str], inputs: list[list[Any]], expected: list[bool | None]
    ):
        result, _ = run_distance_limited_paths(DistanceLimitedPathsExist, operations, inputs)
        assert_distance_limited_paths(result, expected)
