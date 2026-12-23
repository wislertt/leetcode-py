import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_moves, run_minimum_moves
from .solution import Solution


class TestMinimumMovesToReachTargetWithRotations:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "grid, expected",
        [
            (
                [
                    [0, 0, 0, 0, 0, 1],
                    [1, 1, 0, 0, 1, 0],
                    [0, 0, 0, 0, 1, 1],
                    [0, 0, 1, 0, 1, 0],
                    [0, 1, 1, 0, 0, 0],
                    [0, 1, 1, 0, 0, 0],
                ],
                11,
            ),
            (
                [
                    [0, 0, 1, 1, 1, 1],
                    [0, 0, 0, 0, 1, 1],
                    [1, 1, 0, 0, 0, 1],
                    [1, 1, 1, 0, 0, 1],
                    [1, 1, 1, 0, 0, 1],
                    [1, 1, 1, 0, 0, 0],
                ],
                9,
            ),
            ([[0, 0], [0, 0]], 1),
            ([[0, 0], [1, 0]], -1),
            ([[0, 0], [0, 1]], -1),
            ([[0, 0, 0], [0, 0, 0], [0, 0, 0]], 3),
            ([[0, 0, 1], [0, 0, 1], [0, 0, 0]], 3),
            ([[0, 0, 0], [1, 1, 0], [1, 1, 0]], -1),
            ([[0, 0, 1], [0, 0, 1], [0, 1, 0]], -1),
            ([[0, 0, 0, 1], [1, 0, 0, 1], [1, 0, 1, 1], [1, 0, 0, 0]], -1),
            (
                [
                    [0, 0, 1, 1, 1],
                    [0, 0, 1, 1, 1],
                    [0, 1, 1, 1, 1],
                    [0, 0, 1, 1, 1],
                    [0, 0, 0, 0, 0],
                ],
                9,
            ),
            ([[0, 0, 0, 0], [0, 0, 0, 1], [0, 1, 0, 0], [0, 0, 0, 0]], 7),
            (
                [
                    [0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0],
                    [1, 0, 1, 0, 1],
                    [0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0],
                ],
                9,
            ),
            (
                [
                    [0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0],
                    [0, 1, 0, 0, 1, 0],
                    [0, 0, 0, 1, 0, 0],
                    [0, 0, 0, 0, 0, 0],
                    [1, 0, 1, 0, 0, 0],
                ],
                11,
            ),
            (
                [
                    [0, 0, 0, 0, 0, 1, 1],
                    [0, 1, 0, 0, 0, 0, 0],
                    [1, 0, 0, 1, 0, 0, 0],
                    [1, 1, 0, 1, 1, 0, 1],
                    [0, 0, 0, 0, 1, 0, 0],
                    [1, 0, 0, 0, 0, 0, 0],
                    [1, 0, 0, 1, 0, 0, 0],
                ],
                13,
            ),
            (
                [
                    [0, 0, 0, 0, 1, 0, 1, 0],
                    [0, 0, 0, 1, 0, 0, 1, 0],
                    [1, 0, 1, 1, 0, 1, 1, 1],
                    [1, 0, 0, 1, 1, 1, 1, 0],
                    [0, 0, 1, 1, 0, 0, 1, 1],
                    [0, 0, 1, 0, 0, 0, 0, 0],
                    [0, 0, 0, 1, 1, 0, 0, 1],
                    [1, 0, 0, 0, 0, 0, 0, 0],
                ],
                15,
            ),
        ],
    )
    def test_minimum_moves(self, grid: list[list[int]], expected: int):
        result = run_minimum_moves(Solution, grid)
        assert_minimum_moves(result, expected)

    @pytest.mark.parametrize(
        "grid, expected",
        [
            ([[0] * 100 for _ in range(100)], 197),
            ([[0] * 100 for _ in range(99)] + [[0] * 99 + [1]], -1),
            (
                [
                    [
                        int(r - c // 3 * 3 not in ((0, 1, 2, 3, 4), (0, 1, 3, 4), (3,))[c % 3])
                        for c in range(98)
                    ]
                    for r in range(98)
                ],
                257,
            ),
        ],
    )
    def test_minimum_moves_near_limits(self, grid: list[list[int]], expected: int):
        result = run_minimum_moves(Solution, grid)
        assert_minimum_moves(result, expected)
