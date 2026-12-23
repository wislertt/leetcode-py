import pytest

from leetcode_py import logged_test

from .helpers import assert_queens_attack_the_king, run_queens_attack_the_king
from .solution import Solution


class TestQueensThatCanAttackTheKing:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "queens, king, expected",
        [
            ([[0, 1], [1, 0], [4, 0], [0, 4], [3, 3], [2, 4]], [0, 0], [[0, 1], [1, 0], [3, 3]]),
            (
                [[0, 0], [1, 1], [2, 2], [3, 4], [3, 5], [4, 4], [4, 5]],
                [3, 3],
                [[2, 2], [3, 4], [4, 4]],
            ),
            ([[0, 0]], [7, 7], [[0, 0]]),
            ([[1, 2]], [0, 0], []),
            ([[7, 0]], [0, 7], [[7, 0]]),
            ([[3, 7], [3, 6], [3, 5]], [3, 0], [[3, 5]]),
            ([[0, 4], [7, 4], [4, 0], [4, 7]], [4, 4], [[0, 4], [4, 0], [4, 7], [7, 4]]),
            ([[1, 1], [1, 7], [7, 1], [7, 7]], [4, 4], [[1, 1], [1, 7], [7, 1], [7, 7]]),
            ([[2, 3], [3, 2], [5, 6], [6, 5], [2, 5], [5, 2]], [4, 4], []),
            (
                [[r, c] for r in range(8) for c in range(8) if [r, c] != [3, 3]],
                [3, 3],
                [[2, 2], [2, 3], [2, 4], [3, 2], [3, 4], [4, 2], [4, 3], [4, 4]],
            ),
            (
                [[r, c] for r in range(8) for c in range(8) if [r, c] != [0, 0]],
                [0, 0],
                [[0, 1], [1, 0], [1, 1]],
            ),
            (
                [[r, c] for r in range(8) for c in range(8) if [r, c] != [7, 3]],
                [7, 3],
                [[6, 2], [6, 3], [6, 4], [7, 2], [7, 4]],
            ),
            (
                [[r, c] for r in range(8) for c in (0, 7)],
                [4, 3],
                [[0, 7], [1, 0], [4, 0], [4, 7], [7, 0]],
            ),
            ([[7, 6], [3, 2], [5, 1], [4, 5], [5, 5]], [0, 0], [[5, 5]]),
            (
                [[5, 0], [6, 1], [4, 4], [3, 7], [4, 3], [2, 2], [4, 2], [1, 7]],
                [3, 1],
                [[2, 2], [3, 7], [4, 2], [6, 1]],
            ),
            (
                [[6, 1], [1, 7], [7, 2], [1, 4], [7, 1], [0, 7], [6, 0], [4, 3], [0, 2], [2, 0]],
                [2, 4],
                [[0, 2], [1, 4], [2, 0], [6, 0]],
            ),
            (
                [
                    [0, 2],
                    [7, 0],
                    [6, 1],
                    [0, 4],
                    [7, 6],
                    [2, 1],
                    [3, 5],
                    [2, 0],
                    [6, 5],
                    [1, 4],
                    [6, 2],
                    [2, 3],
                ],
                [4, 0],
                [[0, 4], [2, 0], [6, 2], [7, 0]],
            ),
        ],
    )
    def test_queens_attack_the_king(
        self, queens: list[list[int]], king: list[int], expected: list[list[int]]
    ):
        result = run_queens_attack_the_king(Solution, queens, king)
        assert_queens_attack_the_king(result, expected)
