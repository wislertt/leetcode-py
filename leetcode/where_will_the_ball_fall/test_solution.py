import pytest

from leetcode_py import logged_test

from .helpers import assert_find_ball, run_find_ball
from .solution import Solution


class TestWhereWillTheBallFall:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "grid, expected",
        [
            (
                [
                    [1, 1, 1, -1, -1],
                    [1, 1, 1, -1, -1],
                    [-1, -1, -1, 1, 1],
                    [1, 1, 1, 1, -1],
                    [-1, -1, -1, -1, -1],
                ],
                [1, -1, -1, -1, -1],
            ),
            ([[-1]], [-1]),
            (
                [
                    [1, 1, 1, 1, 1, 1],
                    [-1, -1, -1, -1, -1, -1],
                    [1, 1, 1, 1, 1, 1],
                    [-1, -1, -1, -1, -1, -1],
                ],
                [0, 1, 2, 3, 4, -1],
            ),
            ([[1]], [-1]),
            ([[1, 1]], [1, -1]),
            ([[-1, -1]], [-1, 0]),
            ([[1, -1]], [-1, -1]),
            ([[-1, 1]], [-1, -1]),
            ([[1], [-1], [1]], [-1]),
            ([[1, 1, 1], [1, 1, 1]], [2, -1, -1]),
            ([[-1, -1, -1], [-1, -1, -1]], [-1, -1, 0]),
            ([[1, 1, -1, -1], [-1, -1, 1, 1]], [0, -1, -1, 3]),
            ([[-1, -1, 1, 1], [1, -1, -1, -1], [-1, 1, 1, 1]], [-1, -1, 3, -1]),
            (
                [
                    [1, 1, -1, 1, -1, -1, 1],
                    [1, 1, 1, -1, 1, 1, 1],
                    [1, 1, 1, 1, 1, 1, 1],
                    [-1, 1, 1, 1, 1, 1, -1],
                ],
                [4, -1, -1, -1, -1, -1, -1],
            ),
            (
                [
                    [-1, 1, 1, -1, 1, -1, 1, 1],
                    [1, 1, 1, 1, -1, 1, 1, -1],
                    [1, -1, 1, 1, 1, 1, 1, 1],
                    [1, 1, 1, 1, 1, -1, -1, -1],
                    [1, 1, 1, -1, 1, -1, -1, -1],
                    [-1, 1, 1, 1, 1, 1, 1, -1],
                ],
                [-1, -1, -1, -1, -1, -1, -1, -1],
            ),
        ],
    )
    def test_find_ball(self, grid: list[list[int]], expected: list[int]):
        result = run_find_ball(Solution, grid)
        assert_find_ball(result, expected)

    @pytest.mark.parametrize(
        "grid, expected",
        [
            ([[1] * 100 for _ in range(100)], [-1] * 100),
            ([[1] * 100, [-1] * 100] * 50, [*range(99), -1]),
            ([[1] * 100], [*range(1, 100), -1]),
            ([[-1] * 100], [-1, *range(99)]),
            ([[1]] * 100, [-1]),
            ([[1, -1] * 50 for _ in range(100)], [-1] * 100),
        ],
    )
    def test_find_ball_near_limits(self, grid: list[list[int]], expected: list[int]):
        result = run_find_ball(Solution, grid)
        assert_find_ball(result, expected)
