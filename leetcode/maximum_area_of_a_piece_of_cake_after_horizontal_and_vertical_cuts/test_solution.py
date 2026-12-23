import pytest

from leetcode_py import logged_test

from .helpers import assert_max_area, run_max_area
from .solution import Solution


class TestMaximumAreaOfAPieceOfCakeAfterHorizontalAndVerticalCuts:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "h, w, horizontal_cuts, vertical_cuts, expected",
        [
            (5, 4, [1, 2, 4], [1, 3], 4),
            (5, 4, [3, 1], [1], 6),
            (5, 4, [3], [3], 9),
            (2, 2, [1], [1], 1),
            (10, 10, [5], [5], 25),
            (8, 8, [1, 2, 3, 4, 5, 6, 7], [1, 2, 3, 4, 5, 6, 7], 1),
            (1000000000, 1000000000, [1], [1], 64),
            (1000000000, 1000000000, [999999999], [500000000], 28),
            (1000000000, 2, [500000000], [1], 500000000),
            (10, 7, [7, 8, 9, 5, 4], [5, 1], 16),
            (19, 9, [16, 17, 1, 10], [1, 2, 4, 6, 8, 3], 18),
            (27, 25, [6, 14], [15], 195),
            (16, 18, [6, 4], [17], 170),
            (3, 22, [1], [10, 14, 17], 20),
            (4, 18, [3], [13, 14], 39),
            (17, 6, [14, 8, 15], [2, 5, 1, 4, 3], 8),
        ],
    )
    def test_max_area(
        self, h: int, w: int, horizontal_cuts: list[int], vertical_cuts: list[int], expected: int
    ):
        result = run_max_area(Solution, h, w, horizontal_cuts, vertical_cuts)
        assert_max_area(result, expected)

    @pytest.mark.parametrize(
        "h, w, horizontal_cuts, vertical_cuts, expected",
        [
            (1000000000, 1000000000, list(range(1, 100001)), list(range(1, 100001)), 1399979),
            (100001, 100001, list(range(1, 100001)), list(range(100000, 0, -1)), 1),
            (
                1000000000,
                1000000000,
                list(range(5000, 500000001, 5000)),
                list(range(999995000, 0, -10000)),
                999965007,
            ),
        ],
    )
    def test_max_area_near_limits(
        self, h: int, w: int, horizontal_cuts: list[int], vertical_cuts: list[int], expected: int
    ):
        result = run_max_area(Solution, h, w, horizontal_cuts, vertical_cuts)
        assert_max_area(result, expected)
