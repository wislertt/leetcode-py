import pytest

from leetcode_py import logged_test

from .helpers import assert_ways_to_distribute, run_ways_to_distribute
from .solution import Solution


class TestCountWaysToDistributeCandies:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, k, expected",
        [
            (3, 2, 3),
            (4, 2, 7),
            (20, 5, 206085257),
            (1, 1, 1),
            (2, 1, 1),
            (2, 2, 1),
            (5, 3, 25),
            (6, 3, 90),
            (10, 4, 34105),
            (10, 9, 45),
            (15, 1, 1),
            (30, 15, 550161723),
            (100, 50, 260006047),
            (1000, 1, 1),
            (1000, 2, 344211604),
            (1000, 500, 596728287),
            (1000, 999, 499500),
            (1000, 1000, 1),
        ],
    )
    def test_ways_to_distribute(self, n: int, k: int, expected: int):
        result = run_ways_to_distribute(Solution, n, k)
        assert_ways_to_distribute(result, expected)
