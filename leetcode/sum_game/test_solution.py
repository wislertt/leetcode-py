import pytest

from leetcode_py import logged_test

from .helpers import assert_sum_game, run_sum_game
from .solution import Solution


class TestSumGame:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "num, expected",
        [
            ("5023", False),
            ("25??", True),
            ("?3295???", False),
            ("00", False),
            ("09", True),
            ("??", False),
            ("?0", True),
            ("9???", True),
            ("??90", False),
            ("??99", True),
            ("??81", False),
            ("??80", True),
            ("9?0?", True),
            ("????00", True),
            ("???009", True),
            ("????????", False),
            ("123321", False),
            ("?9????99", True),
        ],
    )
    def test_sum_game(self, num: str, expected: bool):
        result = run_sum_game(Solution, num)
        assert_sum_game(result, expected)

    @pytest.mark.parametrize(
        "num, expected",
        [
            pytest.param("?" * 100000, False, id="all-open"),
            pytest.param("9" * 100000, False, id="all-nines"),
            pytest.param("9" * 50000 + "0" * 50000, True, id="max-gap"),
            pytest.param("?" * 50000 + "9" * 25001 + "0" * 24999, True, id="open-left-off-by-one"),
            pytest.param("?" * 50000 + "9" * 50000, True, id="open-left-all-nines"),
            pytest.param("?" * 50000 + "45" * 25000, False, id="open-left-balanced"),
            pytest.param("?" * 99999 + "0", True, id="odd-open"),
        ],
    )
    def test_sum_game_near_limits(self, num: str, expected: bool):
        result = run_sum_game(Solution, num)
        assert_sum_game(result, expected)
