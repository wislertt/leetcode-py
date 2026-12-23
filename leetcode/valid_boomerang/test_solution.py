import pytest

from leetcode_py import logged_test

from .helpers import assert_is_boomerang, run_is_boomerang
from .solution import Solution


class TestValidBoomerang:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "points, expected",
        [
            ([[1, 1], [2, 3], [3, 2]], True),
            ([[1, 1], [2, 2], [3, 3]], False),
            ([[0, 0], [0, 0], [0, 0]], False),
            ([[1, 1], [1, 1], [2, 3]], False),
            ([[1, 1], [2, 3], [1, 1]], False),
            ([[2, 3], [1, 1], [1, 1]], False),
            ([[5, 0], [5, 50], [5, 100]], False),
            ([[0, 7], [100, 7], [50, 7]], False),
            ([[0, 0], [0, 1], [1, 0]], True),
            ([[0, 0], [100, 100], [100, 99]], True),
            ([[0, 100], [50, 50], [100, 0]], False),
            ([[0, 0], [99, 98], [100, 99]], True),
            ([[3, 3], [1, 1], [2, 2]], False),
            ([[0, 0], [1, 2], [2, 4]], False),
            ([[0, 0], [1, 2], [2, 1]], True),
            ([[0, 0], [0, 2], [2, 1]], True),
            ([[0, 1], [3, 3], [6, 5]], False),
            ([[0, 0], [100, 0], [0, 100]], True),
            ([[10, 56], [86, 63], [84, 13]], True),
            ([[5, 2], [45, 85], [36, 74]], True),
            ([[31, 80], [17, 76], [0, 65]], True),
            ([[19, 84], [37, 5], [68, 9]], True),
            ([[43, 49], [94, 4], [33, 38]], True),
            ([[0, 48], [52, 94], [81, 31]], True),
        ],
    )
    def test_is_boomerang(self, points: list[list[int]], expected: bool):
        result = run_is_boomerang(Solution, points)
        assert_is_boomerang(result, expected)
