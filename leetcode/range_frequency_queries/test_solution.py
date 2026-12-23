from typing import Any

import pytest

from leetcode_py import logged_test

from .helpers import assert_range_frequency_queries, run_range_frequency_queries
from .solution import RangeFreqQuery


class TestRangeFrequencyQueries:
    @logged_test
    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            (
                ["RangeFreqQuery", "query", "query"],
                [[[12, 33, 4, 56, 22, 2, 34, 33, 22, 12, 34, 56]], [1, 2, 4], [0, 11, 33]],
                [None, 1, 2],
            ),
            (["RangeFreqQuery", "query", "query"], [[[7]], [0, 0, 7], [0, 0, 8]], [None, 1, 0]),
            (
                ["RangeFreqQuery", "query", "query", "query", "query"],
                [[[1, 1, 1, 1, 1]], [0, 4, 1], [1, 3, 1], [2, 2, 1], [0, 4, 2]],
                [None, 5, 3, 1, 0],
            ),
            (
                ["RangeFreqQuery", "query", "query", "query", "query"],
                [[[1, 2, 3, 4, 5]], [0, 4, 1], [0, 4, 5], [1, 3, 1], [1, 3, 5]],
                [None, 1, 1, 0, 0],
            ),
            (
                ["RangeFreqQuery", "query", "query", "query"],
                [[[5, 4, 3, 2, 1]], [0, 0, 5], [4, 4, 1], [1, 3, 3]],
                [None, 1, 1, 1],
            ),
            (
                ["RangeFreqQuery", "query", "query", "query", "query"],
                [[[2, 9, 2, 9, 2, 9]], [0, 5, 2], [1, 4, 9], [2, 2, 2], [3, 3, 2]],
                [None, 3, 2, 1, 0],
            ),
            (
                ["RangeFreqQuery", "query", "query", "query", "query"],
                [[[10000, 1, 10000]], [0, 2, 10000], [1, 1, 10000], [0, 2, 1], [0, 2, 9999]],
                [None, 2, 0, 1, 0],
            ),
            (
                ["RangeFreqQuery", "query", "query", "query", "query", "query"],
                [[[3, 8, 3, 8, 3]], [0, 0, 3], [4, 4, 3], [0, 4, 3], [1, 3, 3], [0, 4, 8]],
                [None, 1, 1, 3, 1, 2],
            ),
            (
                ["RangeFreqQuery", "query", "query", "query", "query"],
                [[[6, 6, 1, 1, 6, 6]], [2, 3, 6], [0, 1, 6], [4, 5, 6], [1, 4, 1]],
                [None, 0, 2, 2, 2],
            ),
            (
                ["RangeFreqQuery", "query", "query", "query", "query", "query", "query"],
                [
                    [[1, 4, 4, 4, 3, 2, 4, 4, 2, 2]],
                    [3, 4, 4],
                    [3, 6, 5],
                    [5, 8, 3],
                    [2, 2, 4],
                    [0, 5, 2],
                    [1, 4, 3],
                ],
                [None, 1, 0, 0, 1, 1, 1],
            ),
            (
                ["RangeFreqQuery", "query", "query", "query", "query", "query", "query"],
                [
                    [[1, 4, 3, 3, 1, 2, 4, 4, 2, 3, 4, 3, 2, 1, 4]],
                    [2, 6, 5],
                    [9, 11, 5],
                    [6, 7, 2],
                    [1, 5, 2],
                    [8, 9, 5],
                    [5, 14, 3],
                ],
                [None, 0, 0, 0, 1, 0, 2],
            ),
            (
                ["RangeFreqQuery", "query", "query", "query", "query", "query", "query"],
                [
                    [[2, 4, 1, 4, 1, 1, 4, 2, 4, 1, 2, 1, 4, 1, 1, 3, 2, 1, 3, 3]],
                    [4, 5, 3],
                    [7, 13, 3],
                    [3, 5, 1],
                    [2, 4, 2],
                    [1, 14, 5],
                    [5, 11, 2],
                ],
                [None, 0, 0, 2, 0, 0, 2],
            ),
        ],
    )
    def test_range_frequency_queries(
        self, operations: list[str], inputs: list[list[Any]], expected: list[Any]
    ):
        result = run_range_frequency_queries(RangeFreqQuery, operations, inputs)
        assert_range_frequency_queries(result, expected)

    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            (
                ["RangeFreqQuery"] + ["query"] * 100000,
                [[[1] * 100000]] + [[0, 99999, 1]] * 100000,
                [None] + [100000] * 100000,
            ),
            (
                ["RangeFreqQuery"] + ["query"] * 100000,
                [[[i % 10000 + 1 for i in range(100000)]]] + [[0, 99999, 10000]] * 100000,
                [None] + [10] * 100000,
            ),
        ],
    )
    def test_range_frequency_queries_near_limits(
        self, operations: list[str], inputs: list[list[Any]], expected: list[Any]
    ):
        result = run_range_frequency_queries(RangeFreqQuery, operations, inputs)
        assert_range_frequency_queries(result, expected)
