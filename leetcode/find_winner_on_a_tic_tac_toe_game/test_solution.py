import pytest

from leetcode_py import logged_test

from .helpers import assert_tictactoe, run_tictactoe
from .solution import Solution


class TestFindWinnerOnATicTacToeGame:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "moves, expected",
        [
            ([[0, 0], [2, 0], [1, 1], [2, 1], [2, 2]], "A"),
            ([[0, 0], [1, 1], [0, 1], [0, 2], [1, 0], [2, 0]], "B"),
            ([[0, 0], [1, 1], [2, 0], [1, 0], [1, 2], [2, 1], [0, 1], [0, 2], [2, 2]], "Draw"),
            ([[1, 1]], "Pending"),
            ([[0, 0], [1, 1]], "Pending"),
            ([[0, 0], [1, 0], [0, 1], [1, 1], [0, 2]], "A"),
            ([[0, 0], [2, 0], [0, 1], [2, 1], [1, 1], [2, 2]], "B"),
            ([[0, 1], [0, 0], [1, 1], [1, 0], [2, 1]], "A"),
            ([[0, 0], [0, 2], [1, 0], [1, 2], [1, 1], [2, 2]], "B"),
            ([[0, 2], [0, 0], [1, 1], [0, 1], [2, 0]], "A"),
            ([[0, 1], [0, 0], [0, 2], [1, 1], [1, 0], [2, 2]], "B"),
            ([[0, 0], [0, 1], [0, 2], [1, 1], [1, 0], [1, 2], [2, 1], [2, 0]], "Pending"),
            ([[0, 0], [0, 1], [1, 1], [0, 2], [1, 2], [1, 0], [2, 1], [2, 0], [2, 2]], "A"),
        ],
    )
    def test_tictactoe(self, moves: list[list[int]], expected: str):
        result = run_tictactoe(Solution, moves)
        assert_tictactoe(result, expected)
