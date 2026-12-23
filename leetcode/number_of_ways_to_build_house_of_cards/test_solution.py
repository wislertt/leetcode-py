import pytest

from leetcode_py import logged_test

from .helpers import assert_house_of_cards, run_house_of_cards
from .solution import Solution


class TestNumberOfWaysToBuildHouseOfCards:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (16, 2),
            (2, 1),
            (4, 0),
            (1, 0),
            (3, 0),
            (5, 1),
            (7, 1),
            (8, 1),
            (10, 1),
            (13, 2),
            (15, 1),
            (23, 1),
            (40, 7),
            (100, 209),
            (250, 43794),
            (499, 24423102),
            (500, 25008984),
        ],
    )
    def test_house_of_cards(self, n: int, expected: int):
        result = run_house_of_cards(Solution, n)
        assert_house_of_cards(result, expected)
