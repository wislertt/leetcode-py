import pytest

from leetcode_py import logged_test

from .helpers import assert_ways_to_build_rooms, run_ways_to_build_rooms
from .solution import Solution


class TestCountWaysToBuildRoomsInAnAntColony:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "prev_room, expected",
        [
            ([-1, 0, 1], 1),
            ([-1, 0, 0, 1, 2], 6),
            ([-1, 0], 1),
            ([-1, 0, 0], 2),
            ([-1, 2, 0], 1),
            ([-1, 0, 0, 0, 0], 24),
            ([-1, 0, 1, 2, 3, 4], 1),
            ([-1, 0, 0, 1, 1, 2, 2], 80),
            ([-1, 3, 3, 0], 2),
            ([-1, 0, 0, 0, 1, 2, 3], 90),
            ([-1, 0, 5, 0, 5, 0], 40),
            ([-1, 0, 7, 1, 2, 2, 7, 0], 168),
            ([-1, 6, 7, 0, 8, 0, 7, 0, 2], 560),
            ([-1, 0, 9, 7, 7, 9, 1, 0, 9, 0, 3], 56700),
            ([-1, 5, 5, 0, 0, 0, 3, 9, 9, 0, 4, 3, 6], 3326400),
        ],
    )
    def test_ways_to_build_rooms(self, prev_room: list[int], expected: int):
        result = run_ways_to_build_rooms(Solution, prev_room)
        assert_ways_to_build_rooms(result, expected)

    @pytest.mark.parametrize(
        "prev_room, expected",
        [
            ([-1, *range(99999)], 1),
            ([-1] + [0] * 99999, 867184586),
            ([-1, 0, 0, *range(1, 99997)], 271511025),
        ],
    )
    def test_ways_to_build_rooms_near_limits(self, prev_room: list[int], expected: int):
        result = run_ways_to_build_rooms(Solution, prev_room)
        assert_ways_to_build_rooms(result, expected)
