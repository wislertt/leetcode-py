import pytest

from leetcode_py import logged_test

from .helpers import assert_check_overlap, run_check_overlap
from .solution import Solution


class TestCircleAndRectangleOverlapping:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "radius, x_center, y_center, x1, y1, x2, y2, expected",
        [
            (1, 0, 0, 1, -1, 3, 1, True),
            (1, 1, 1, 1, -3, 2, -1, False),
            (1, 0, 0, -1, 0, 0, 1, True),
            (1, 0, 0, -1, -1, 1, 1, True),
            (1, 0, 0, -5, -5, 5, 5, True),
            (10, 0, 0, -1, -1, 1, 1, True),
            (1, 0, 0, 1, 1, 2, 2, False),
            (2, 0, 0, 1, 1, 3, 3, True),
            (5, 0, 0, 3, 4, 6, 8, True),
            (5, 0, 0, 4, 4, 6, 8, False),
            (1, 0, 0, -1, 1, 1, 2, True),
            (1, 0, 0, -3, -1, -2, 1, False),
            (3, 0, 5, -10, -2, 10, 2, True),
            (2, 0, 5, -10, -2, 10, 2, False),
            (2000, -10000, -10000, 9999, 9999, 10000, 10000, False),
            (2000, 10000, 10000, -10000, -10000, 10000, 10000, True),
            (2000, -10000, 0, -8000, -1, 10000, 1, True),
            (2000, -10000, 0, -7999, -1, 10000, 1, False),
            (1, 10000, -10000, -10000, 9999, -9999, 10000, False),
        ],
    )
    def test_check_overlap(
        self,
        radius: int,
        x_center: int,
        y_center: int,
        x1: int,
        y1: int,
        x2: int,
        y2: int,
        expected: bool,
    ):
        result = run_check_overlap(Solution, radius, x_center, y_center, x1, y1, x2, y2)
        assert_check_overlap(result, expected)
