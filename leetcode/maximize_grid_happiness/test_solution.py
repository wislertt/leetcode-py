import pytest

from leetcode_py import logged_test

from .helpers import assert_get_max_grid_happiness, run_get_max_grid_happiness
from .solution import Solution


class TestMaximizeGridHappiness:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "m, n, introverts_count, extroverts_count, expected",
        [
            (2, 3, 1, 2, 240),
            (3, 1, 2, 1, 260),
            (2, 2, 4, 0, 240),
            (1, 1, 0, 0, 0),
            (1, 1, 1, 1, 120),
            (1, 1, 0, 1, 40),
            (1, 2, 0, 2, 120),
            (1, 5, 3, 0, 360),
            (2, 2, 0, 4, 320),
            (3, 3, 2, 2, 360),
            (3, 4, 3, 3, 560),
            (4, 3, 6, 6, 960),
            (2, 5, 4, 2, 590),
            (4, 4, 6, 0, 720),
            (5, 5, 0, 6, 520),
            (5, 5, 6, 0, 720),
            (5, 5, 6, 6, 1240),
            (5, 4, 5, 6, 1120),
            (1, 5, 5, 5, 420),
        ],
    )
    def test_get_max_grid_happiness(
        self, m: int, n: int, introverts_count: int, extroverts_count: int, expected: int
    ):
        result = run_get_max_grid_happiness(Solution, m, n, introverts_count, extroverts_count)
        assert_get_max_grid_happiness(result, expected)
