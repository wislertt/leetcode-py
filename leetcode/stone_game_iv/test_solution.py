import pytest

from leetcode_py import logged_test

from .helpers import assert_winner_square_game, run_winner_square_game
from .solution import Solution


class TestStoneGameIV:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (1, True),
            (2, False),
            (4, True),
            (3, True),
            (5, False),
            (7, False),
            (8, True),
            (10, False),
            (12, False),
            (15, False),
            (17, False),
            (18, True),
            (20, False),
            (34, False),
            (100, True),
            (9999, True),
            (10000, True),
            (99999, True),
            (100000, True),
        ],
    )
    def test_winner_square_game(self, n: int, expected: bool):
        result = run_winner_square_game(Solution, n)
        assert_winner_square_game(result, expected)
