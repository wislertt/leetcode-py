import pytest

from leetcode_py import logged_test

from .helpers import assert_count_combinations, run_count_combinations
from .solution import Solution


class TestNumberOfValidMoveCombinationsOnChessboard:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "pieces, positions, expected",
        [
            (["rook"], [[1, 1]], 15),
            (["queen"], [[1, 1]], 22),
            (["bishop"], [[4, 3]], 12),
            (["rook"], [[4, 4]], 15),
            (["queen"], [[4, 4]], 28),
            (["bishop"], [[1, 1]], 8),
            (["bishop"], [[8, 1]], 8),
            (["rook", "rook"], [[1, 1], [8, 8]], 223),
            (["rook", "rook"], [[1, 1], [1, 2]], 196),
            (["bishop", "bishop"], [[1, 1], [1, 2]], 64),
            (["queen", "bishop"], [[5, 7], [3, 4]], 281),
            (["queen", "rook"], [[4, 4], [4, 5]], 375),
            (["rook", "bishop", "queen"], [[1, 1], [8, 8], [4, 5]], 3135),
            (["bishop", "bishop", "bishop"], [[2, 2], [2, 4], [2, 6]], 540),
            (["rook", "rook", "rook", "rook"], [[1, 1], [1, 8], [8, 1], [8, 8]], 33009),
            (["queen", "rook", "rook", "bishop"], [[4, 4], [4, 5], [5, 4], [5, 5]], 40824),
        ],
    )
    def test_count_combinations(self, pieces: list[str], positions: list[list[int]], expected: int):
        result = run_count_combinations(Solution, pieces, positions)
        assert_count_combinations(result, expected)
