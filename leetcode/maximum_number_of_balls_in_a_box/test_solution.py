import pytest

from leetcode_py import logged_test

from .helpers import assert_count_balls, run_count_balls
from .solution import Solution


class TestMaximumNumberOfBallsInABox:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "low_limit, high_limit, expected",
        [
            (1, 10, 2),
            (5, 15, 2),
            (19, 28, 2),
            (1, 1, 1),
            (100000, 100000, 1),
            (1, 100000, 6000),
            (99999, 100000, 1),
            (9, 10, 1),
            (10, 10, 1),
            (1, 9, 1),
            (11, 104, 9),
            (500, 1499, 80),
            (99000, 100000, 75),
            (27, 4321, 325),
            (1, 1000, 75),
        ],
    )
    def test_count_balls(self, low_limit: int, high_limit: int, expected: int):
        result = run_count_balls(Solution, low_limit, high_limit)
        assert_count_balls(result, expected)
