import pytest

from leetcode_py import logged_test

from .helpers import assert_amount_painted, run_amount_painted
from .solution import Solution


class TestAmountOfNewAreaPaintedEachDay:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "paint, expected",
        [
            ([[1, 4], [4, 7], [5, 8]], [3, 3, 1]),
            ([[1, 4], [5, 8], [4, 7]], [3, 3, 1]),
            ([[1, 5], [2, 4]], [4, 0]),
            ([[0, 1]], [1]),
            ([[0, 50000]], [50000]),
            ([[49999, 50000], [0, 50000]], [1, 49999]),
            ([[2, 5], [2, 5], [2, 5]], [3, 0, 0]),
            ([[1, 2], [3, 4], [5, 6], [0, 7]], [1, 1, 1, 4]),
            ([[4, 6], [2, 8], [0, 10]], [2, 4, 4]),
            ([[0, 10], [2, 8], [4, 6]], [10, 0, 0]),
            ([[5, 9], [1, 6]], [4, 4]),
            ([[1, 6], [5, 9]], [5, 3]),
            ([[0, 3], [6, 9], [3, 6], [0, 9]], [3, 3, 3, 0]),
            ([[8, 9], [6, 7], [4, 5], [2, 3], [3, 9]], [1, 1, 1, 1, 3]),
            (
                [[14, 23], [20, 26], [26, 30], [4, 27], [17, 27], [12, 28], [19, 28], [8, 20]],
                [9, 3, 4, 10, 0, 0, 0, 0],
            ),
            ([[8, 18], [7, 8], [21, 30], [17, 28], [23, 27]], [10, 1, 9, 3, 0]),
            ([[10, 13], [6, 8], [0, 11], [14, 23], [27, 28]], [3, 2, 8, 9, 1]),
            (
                [[7, 11], [4, 18], [20, 26], [12, 21], [28, 29], [0, 5], [12, 20]],
                [4, 10, 6, 2, 1, 4, 0],
            ),
            ([[16, 20], [21, 27], [12, 25], [15, 23], [12, 22], [24, 28]], [4, 6, 5, 0, 0, 1]),
        ],
    )
    def test_amount_painted(self, paint: list[list[int]], expected: list[int]):
        result = run_amount_painted(Solution, paint)
        assert_amount_painted(result, expected)

    @pytest.mark.parametrize(
        "paint, expected",
        [
            ([[0, 50000]] * 100000, [50000] + [0] * 99999),
            ([[i, i + 1] for i in range(50000)] * 2, [1] * 50000 + [0] * 50000),
            ([[i, 50000] for i in range(49999, -1, -1)] * 2, [1] * 50000 + [0] * 50000),
            ([[0, i] for i in range(1, 50001)] * 2, [1] * 50000 + [0] * 50000),
        ],
    )
    def test_amount_painted_near_limits(self, paint: list[list[int]], expected: list[int]):
        result = run_amount_painted(Solution, paint)
        assert_amount_painted(result, expected)
