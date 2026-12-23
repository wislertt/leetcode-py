import pytest

from leetcode_py import logged_test

from .helpers import assert_max_total_fruits, run_max_total_fruits
from .solution import Solution


class TestMaximumFruitsHarvestedAfterAtMostKSteps:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "fruits, start_pos, k, expected",
        [
            ([[2, 8], [6, 3], [8, 6]], 5, 4, 9),
            ([[0, 9], [4, 1], [5, 7], [6, 2], [7, 4], [10, 9]], 5, 4, 14),
            ([[0, 3], [6, 4], [8, 5]], 3, 2, 0),
            ([[5, 10]], 5, 0, 10),
            ([[6, 10]], 5, 0, 0),
            ([[6, 10]], 5, 1, 10),
            ([[0, 7]], 200000, 200000, 7),
            ([[1, 5], [2, 5], [3, 5], [4, 5]], 0, 4, 20),
            ([[1, 5], [2, 5], [3, 5], [4, 5]], 6, 3, 10),
            ([[3, 10], [8, 1], [9, 1]], 5, 5, 10),
            ([[3, 10], [8, 1], [9, 1]], 5, 7, 11),
            ([[3, 10], [8, 1], [9, 1]], 5, 8, 12),
            ([[2, 4], [7, 4]], 5, 6, 4),
            ([[2, 4], [7, 4]], 5, 7, 8),
            ([[0, 17], [6, 7], [10, 4], [17, 9], [18, 5], [21, 3], [26, 2]], 19, 18, 28),
            (
                [
                    [7, 2],
                    [13, 11],
                    [14, 2],
                    [16, 15],
                    [17, 15],
                    [18, 7],
                    [23, 1],
                    [28, 11],
                    [29, 7],
                ],
                29,
                7,
                19,
            ),
            ([[5, 6], [8, 16], [13, 17], [14, 3], [22, 9], [26, 16]], 8, 5, 33),
            (
                [
                    [3, 14],
                    [5, 13],
                    [12, 19],
                    [20, 7],
                    [25, 3],
                    [26, 15],
                    [27, 16],
                    [28, 8],
                    [30, 3],
                ],
                1,
                4,
                27,
            ),
            (
                [
                    [8, 1],
                    [11, 14],
                    [12, 16],
                    [14, 4],
                    [15, 9],
                    [22, 19],
                    [27, 11],
                    [28, 5],
                    [30, 14],
                ],
                18,
                15,
                62,
            ),
            (
                [[2, 8], [8, 13], [12, 1], [13, 4], [17, 11], [19, 18], [25, 7], [30, 14]],
                13,
                22,
                55,
            ),
        ],
    )
    def test_max_total_fruits(self, fruits: list[list[int]], start_pos: int, k: int, expected: int):
        result = run_max_total_fruits(Solution, fruits, start_pos, k)
        assert_max_total_fruits(result, expected)

    @pytest.mark.parametrize(
        "fruits, start_pos, k, expected",
        [
            ([[i, 10000] for i in range(100000)], 0, 200000, 1000000000),
            ([[2 * i, 10000] for i in range(100000)], 100000, 200000, 750010000),
            ([[i, 1 + i % 10000] for i in range(100001, 200001)], 0, 200000, 500050000),
            ([[2 * i, 1] for i in range(100000)], 200000, 0, 0),
        ],
    )
    def test_max_total_fruits_near_limits(
        self, fruits: list[list[int]], start_pos: int, k: int, expected: int
    ):
        result = run_max_total_fruits(Solution, fruits, start_pos, k)
        assert_max_total_fruits(result, expected)
