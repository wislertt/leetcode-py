import pytest

from leetcode_py import logged_test

from .helpers import assert_divisor_game, run_divisor_game
from .solution import Solution


class TestDivisorGame:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (2, True),
            (3, False),
            (1, False),
            (4, True),
            (5, False),
            (6, True),
            (7, False),
            (8, True),
            (9, False),
            (15, False),
            (16, True),
            (25, False),
            (36, True),
            (97, False),
            (128, True),
            (315, False),
            (500, True),
            (729, False),
            (997, False),
            (998, True),
            (999, False),
            (1000, True),
        ],
    )
    def test_divisor_game(self, n: int, expected: bool):
        result = run_divisor_game(Solution, n)
        assert_divisor_game(result, expected)
