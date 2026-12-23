import pytest

from leetcode_py import logged_test

from .helpers import assert_check_straight_line, run_check_straight_line
from .solution import Solution


class TestCheckIfItIsAStraightLine:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "coordinates, expected",
        [
            ([[1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7]], True),
            ([[1, 1], [2, 2], [3, 4], [4, 5], [5, 6], [7, 7]], False),
            ([[0, 0], [1, 1]], True),
            ([[-10000, 10000], [10000, -10000]], True),
            ([[0, 0], [0, 5], [0, -7]], True),
            ([[3, 4], [-2, 4], [9, 4], [0, 4]], True),
            ([[0, 0], [0, 1], [1, 0]], False),
            ([[2, 1], [4, 2], [6, 3], [-2, -1]], True),
            ([[1, 1], [2, 2], [3, 3], [4, 5]], False),
            ([[0, 0], [3, -2], [-3, 2], [6, -4], [-9, 6]], True),
            ([[5, 0], [5, 2], [5, 4], [6, 6]], False),
            ([[0, 0], [5, 0], [10, 1]], False),
            ([[0, 0], [10000, 9999], [9999, 9998]], False),
            ([[-10000, -10000], [10000, 10000], [0, 0], [1, 1], [-1, -1]], True),
        ],
    )
    def test_check_straight_line(self, coordinates: list[list[int]], expected: bool):
        result = run_check_straight_line(Solution, coordinates)
        assert_check_straight_line(result, expected)

    @pytest.mark.parametrize(
        "coordinates, expected",
        [
            ([[i, i] for i in range(-500, 500)], True),
            ([[i, 2 * i + 1] for i in range(999)] + [[999, 0]], False),
            ([[10000, i * 20 - 10000] for i in range(1000)], True),
            ([[i * 20 - 10000, -10000] for i in range(1000)], True),
            ([[i, -i] for i in range(999)] + [[10000, -9999]], False),
        ],
    )
    def test_check_straight_line_near_limits(self, coordinates: list[list[int]], expected: bool):
        result = run_check_straight_line(Solution, coordinates)
        assert_check_straight_line(result, expected)
