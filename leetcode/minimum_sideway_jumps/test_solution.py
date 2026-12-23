import pytest

from leetcode_py import logged_test

from .helpers import assert_min_side_jumps, run_min_side_jumps
from .solution import Solution


class TestMinimumSidewayJumps:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "obstacles, expected",
        [
            ([0, 1, 2, 3, 0], 2),
            ([0, 1, 1, 3, 3, 0], 0),
            ([0, 2, 1, 0, 3, 0], 2),
            ([0, 0], 0),
            ([0, 2, 0], 1),
            ([0, 1, 0], 0),
            ([0, 0, 0, 0, 0], 0),
            ([0, 2, 2, 2, 2, 0], 1),
            ([0, 2, 0, 1, 0, 3, 0], 2),
            ([0, 2, 3, 1, 2, 3, 1, 0], 5),
            ([0, 1, 3, 2, 1, 3, 2, 0], 4),
            ([0, 3, 0, 2, 0, 1, 0, 2, 0], 1),
            ([0, 1, 0, 3, 0, 0, 2, 0], 1),
            ([0, 0, 0, 1, 2, 1, 3, 1, 2, 1, 0], 3),
            ([0, 3, 2, 3, 0, 1, 1, 1, 2, 1, 2, 2, 2, 0], 2),
            ([0, 2, 2, 2, 1, 0, 2, 3, 1, 1, 3, 3, 3, 1, 2, 0, 2, 0], 4),
            ([0, 0, 3, 2, 2, 2, 0, 2, 1, 0, 3, 2, 2, 0, 2, 0, 0, 2, 3, 0, 1, 0], 4),
        ],
    )
    def test_min_side_jumps(self, obstacles: list[int], expected: int):
        result = run_min_side_jumps(Solution, obstacles)
        assert_min_side_jumps(result, expected)

    @pytest.mark.parametrize(
        "obstacles, expected",
        [
            ([0] * 500001, 0),
            ([0] + [2] * 499999 + [0], 1),
            ([0] + [1, 2, 3] * 166666 + [1, 0], 499998),
            ([0] + [3, 2, 1] * 166666 + [3, 0], 499998),
            ([0] + [2, 0, 3, 0, 1, 0] * 83333 + [0, 0], 125000),
        ],
    )
    def test_min_side_jumps_near_limits(self, obstacles: list[int], expected: int):
        result = run_min_side_jumps(Solution, obstacles)
        assert_min_side_jumps(result, expected)
