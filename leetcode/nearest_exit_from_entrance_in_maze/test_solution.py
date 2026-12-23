import pytest

from leetcode_py import logged_test

from .helpers import assert_nearest_exit, run_nearest_exit
from .solution import Solution


class TestNearestExitFromEntranceInMaze:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "maze, entrance, expected",
        [
            ([["+", "+", ".", "+"], [".", ".", ".", "+"], ["+", "+", "+", "."]], [1, 2], 1),
            ([["+", "+", "+"], [".", ".", "."], ["+", "+", "+"]], [1, 0], 2),
            ([[".", "+"]], [0, 0], -1),
            ([["."]], [0, 0], -1),
            ([[".", "."]], [0, 0], 1),
            ([["."], ["."], ["."]], [1, 0], 1),
            ([["+", "+", "+"], ["+", ".", "+"], ["+", "+", "+"]], [1, 1], -1),
            ([["+", ".", "+"], ["+", ".", "+"], ["+", "+", "+"]], [1, 1], 1),
            ([[".", ".", "."], [".", ".", "."], [".", ".", "."]], [1, 1], 1),
            (
                [
                    ["+", "+", "+", "+", "+"],
                    ["+", ".", ".", ".", "+"],
                    ["+", ".", "+", ".", "+"],
                    ["+", ".", ".", ".", "+"],
                    ["+", "+", "+", ".", "+"],
                ],
                [1, 1],
                5,
            ),
            (
                [
                    ["+", "+", "+", "+", "+", "+", "+"],
                    ["+", ".", ".", ".", ".", ".", "+"],
                    ["+", "+", "+", "+", "+", ".", "+"],
                    ["+", ".", ".", ".", ".", ".", "+"],
                    ["+", ".", "+", "+", "+", "+", "+"],
                ],
                [1, 1],
                11,
            ),
            (
                [
                    ["+", ".", "+", "+", "+"],
                    ["+", ".", "+", ".", "+"],
                    ["+", ".", ".", ".", "+"],
                    ["+", "+", "+", "+", "+"],
                ],
                [0, 1],
                -1,
            ),
            (
                [
                    [".", ".", ".", ".", "."],
                    [".", ".", ".", ".", "."],
                    [".", ".", ".", "+", "+"],
                    ["+", "+", ".", ".", "+"],
                    [".", ".", ".", ".", "+"],
                ],
                [3, 3],
                1,
            ),
            (
                [
                    [".", ".", ".", ".", "+"],
                    ["+", "+", ".", ".", "."],
                    [".", ".", ".", "+", "+"],
                    ["+", "+", ".", ".", "+"],
                    ["+", "+", ".", ".", "."],
                ],
                [4, 3],
                1,
            ),
            (
                [
                    [".", ".", "+", "+"],
                    ["+", "+", "+", "+"],
                    ["+", ".", ".", "+"],
                    [".", ".", ".", "."],
                    [".", "+", ".", "."],
                ],
                [4, 0],
                1,
            ),
            ([[".", ".", "+"], [".", ".", "."], [".", ".", "."]], [2, 0], 1),
        ],
    )
    def test_nearest_exit(self, maze: list[list[str]], entrance: list[int], expected: int):
        result = run_nearest_exit(Solution, maze, entrance)
        assert_nearest_exit(result, expected)

    @pytest.mark.parametrize(
        "maze, entrance, expected",
        [
            pytest.param([["."] * 100 for _ in range(100)], [50, 50], 49, id="all-open"),
            pytest.param(
                [["+"] * 100] * 50 + [["."] * 100] + [["+"] * 100] * 49,
                [50, 0],
                99,
                id="long-corridor",
            ),
            pytest.param(
                [["+"] * 100] * 50 + [["."] * 99 + ["+"]] + [["+"] * 100] * 49,
                [50, 0],
                -1,
                id="blocked-corridor",
            ),
            pytest.param(
                [["+"] * 100]
                + [
                    ["+"] + ["."] * 98 + ["+"]
                    if r % 2
                    else ["+"] * (98 if r % 4 == 2 else 1)
                    + ["."]
                    + ["+"] * (1 if r % 4 == 2 else 98)
                    for r in range(1, 98)
                ]
                + [["+"] + ["."] + ["+"] * 98] * 2,
                [1, 1],
                4754,
                id="serpentine",
            ),
        ],
    )
    def test_nearest_exit_near_limits(
        self, maze: list[list[str]], entrance: list[int], expected: int
    ):
        result = run_nearest_exit(Solution, maze, entrance)
        assert_nearest_exit(result, expected)
