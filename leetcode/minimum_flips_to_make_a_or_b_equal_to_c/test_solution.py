import pytest

from leetcode_py import logged_test

from .helpers import assert_min_flips, run_min_flips
from .solution import Solution


class TestMinimumFlipsToMakeAOrBEqualToC:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "a, b, c, expected",
        [
            (2, 6, 5, 3),
            (4, 2, 7, 1),
            (1, 2, 3, 0),
            (1, 1, 1, 0),
            (1, 1, 2, 3),
            (3, 3, 4, 5),
            (7, 7, 8, 7),
            (8, 8, 7, 5),
            (5, 5, 5, 0),
            (1000000000, 1000000000, 1000000000, 0),
            (1000000000, 1000000000, 1, 27),
            (1, 1, 1000000000, 15),
            (536870911, 536870912, 1, 29),
            (1000000000, 1, 1000000000, 1),
            (920133815, 779061455, 299551450, 19),
            (484491750, 582475720, 762668209, 21),
            (361495325, 571704833, 610063092, 20),
            (812636380, 950269296, 877303344, 19),
        ],
    )
    def test_min_flips(self, a: int, b: int, c: int, expected: int):
        result = run_min_flips(Solution, a, b, c)
        assert_min_flips(result, expected)
