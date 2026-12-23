import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_moves, run_minimum_moves
from .solution import Solution


class TestMinimumMovesToConvertString:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("XXX", 1),
            ("XXOX", 2),
            ("OOOO", 0),
            ("OOO", 0),
            ("XOO", 1),
            ("OXO", 1),
            ("OOX", 1),
            ("XOX", 1),
            ("XXXX", 2),
            ("XOOX", 2),
            ("OXXXO", 1),
            ("XXXXXX", 2),
            ("XXXXXXX", 3),
            ("XOOXOOX", 3),
            ("OOXOOOXXOXOO", 3),
            ("OOXXXOXXXO", 2),
            ("XOOOXXOXXXXO", 4),
            ("XXXXXXOXO", 3),
            ("OOXXOOXXO", 2),
        ],
    )
    def test_minimum_moves(self, s: str, expected: int):
        result = run_minimum_moves(Solution, s)
        assert_minimum_moves(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            ("X" * 1000, 334),
            ("O" * 1000, 0),
            ("XOO" * 333 + "X", 334),
            ("XO" * 500, 250),
            ("O" * 998 + "XX", 1),
        ],
    )
    def test_minimum_moves_near_limits(self, s: str, expected: int):
        result = run_minimum_moves(Solution, s)
        assert_minimum_moves(result, expected)
