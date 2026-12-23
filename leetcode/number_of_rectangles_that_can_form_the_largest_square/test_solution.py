import pytest

from leetcode_py import logged_test

from .helpers import assert_count_good_rectangles, run_count_good_rectangles
from .solution import Solution


class TestNumberOfRectanglesThatCanFormTheLargestSquare:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "rectangles, expected",
        [
            ([[5, 8], [3, 9], [5, 12], [16, 5]], 3),
            ([[2, 3], [3, 7], [4, 3], [3, 7]], 3),
            ([[1, 2]], 1),
            ([[2, 1]], 1),
            ([[1, 2], [2, 1], [1, 3]], 3),
            ([[1, 1000000000], [1000000000, 1]], 2),
            ([[1000000000, 999999999]], 1),
            ([[2, 3], [4, 5], [6, 7]], 1),
            ([[6, 7], [4, 5], [2, 3]], 1),
            ([[5, 6], [5, 6], [5, 6], [5, 6]], 4),
            ([[100, 1], [2, 3], [3, 2]], 2),
            ([[4, 9], [9, 4], [3, 100], [100, 3]], 2),
            ([[3, 1], [1, 5], [1, 5], [2, 1], [3, 5]], 1),
            ([[1, 4], [8, 1], [7, 2], [6, 2], [6, 7], [7, 1], [3, 6], [7, 6], [7, 1], [3, 8]], 2),
            (
                [
                    [9, 2],
                    [10, 7],
                    [7, 1],
                    [9, 6],
                    [4, 8],
                    [1, 4],
                    [7, 4],
                    [2, 9],
                    [9, 4],
                    [10, 1],
                    [8, 5],
                    [8, 4],
                    [3, 9],
                    [8, 9],
                    [10, 8],
                ],
                2,
            ),
        ],
    )
    def test_count_good_rectangles(self, rectangles: list[list[int]], expected: int):
        result = run_count_good_rectangles(Solution, rectangles)
        assert_count_good_rectangles(result, expected)

    @pytest.mark.parametrize(
        "rectangles, expected",
        [
            ([[10**9, 10**9 - 1] for _ in range(1000)], 1000),
            ([[i, i + 1] for i in range(1, 1001)], 1),
            ([[1, i] for i in range(2, 1002)], 1000),
        ],
    )
    def test_count_good_rectangles_near_limits(self, rectangles: list[list[int]], expected: int):
        result = run_count_good_rectangles(Solution, rectangles)
        assert_count_good_rectangles(result, expected)
