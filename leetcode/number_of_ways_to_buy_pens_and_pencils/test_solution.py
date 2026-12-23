import pytest

from leetcode_py import logged_test

from .helpers import assert_ways_to_buy_pens_pencils, run_ways_to_buy_pens_pencils
from .solution import Solution


class TestNumberOfWaysToBuyPensAndPencils:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "total, cost1, cost2, expected",
        [
            (20, 10, 5, 9),
            (5, 10, 10, 1),
            (1, 1, 1, 3),
            (1, 2, 1, 2),
            (1, 2, 3, 1),
            (10, 1, 1, 66),
            (10, 5, 5, 6),
            (10, 10, 10, 3),
            (7, 3, 2, 8),
            (100, 7, 13, 67),
            (99, 100, 1, 100),
            (250, 11, 4, 756),
            (1000, 37, 41, 355),
            (1000000, 1000000, 1000000, 3),
            (1000000, 1000000, 1, 1000002),
            (1000000, 1, 1, 500001500001),
            (1000000, 2, 3, 83333833334),
            (1, 1000000, 1000000, 1),
        ],
    )
    def test_ways_to_buy_pens_pencils(self, total: int, cost1: int, cost2: int, expected: int):
        result = run_ways_to_buy_pens_pencils(Solution, total, cost1, cost2)
        assert_ways_to_buy_pens_pencils(result, expected)
