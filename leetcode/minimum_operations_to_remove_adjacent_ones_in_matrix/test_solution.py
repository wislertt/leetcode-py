import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_operations, run_minimum_operations
from .solution import Solution


class TestMinimumOperationsToRemoveAdjacentOnesInMatrix:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "grid, expected",
        [
            ([[1, 1, 0], [0, 1, 1], [1, 1, 1]], 3),
            ([[0, 0, 0], [0, 0, 0], [0, 0, 0]], 0),
            ([[0, 1], [1, 0]], 0),
            ([[0]], 0),
            ([[1]], 0),
            ([[1, 1]], 1),
            ([[1], [1], [1]], 1),
            ([[1, 1, 1, 1, 1]], 2),
            ([[1, 1], [1, 1]], 2),
            ([[1, 1, 1], [1, 1, 1], [1, 1, 1]], 4),
            ([[0, 1, 0], [1, 1, 1], [0, 1, 0]], 1),
            ([[1, 1, 1], [1, 0, 1], [1, 1, 1]], 4),
            ([[1, 0, 1], [1, 1, 1], [1, 0, 1]], 2),
            ([[0, 1, 0, 1, 1], [0, 1, 1, 0, 1]], 2),
            ([[1, 0, 0, 1], [1, 0, 0, 1], [1, 0, 1, 1]], 3),
            ([[1, 1, 1, 1], [0, 0, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]], 7),
            ([[1, 1, 1, 1, 1], [1, 0, 0, 0, 1], [0, 1, 1, 1, 1], [1, 0, 0, 0, 0]], 5),
            ([[1, 1, 1], [1, 1, 0], [1, 1, 1], [0, 1, 1], [1, 0, 1]], 4),
        ],
    )
    def test_minimum_operations(self, grid: list[list[int]], expected: int):
        result = run_minimum_operations(Solution, grid)
        assert_minimum_operations(result, expected)

    @pytest.mark.parametrize(
        "grid, expected",
        [
            pytest.param([[1] * 300 for _ in range(300)], 45000, id="all-ones"),
            pytest.param(
                [[(r + c) % 2 for c in range(300)] for r in range(300)], 0, id="checkerboard"
            ),
            pytest.param([[1] * 300], 150, id="single-row"),
            pytest.param(
                [
                    [int(r % 2 == 0 or c == (299 if r % 4 == 1 else 0)) for c in range(300)]
                    for r in range(299)
                ],
                22574,
                id="serpentine",
            ),
        ],
    )
    def test_minimum_operations_near_limits(self, grid: list[list[int]], expected: int):
        result = run_minimum_operations(Solution, grid)
        assert_minimum_operations(result, expected)
