from typing import Any

import pytest

from leetcode_py import logged_test

from .helpers import assert_subrectangle_queries, run_subrectangle_queries
from .solution import SubrectangleQueries


class TestSubrectangleQueries:
    @logged_test
    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            (
                [
                    "SubrectangleQueries",
                    "get_value",
                    "update_subrectangle",
                    "get_value",
                    "get_value",
                    "update_subrectangle",
                    "get_value",
                    "get_value",
                ],
                [
                    [[[1, 2, 1], [4, 3, 4], [3, 2, 1], [1, 1, 1]]],
                    [0, 2],
                    [0, 0, 3, 2, 5],
                    [0, 2],
                    [3, 1],
                    [3, 0, 3, 2, 10],
                    [3, 1],
                    [0, 2],
                ],
                [None, 1, None, 5, 5, None, 10, 5],
            ),
            (
                [
                    "SubrectangleQueries",
                    "get_value",
                    "update_subrectangle",
                    "get_value",
                    "get_value",
                    "update_subrectangle",
                    "get_value",
                ],
                [
                    [[[1, 1, 1], [2, 2, 2], [3, 3, 3]]],
                    [0, 0],
                    [0, 0, 2, 2, 100],
                    [0, 0],
                    [2, 2],
                    [1, 1, 2, 2, 20],
                    [2, 2],
                ],
                [None, 1, None, 100, 100, None, 20],
            ),
            (["SubrectangleQueries", "get_value"], [[[[7]]], [0, 0]], [None, 7]),
            (
                ["SubrectangleQueries", "update_subrectangle", "get_value"],
                [[[[1]]], [0, 0, 0, 0, 1000000000], [0, 0]],
                [None, None, 1000000000],
            ),
            (
                [
                    "SubrectangleQueries",
                    "update_subrectangle",
                    "get_value",
                    "get_value",
                    "get_value",
                    "get_value",
                ],
                [[[[1, 2], [3, 4]]], [0, 0, 0, 0, 9], [0, 0], [0, 1], [1, 0], [1, 1]],
                [None, None, 9, 2, 3, 4],
            ),
            (
                [
                    "SubrectangleQueries",
                    "update_subrectangle",
                    "update_subrectangle",
                    "get_value",
                    "get_value",
                ],
                [[[[1, 2], [3, 4]]], [0, 0, 1, 1, 8], [0, 0, 1, 1, 6], [0, 0], [1, 1]],
                [None, None, None, 6, 6],
            ),
            (
                [
                    "SubrectangleQueries",
                    "update_subrectangle",
                    "update_subrectangle",
                    "get_value",
                    "get_value",
                    "get_value",
                    "get_value",
                ],
                [
                    [[[1, 2], [3, 4]]],
                    [0, 0, 0, 1, 5],
                    [0, 1, 1, 1, 6],
                    [0, 0],
                    [0, 1],
                    [1, 0],
                    [1, 1],
                ],
                [None, None, None, 5, 6, 3, 6],
            ),
            (
                [
                    "SubrectangleQueries",
                    "update_subrectangle",
                    "get_value",
                    "get_value",
                    "get_value",
                    "get_value",
                ],
                [[[[1, 2, 3, 4, 5]]], [0, 1, 0, 3, 9], [0, 0], [0, 1], [0, 3], [0, 4]],
                [None, None, 1, 9, 9, 5],
            ),
            (
                [
                    "SubrectangleQueries",
                    "update_subrectangle",
                    "get_value",
                    "get_value",
                    "get_value",
                    "get_value",
                ],
                [[[[1], [2], [3], [4]]], [1, 0, 2, 0, 7], [0, 0], [1, 0], [2, 0], [3, 0]],
                [None, None, 1, 7, 7, 4],
            ),
            (
                [
                    "SubrectangleQueries",
                    "get_value",
                    "update_subrectangle",
                    "get_value",
                    "get_value",
                ],
                [[[[5, 5], [5, 5]]], [1, 1], [1, 1, 1, 1, 5], [1, 1], [0, 0]],
                [None, 5, None, 5, 5],
            ),
            (
                [
                    "SubrectangleQueries",
                    "update_subrectangle",
                    "get_value",
                    "update_subrectangle",
                    "get_value",
                    "update_subrectangle",
                    "get_value",
                    "update_subrectangle",
                    "get_value",
                ],
                [
                    [[[9, 1, 4], [6, 3, 7], [3, 2, 5]]],
                    [1, 2, 1, 2, 37],
                    [1, 1],
                    [0, 0, 1, 0, 79],
                    [1, 1],
                    [0, 0, 2, 0, 78],
                    [0, 1],
                    [1, 0, 1, 0, 77],
                    [2, 1],
                ],
                [None, None, 3, None, 3, None, 1, None, 2],
            ),
            (
                [
                    "SubrectangleQueries",
                    "update_subrectangle",
                    "get_value",
                    "update_subrectangle",
                    "get_value",
                    "update_subrectangle",
                    "get_value",
                    "update_subrectangle",
                    "get_value",
                ],
                [
                    [[[6, 4, 9, 9, 3], [4, 4, 3, 6, 8], [6, 8, 7, 4, 6], [7, 7, 3, 1, 1]]],
                    [0, 3, 3, 3, 75],
                    [3, 2],
                    [0, 0, 1, 0, 64],
                    [1, 2],
                    [3, 2, 3, 3, 67],
                    [0, 0],
                    [3, 2, 3, 4, 55],
                    [3, 0],
                ],
                [None, None, 3, None, 3, None, 64, None, 7],
            ),
            (
                [
                    "SubrectangleQueries",
                    "update_subrectangle",
                    "get_value",
                    "update_subrectangle",
                    "get_value",
                    "update_subrectangle",
                    "get_value",
                    "update_subrectangle",
                    "get_value",
                ],
                [
                    [[[6, 2, 7, 1], [4, 9, 9, 3], [1, 8, 4, 8], [5, 8, 8, 2], [4, 7, 8, 7]]],
                    [0, 0, 2, 1, 92],
                    [3, 0],
                    [2, 0, 3, 3, 42],
                    [0, 1],
                    [0, 0, 3, 0, 90],
                    [0, 2],
                    [3, 0, 4, 3, 22],
                    [4, 0],
                ],
                [None, None, 5, None, 92, None, 7, None, 22],
            ),
            (
                [
                    "SubrectangleQueries",
                    "update_subrectangle",
                    "get_value",
                    "update_subrectangle",
                    "get_value",
                    "update_subrectangle",
                    "get_value",
                    "update_subrectangle",
                    "get_value",
                ],
                [
                    [
                        [
                            [4, 1, 9, 8, 1, 7],
                            [4, 1, 3, 2, 4, 2],
                            [9, 8, 9, 1, 9, 6],
                            [2, 4, 8, 6, 3, 8],
                            [8, 7, 6, 4, 5, 8],
                            [6, 1, 5, 6, 5, 5],
                        ]
                    ],
                    [2, 2, 5, 4, 50],
                    [1, 4],
                    [0, 0, 5, 5, 46],
                    [3, 4],
                    [0, 0, 2, 1, 31],
                    [2, 2],
                    [2, 2, 2, 4, 79],
                    [3, 3],
                ],
                [None, None, 4, None, 46, None, 46, None, 46],
            ),
        ],
    )
    def test_subrectangle_queries(
        self, operations: list[str], inputs: list[list[Any]], expected: list[int | None]
    ):
        result, _ = run_subrectangle_queries(SubrectangleQueries, operations, inputs)
        assert_subrectangle_queries(result, expected)

    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            (
                ["SubrectangleQueries", *["update_subrectangle", "get_value"] * 250],
                [[[[1] * 100 for _ in range(100)]], *[[0, 0, 99, 99, 10**9], [99, 99]] * 250],
                [None, *[None, 10**9] * 250],
            )
        ],
    )
    def test_subrectangle_queries_near_limits(
        self, operations: list[str], inputs: list[list[Any]], expected: list[int | None]
    ):
        result, _ = run_subrectangle_queries(SubrectangleQueries, operations, inputs)
        assert_subrectangle_queries(result, expected)
