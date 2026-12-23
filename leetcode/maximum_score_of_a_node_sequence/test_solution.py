import pytest

from leetcode_py import logged_test

from .helpers import assert_maximum_score, run_maximum_score
from .solution import Solution


class TestMaximumScoreOfANodeSequence:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "scores, edges, expected",
        [
            ([5, 2, 9, 8, 4], [[0, 1], [1, 2], [2, 3], [0, 2], [1, 3], [2, 4]], 24),
            ([9, 20, 6, 4, 11, 12], [[0, 3], [5, 3], [2, 4], [1, 3]], -1),
            ([1, 2, 3, 4], [], -1),
            ([1, 2, 3, 4], [[0, 1], [1, 2], [2, 3]], 10),
            ([10, 1, 1, 1], [[0, 1], [0, 2], [0, 3]], -1),
            ([4, 5, 6, 100], [[0, 1], [1, 2], [2, 0]], -1),
            ([7, 7, 7, 7], [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]], 28),
            ([100000000, 100000000, 100000000, 100000000], [[3, 2], [2, 1], [1, 0]], 400000000),
            ([1, 2, 3, 4, 5, 6], [[0, 1], [1, 2], [3, 4], [4, 5]], -1),
            ([50, 50, 1, 1, 90], [[0, 1], [0, 4], [1, 4], [0, 2], [1, 3]], 191),
            ([33, 37, 20, 28, 18], [[0, 4], [1, 2], [1, 4], [0, 3], [1, 3]], 118),
            (
                [43, 6, 39, 4, 4, 1],
                [[1, 5], [0, 3], [0, 2], [1, 3], [2, 5], [2, 4], [1, 4], [4, 5]],
                92,
            ),
            (
                [36, 21, 9, 9, 19, 38, 8],
                [[3, 6], [2, 4], [1, 6], [1, 4], [1, 2], [5, 6], [3, 4], [2, 5], [1, 5]],
                87,
            ),
            (
                [32, 38, 21, 3, 30, 16, 45, 16],
                [
                    [3, 7],
                    [4, 5],
                    [4, 7],
                    [0, 2],
                    [3, 4],
                    [1, 4],
                    [0, 5],
                    [1, 7],
                    [1, 3],
                    [4, 6],
                    [5, 6],
                    [0, 4],
                ],
                129,
            ),
        ],
    )
    def test_maximum_score(self, scores: list[int], edges: list[list[int]], expected: int):
        result = run_maximum_score(Solution, scores, edges)
        assert_maximum_score(result, expected)

    @pytest.mark.parametrize(
        "scores, edges, expected",
        [
            ([1] * 49996 + [10**8] * 4, [[i, i + 1] for i in range(49999)], 4 * 10**8),
            ([10**8] * 50000, [[0, i] for i in range(1, 50000)], -1),
            (list(range(1, 50001)), [[i, i + 1] for i in range(49999)], 199994),
        ],
    )
    def test_maximum_score_near_limits(
        self, scores: list[int], edges: list[list[int]], expected: int
    ):
        result = run_maximum_score(Solution, scores, edges)
        assert_maximum_score(result, expected)
