import pytest

from leetcode_py import logged_test

from .helpers import assert_die_simulator, run_die_simulator
from .solution import Solution


class TestDiceRollSimulation:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, roll_max, expected",
        [
            (2, [1, 1, 2, 2, 2, 3], 34),
            (2, [1, 1, 1, 1, 1, 1], 30),
            (3, [1, 1, 1, 2, 2, 3], 181),
            (1, [1, 1, 1, 1, 1, 1], 6),
            (1, [15, 15, 15, 15, 15, 15], 6),
            (2, [2, 2, 2, 2, 2, 2], 36),
            (3, [2, 2, 2, 2, 2, 2], 210),
            (4, [1, 2, 3, 4, 5, 6], 1188),
            (4, [6, 5, 4, 3, 2, 1], 1188),
            (5, [1, 1, 1, 1, 1, 15], 4341),
            (6, [3, 1, 2, 1, 3, 2], 34388),
            (15, [15, 15, 15, 15, 15, 15], 184981286),
            (16, [15, 15, 15, 15, 15, 15], 109887703),
            (20, [8, 5, 10, 8, 7, 2], 822005673),
            (100, [4, 9, 1, 15, 2, 7], 874126530),
            (1000, [1, 15, 1, 15, 1, 15], 280523945),
            (5000, [1, 1, 1, 1, 1, 1], 82766332),
            (5000, [1, 2, 3, 5, 8, 13], 35866021),
            (5000, [15, 15, 15, 15, 15, 15], 549903798),
        ],
    )
    def test_die_simulator(self, n: int, roll_max: list[int], expected: int):
        result = run_die_simulator(Solution, n, roll_max)
        assert_die_simulator(result, expected)
