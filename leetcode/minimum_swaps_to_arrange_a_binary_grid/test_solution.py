import pytest

from leetcode_py import logged_test

from .helpers import assert_min_swaps, run_min_swaps
from .solution import Solution


class TestMinimumSwapsToArrangeABinaryGrid:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "grid, expected",
        [
            ([[0, 0, 1], [1, 1, 0], [1, 0, 0]], 3),
            ([[0, 1, 1, 0], [0, 1, 1, 0], [0, 1, 1, 0], [0, 1, 1, 0]], -1),
            ([[1, 0, 0], [1, 1, 0], [1, 1, 1]], 0),
            ([[0]], 0),
            ([[1]], 0),
            ([[0, 1], [1, 0]], 1),
            ([[1, 1], [1, 1]], -1),
            ([[0, 0], [0, 0]], 0),
            ([[1, 1, 1], [1, 0, 0], [1, 1, 0]], 2),
            ([[1, 0, 0], [1, 0, 0], [1, 1, 1]], 0),
            ([[0, 0, 1], [0, 0, 1], [1, 0, 0]], -1),
            ([[1, 1, 1, 1], [0, 0, 0, 0], [1, 1, 0, 0], [0, 0, 0, 0]], 3),
            ([[1, 1, 1, 0], [1, 0, 0, 0], [1, 0, 0, 0], [0, 0, 0, 0]], 2),
            (
                [
                    [1, 0, 0, 0, 0],
                    [1, 0, 1, 0, 0],
                    [0, 0, 1, 0, 0],
                    [1, 0, 0, 0, 0],
                    [0, 1, 0, 0, 0],
                ],
                2,
            ),
            (
                [
                    [1, 0, 0, 0, 0],
                    [0, 1, 0, 0, 0],
                    [1, 1, 1, 0, 1],
                    [1, 0, 0, 0, 0],
                    [0, 1, 1, 0, 0],
                ],
                2,
            ),
            (
                [
                    [0, 1, 0, 0, 0, 0],
                    [0, 1, 0, 0, 0, 0],
                    [1, 1, 0, 1, 1, 0],
                    [0, 0, 0, 0, 0, 0],
                    [0, 1, 0, 0, 0, 0],
                    [0, 1, 0, 0, 0, 0],
                ],
                4,
            ),
            (
                [
                    [0, 0, 0, 0, 0, 0],
                    [1, 0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0, 0],
                    [0, 0, 0, 1, 0, 1],
                    [1, 0, 0, 0, 0, 0],
                    [1, 0, 1, 0, 0, 0],
                ],
                2,
            ),
        ],
    )
    def test_min_swaps(self, grid: list[list[int]], expected: int):
        result = run_min_swaps(Solution, grid)
        assert_min_swaps(result, expected)

    @pytest.mark.parametrize(
        "grid, expected",
        [
            ([[1] * (200 - i) + [0] * i for i in range(200)], 19900),
            ([[1] * (i + 1) + [0] * (199 - i) for i in range(200)], 0),
            ([[0] * 200 for _ in range(200)], 0),
            ([[1] * 200 for _ in range(200)], -1),
            ([[1] * 200 for _ in range(199)] + [[0] * 200], -1),
            ([[1] * 200 for _ in range(199)] + [[1] + [0] * 199], -1),
        ],
    )
    def test_min_swaps_near_limits(self, grid: list[list[int]], expected: int):
        result = run_min_swaps(Solution, grid)
        assert_min_swaps(result, expected)
