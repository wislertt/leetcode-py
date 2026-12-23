import pytest

from leetcode_py import logged_test

from .helpers import assert_mru_queue, run_mru_queue
from .solution import MRUQueue


class TestDesignMostRecentlyUsedQueue:
    @logged_test
    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            (
                ["MRUQueue", "fetch", "fetch", "fetch", "fetch"],
                [[8], [3], [5], [2], [8]],
                [None, 3, 6, 2, 2],
            ),
            (["MRUQueue", "fetch"], [[1], [1]], [None, 1]),
            (["MRUQueue", "fetch", "fetch", "fetch"], [[1], [1], [1], [1]], [None, 1, 1, 1]),
            (
                ["MRUQueue", "fetch", "fetch", "fetch", "fetch"],
                [[2], [1], [1], [1], [1]],
                [None, 1, 2, 1, 2],
            ),
            (
                ["MRUQueue", "fetch", "fetch", "fetch", "fetch"],
                [[2], [2], [2], [1], [2]],
                [None, 2, 2, 1, 1],
            ),
            (
                ["MRUQueue", "fetch", "fetch", "fetch", "fetch", "fetch", "fetch"],
                [[5], [1], [1], [1], [1], [1], [1]],
                [None, 1, 2, 3, 4, 5, 1],
            ),
            (["MRUQueue", "fetch", "fetch", "fetch"], [[5], [5], [5], [5]], [None, 5, 5, 5]),
            (
                ["MRUQueue", "fetch", "fetch", "fetch", "fetch", "fetch"],
                [[5], [1], [2], [3], [4], [5]],
                [None, 1, 3, 5, 3, 3],
            ),
            (
                ["MRUQueue", "fetch", "fetch", "fetch", "fetch", "fetch"],
                [[6], [3], [3], [3], [3], [3]],
                [None, 3, 4, 5, 6, 3],
            ),
            (
                ["MRUQueue", "fetch", "fetch", "fetch", "fetch", "fetch", "fetch", "fetch"],
                [[7], [4], [1], [7], [2], [6], [1], [1]],
                [None, 4, 1, 1, 3, 1, 2, 5],
            ),
            (
                [
                    "MRUQueue",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                ],
                [[15], [14], [8], [11], [14], [6], [7], [10], [15], [8]],
                [None, 14, 8, 12, 8, 6, 9, 15, 15, 11],
            ),
            (
                [
                    "MRUQueue",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                ],
                [[13], [8], [7], [6], [10], [8], [10], [13], [4], [7], [11], [6], [6], [5], [1]],
                [None, 8, 7, 6, 13, 11, 7, 7, 4, 12, 7, 10, 8, 9, 1],
            ),
            (
                ["MRUQueue", "fetch", "fetch", "fetch", "fetch", "fetch"],
                [[3], [3], [1], [1], [1], [1]],
                [None, 3, 1, 2, 3, 1],
            ),
            (
                [
                    "MRUQueue",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                ],
                [[8], [7], [5], [6], [2], [4], [1], [2], [5], [3]],
                [None, 7, 5, 8, 2, 6, 1, 4, 2, 5],
            ),
            (
                [
                    "MRUQueue",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                ],
                [[4], [3], [2], [3], [3], [4], [3], [2], [3]],
                [None, 3, 2, 3, 2, 2, 3, 4, 3],
            ),
            (
                [
                    "MRUQueue",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                    "fetch",
                ],
                [[4], [3], [2], [2], [3], [2], [2], [2], [4], [4], [3], [3], [4], [3]],
                [None, 3, 2, 4, 2, 3, 4, 2, 2, 2, 4, 2, 2, 4],
            ),
        ],
    )
    def test_mru_queue(
        self, operations: list[str], inputs: list[list[int]], expected: list[int | None]
    ):
        result, _ = run_mru_queue(MRUQueue, operations, inputs)
        assert_mru_queue(result, expected)

    @pytest.mark.parametrize(
        "operations, inputs, expected",
        [
            (["MRUQueue", *["fetch"] * 2000], [[2000], *[[1]] * 2000], [None, *range(1, 2001)]),
            (["MRUQueue", *["fetch"] * 2000], [[2000], *[[2000]] * 2000], [None, *[2000] * 2000]),
        ],
    )
    def test_mru_queue_near_limits(
        self, operations: list[str], inputs: list[list[int]], expected: list[int | None]
    ):
        result, _ = run_mru_queue(MRUQueue, operations, inputs)
        assert_mru_queue(result, expected)
