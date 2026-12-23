import pytest

from leetcode_py import logged_test

from .helpers import assert_is_printable, run_is_printable
from .solution import Solution


class TestStrangePrinterII:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "target_grid, expected",
        [
            ([[1, 1, 1, 1], [1, 2, 2, 1], [1, 2, 2, 1], [1, 1, 1, 1]], True),
            ([[1, 1, 1, 1], [1, 1, 3, 3], [1, 1, 3, 4], [5, 5, 1, 4]], True),
            ([[1, 2, 1], [2, 1, 2], [1, 2, 1]], False),
            ([[1]], True),
            ([[60]], True),
            ([[1, 2, 3, 4, 5]], True),
            ([[1], [2], [1]], True),
            ([[1, 2, 1, 2]], False),
            ([[1, 1, 1], [3, 1, 3]], False),
            ([[2, 2, 2], [2, 2, 2]], True),
            ([[1, 2], [2, 1]], False),
            ([[1, 2, 1], [3, 2, 3], [1, 2, 1]], True),
            ([[1, 3, 1], [2, 2, 2], [1, 3, 1]], True),
            ([[1, 2, 3, 1]], True),
            ([[4, 2, 4], [4, 2, 4]], True),
            ([[1, 1, 2], [1, 3, 3], [2, 3, 3]], True),
        ],
    )
    def test_is_printable(self, target_grid: list[list[int]], expected: bool):
        result = run_is_printable(Solution, target_grid)
        assert_is_printable(result, expected)

    @pytest.mark.parametrize(
        "target_grid, expected",
        [
            ([[1] * 60 for _ in range(60)], True),
            ([[r + 1] * 60 for r in range(60)], True),
            ([[min(r, c, 59 - r, 59 - c) + 1 for c in range(60)] for r in range(60)], True),
            ([[(r + c) % 2 + 1 for c in range(60)] for r in range(60)], False),
            ([[(r * 60 + c) % 60 + 1 for c in range(60)] for r in range(60)], True),
            ([[(r + c) % 60 + 1 for c in range(60)] for r in range(60)], False),
        ],
    )
    def test_is_printable_near_limits(self, target_grid: list[list[int]], expected: bool):
        result = run_is_printable(Solution, target_grid)
        assert_is_printable(result, expected)
