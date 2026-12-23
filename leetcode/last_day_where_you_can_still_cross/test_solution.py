import pytest

from leetcode_py import logged_test

from .helpers import assert_latest_day_to_cross, run_latest_day_to_cross
from .solution import Solution


class TestLastDayWhereYouCanStillCross:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "row, col, cells, expected",
        [
            (2, 2, [[1, 1], [2, 1], [1, 2], [2, 2]], 2),
            (2, 2, [[1, 1], [1, 2], [2, 1], [2, 2]], 1),
            (3, 3, [[1, 2], [2, 1], [3, 3], [2, 2], [1, 1], [1, 3], [2, 3], [3, 2], [3, 1]], 3),
            (2, 3, [[1, 1], [1, 2], [1, 3], [2, 1], [2, 2], [2, 3]], 2),
            (3, 2, [[3, 2], [3, 1], [2, 2], [2, 1], [1, 2], [1, 1]], 1),
            (3, 2, [[1, 1], [2, 1], [3, 1], [1, 2], [2, 2], [3, 2]], 3),
            (2, 2, [[1, 1], [2, 2], [1, 2], [2, 1]], 1),
            (2, 4, [[2, 3], [1, 4], [2, 1], [1, 1], [2, 4], [1, 2], [2, 2], [1, 3]], 5),
            (4, 2, [[3, 2], [2, 2], [2, 1], [1, 2], [4, 1], [3, 1], [4, 2], [1, 1]], 2),
            (3, 3, [[1, 1], [3, 1], [1, 3], [3, 2], [1, 2], [2, 1], [3, 3], [2, 2], [2, 3]], 4),
            (
                3,
                4,
                [
                    [3, 4],
                    [3, 2],
                    [1, 4],
                    [2, 3],
                    [2, 1],
                    [2, 2],
                    [1, 2],
                    [3, 1],
                    [1, 3],
                    [2, 4],
                    [3, 3],
                    [1, 1],
                ],
                4,
            ),
            (
                4,
                3,
                [
                    [4, 1],
                    [4, 3],
                    [2, 3],
                    [4, 2],
                    [1, 1],
                    [2, 2],
                    [1, 2],
                    [3, 2],
                    [3, 1],
                    [1, 3],
                    [2, 1],
                    [3, 3],
                ],
                3,
            ),
            (
                4,
                4,
                [
                    [2, 1],
                    [2, 2],
                    [3, 1],
                    [4, 3],
                    [3, 3],
                    [3, 2],
                    [2, 4],
                    [1, 4],
                    [4, 2],
                    [4, 4],
                    [1, 2],
                    [3, 4],
                    [2, 3],
                    [1, 3],
                    [1, 1],
                    [4, 1],
                ],
                6,
            ),
            (
                5,
                3,
                [
                    [4, 3],
                    [3, 3],
                    [1, 3],
                    [3, 1],
                    [2, 1],
                    [5, 2],
                    [2, 2],
                    [3, 2],
                    [1, 2],
                    [5, 3],
                    [1, 1],
                    [4, 1],
                    [5, 1],
                    [2, 3],
                    [4, 2],
                ],
                6,
            ),
        ],
    )
    def test_latest_day_to_cross(self, row: int, col: int, cells: list[list[int]], expected: int):
        result = run_latest_day_to_cross(Solution, row, col, cells)
        assert_latest_day_to_cross(result, expected)

    @pytest.mark.parametrize(
        "row, col, cells, expected",
        [
            (2, 10000, [[r, c] for r in (1, 2) for c in range(1, 10001)], 9999),
            (10000, 2, [[r, c] for r in range(1, 10001) for c in (1, 2)], 1),
            (10000, 2, [[r, c] for c in (1, 2) for r in range(1, 10001)], 10000),
            (100, 200, [[r, c] for c in range(1, 201) for r in range(1, 101)], 19900),
        ],
    )
    def test_latest_day_to_cross_near_limits(
        self, row: int, col: int, cells: list[list[int]], expected: int
    ):
        result = run_latest_day_to_cross(Solution, row, col, cells)
        assert_latest_day_to_cross(result, expected)
