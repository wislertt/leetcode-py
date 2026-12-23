import pytest

from leetcode_py import logged_test

from .helpers import assert_highest_ranked_k_items, run_highest_ranked_k_items
from .solution import Solution


class TestKHighestRankedItemsWithinAPriceRange:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "grid, pricing, start, k, expected",
        [
            (
                [[1, 2, 0, 1], [1, 3, 0, 1], [0, 2, 5, 1]],
                [2, 5],
                [0, 0],
                3,
                [[0, 1], [1, 1], [2, 1]],
            ),
            ([[1, 2, 0, 1], [1, 3, 3, 1], [0, 2, 5, 1]], [2, 3], [2, 3], 2, [[2, 1], [1, 2]]),
            ([[1, 1, 1], [0, 0, 1], [2, 3, 4]], [2, 3], [0, 0], 3, [[2, 1], [2, 0]]),
            ([[1]], [2, 5], [0, 0], 1, []),
            ([[2]], [2, 2], [0, 0], 1, [[0, 0]]),
            ([[5, 0, 5]], [2, 10], [0, 0], 3, [[0, 0]]),
            (
                [[3, 3, 3], [3, 3, 3], [3, 3, 3]],
                [3, 3],
                [1, 1],
                9,
                [[1, 1], [0, 1], [1, 0], [1, 2], [2, 1], [0, 0], [0, 2], [2, 0], [2, 2]],
            ),
            (
                [[4, 3, 2], [1, 1, 1], [2, 3, 4]],
                [2, 4],
                [1, 1],
                4,
                [[0, 1], [2, 1], [0, 2], [2, 0]],
            ),
            (
                [[1, 7, 1], [9, 1, 6], [1, 8, 1]],
                [6, 9],
                [1, 1],
                4,
                [[1, 2], [0, 1], [2, 1], [1, 0]],
            ),
            ([[2], [1], [0], [2]], [2, 2], [1, 0], 4, [[0, 0]]),
            ([[100000, 1, 99999]], [99999, 100000], [0, 1], 2, [[0, 2], [0, 0]]),
            ([[1, 2, 3], [0, 0, 0], [4, 5, 6]], [2, 6], [0, 0], 6, [[0, 1], [0, 2]]),
            (
                [[6, 3, 0, 3], [0, 1, 5, 6], [0, 4, 2, 3]],
                [2, 6],
                [0, 0],
                4,
                [[0, 0], [0, 1], [2, 1], [1, 2]],
            ),
            (
                [[5, 4, 1, 1, 1], [1, 5, 0, 2, 2], [1, 5, 2, 6, 0], [1, 4, 4, 2, 5]],
                [2, 6],
                [0, 0],
                5,
                [[0, 0], [0, 1], [1, 1], [2, 1], [1, 3]],
            ),
            ([[1, 0, 1, 0], [2, 5, 0, 3], [1, 0, 3, 1]], [2, 4], [0, 0], 3, [[1, 0]]),
            (
                [[2, 5, 0, 5], [2, 1, 6, 3], [6, 3, 3, 0], [1, 1, 6, 1]],
                [2, 5],
                [0, 0],
                3,
                [[0, 0], [1, 0], [0, 1]],
            ),
        ],
    )
    def test_highest_ranked_k_items(
        self,
        grid: list[list[int]],
        pricing: list[int],
        start: list[int],
        k: int,
        expected: list[list[int]],
    ):
        result = run_highest_ranked_k_items(Solution, grid, pricing, start, k)
        assert_highest_ranked_k_items(result, expected)

    @pytest.mark.parametrize(
        "grid, pricing, start, k, expected",
        [
            ([[1] * 99999 + [2]], [2, 2], [0, 0], 1, [[0, 99999]]),
            (
                [[2]] * 100000,
                [2, 100000],
                [99999, 0],
                100000,
                [[r, 0] for r in range(99999, -1, -1)],
            ),
            ([[1] + [0] * 315] + [[0] * 315 + [7]] * 315, [2, 7], [0, 0], 99856, []),
        ],
    )
    def test_highest_ranked_k_items_near_limits(
        self,
        grid: list[list[int]],
        pricing: list[int],
        start: list[int],
        k: int,
        expected: list[list[int]],
    ):
        result = run_highest_ranked_k_items(Solution, grid, pricing, start, k)
        assert_highest_ranked_k_items(result, expected)
