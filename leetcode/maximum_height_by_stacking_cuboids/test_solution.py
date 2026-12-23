import pytest

from leetcode_py import logged_test

from .helpers import assert_max_height, run_max_height
from .solution import Solution


class TestMaximumHeightByStackingCuboids:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "cuboids, expected",
        [
            ([[50, 45, 20], [95, 37, 53], [45, 23, 12]], 190),
            ([[38, 25, 45], [76, 35, 3]], 76),
            ([[7, 11, 17], [7, 17, 11], [11, 7, 17], [11, 17, 7], [17, 7, 11], [17, 11, 7]], 102),
            ([[1, 1, 1]], 1),
            ([[1, 100, 50]], 100),
            ([[100, 100, 100], [100, 100, 100]], 200),
            ([[1, 2, 3], [2, 3, 4], [3, 4, 5]], 12),
            ([[10, 10, 1], [9, 9, 2]], 10),
            ([[3, 3, 3], [2, 2, 4]], 4),
            ([[5, 5, 5], [5, 5, 4], [5, 4, 4], [4, 4, 4]], 19),
            ([[5, 8, 9], [7, 7, 7], [5, 5, 6]], 15),
            ([[5, 16, 7], [16, 13, 19], [14, 2, 18], [14, 11, 15]], 37),
            ([[4, 1, 3], [7, 6, 4], [9, 3, 5], [10, 5, 8], [4, 8, 3]], 31),
            (
                [[71, 20, 37], [37, 70, 11], [10, 4, 82], [85, 75, 95], [12, 75, 50], [49, 45, 98]],
                240,
            ),
            ([[7, 7, 9], [11, 9, 12], [6, 8, 5], [15, 8, 3], [5, 6, 3], [4, 8, 2], [6, 10, 5]], 38),
        ],
    )
    def test_max_height(self, cuboids: list[list[int]], expected: int):
        result = run_max_height(Solution, cuboids)
        assert_max_height(result, expected)

    @pytest.mark.parametrize(
        "cuboids, expected",
        [
            ([[100, 100, 100]] * 100, 10000),
            ([[1, 1, 1]] * 100, 100),
            ([[i, i, i] for i in range(1, 101)], 5050),
            ([[101 - i, i, 100] for i in range(1, 101)], 200),
        ],
    )
    def test_max_height_near_limits(self, cuboids: list[list[int]], expected: int):
        result = run_max_height(Solution, cuboids)
        assert_max_height(result, expected)
