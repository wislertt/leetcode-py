import pytest

from leetcode_py import logged_test

from .helpers import assert_find_game_winner, run_find_game_winner
from .solution import Solution


class TestSubtreeRemovalGameWithFibonacciTree:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (3, True),
            (1, False),
            (2, True),
            (4, True),
            (5, True),
            (6, True),
            (7, False),
            (8, True),
            (12, True),
            (13, False),
            (14, True),
            (19, False),
            (25, False),
            (31, False),
            (50, True),
            (97, False),
            (99, True),
            (100, True),
        ],
    )
    def test_find_game_winner(self, n: int, expected: bool):
        result = run_find_game_winner(Solution, n)
        assert_find_game_winner(result, expected)
