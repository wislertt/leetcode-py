import pytest

from leetcode_py import logged_test

from .helpers import assert_meet_requirement, run_meet_requirement
from .solution import Solution


class TestCountPositionsOnStreetWithRequiredBrightness:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, lights, requirement, expected",
        [
            (5, [[0, 1], [2, 1], [3, 2]], [0, 2, 1, 4, 1], 4),
            (1, [[0, 1]], [2], 0),
            (1, [[0, 0]], [1], 1),
            (1, [[0, 0]], [0], 1),
            (3, [[1, 0]], [0, 0, 0], 3),
            (3, [[0, 100000]], [1, 1, 1], 3),
            (4, [[3, 1]], [1, 1, 1, 1], 2),
            (4, [[0, 1]], [1, 1, 1, 1], 2),
            (3, [[1, 1], [1, 1], [1, 1]], [3, 4, 3], 2),
            (5, [[0, 0], [4, 0]], [1, 1, 1, 1, 1], 2),
            (6, [[1, 1], [4, 1]], [1, 1, 1, 1, 1, 1], 6),
            (5, [[2, 2], [2, 1], [2, 0]], [1, 2, 3, 2, 1], 5),
            (4, [[2, 0], [2, 1]], [3, 2, 3, 0], 1),
            (8, [[3, 2], [5, 3], [5, 0], [1, 2], [2, 2]], [2, 1, 0, 1, 0, 2, 0, 2], 7),
            (4, [[2, 0], [1, 0], [3, 3], [0, 1]], [2, 2, 2, 2], 3),
            (5, [[0, 1], [0, 1]], [1, 1, 3, 2, 3], 2),
        ],
    )
    def test_meet_requirement(
        self, n: int, lights: list[list[int]], requirement: list[int], expected: int
    ):
        result = run_meet_requirement(Solution, n, lights, requirement)
        assert_meet_requirement(result, expected)

    @pytest.mark.parametrize(
        "n, lights, requirement, expected",
        [
            (100000, [[0, 100000]] * 100000, [100000] * 100000, 100000),
            (100000, [[99999, 0]] * 100000, [1] * 100000, 1),
            (100000, [[i, 0] for i in range(100000)], [1] * 100000, 100000),
            (100000, [[50000, 100000]], [0, *[2] * 99999], 1),
        ],
    )
    def test_meet_requirement_near_limits(
        self, n: int, lights: list[list[int]], requirement: list[int], expected: int
    ):
        result = run_meet_requirement(Solution, n, lights, requirement)
        assert_meet_requirement(result, expected)
