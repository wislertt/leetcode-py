import pytest

from leetcode_py import logged_test

from .helpers import assert_min_moves, run_min_moves
from .solution import Solution


class TestMinimumMovesToReachTargetScore:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "target, max_doubles, expected",
        [
            (5, 0, 4),
            (19, 2, 7),
            (10, 4, 4),
            (1, 0, 0),
            (1, 100, 0),
            (2, 1, 1),
            (3, 1, 2),
            (16, 4, 4),
            (16, 2, 5),
            (31, 100, 8),
            (100, 1, 50),
            (1024, 100, 10),
            (1000000000, 0, 999999999),
            (1000000000, 1, 500000000),
            (1000000000, 100, 41),
            (999999999, 5, 31250008),
            (536870912, 29, 29),
        ],
    )
    def test_min_moves(self, target: int, max_doubles: int, expected: int):
        result = run_min_moves(Solution, target, max_doubles)
        assert_min_moves(result, expected)
