import pytest

from leetcode_py import logged_test

from .helpers import assert_process_queries, run_process_queries
from .solution import Solution


class TestQueriesOnAPermutationWithKey:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "queries, m, expected",
        [
            ([3, 1, 2, 1], 5, [2, 1, 2, 1]),
            ([4, 1, 2, 2], 4, [3, 1, 2, 0]),
            ([7, 5, 5, 8, 3], 8, [6, 5, 0, 7, 5]),
            ([1], 1, [0]),
            ([1], 5, [0]),
            ([5], 5, [4]),
            ([1, 1, 1, 1], 4, [0, 0, 0, 0]),
            ([1, 2, 3, 4, 5], 5, [0, 1, 2, 3, 4]),
            ([5, 4, 3, 2, 1], 5, [4, 4, 4, 4, 4]),
            ([2, 1, 2, 1, 2, 1], 6, [1, 1, 1, 1, 1, 1]),
            ([10, 10], 10, [9, 0]),
            ([5, 6, 1], 7, [4, 5, 2]),
            ([10, 8, 8, 9, 7, 9, 6, 7, 7], 10, [9, 8, 0, 9, 9, 1, 9, 2, 0]),
            ([8, 5, 5, 11, 8, 11, 4, 2, 8, 7, 6], 12, [7, 5, 0, 10, 2, 1, 6, 5, 3, 8, 8]),
            (
                [20, 19, 9, 2, 4, 15, 1, 2, 8, 15, 13, 16, 16, 17, 17, 10, 2, 18, 16, 4],
                20,
                [19, 19, 10, 4, 6, 16, 6, 3, 11, 3, 15, 17, 0, 18, 0, 15, 6, 19, 4, 9],
            ),
        ],
    )
    def test_process_queries(self, queries: list[int], m: int, expected: list[int]):
        result = run_process_queries(Solution, queries, m)
        assert_process_queries(result, expected)

    @pytest.mark.parametrize(
        "queries, m, expected",
        [
            (list(range(1, 1001)), 1000, list(range(1000))),
            ([1000] * 1000, 1000, [999] + [0] * 999),
            (list(range(1000, 0, -1)), 1000, [999] * 1000),
        ],
    )
    def test_process_queries_near_limits(self, queries: list[int], m: int, expected: list[int]):
        result = run_process_queries(Solution, queries, m)
        assert_process_queries(result, expected)
