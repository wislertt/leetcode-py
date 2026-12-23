import pytest

from leetcode_py import logged_test

from .helpers import assert_first_day_been_in_all_rooms, run_first_day_been_in_all_rooms
from .solution import Solution


class TestFirstDayWhereYouHaveBeenInAllTheRooms:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "next_visit, expected",
        [
            ([0, 0], 2),
            ([0, 0, 2], 6),
            ([0, 1, 2, 0], 6),
            ([0, 1], 2),
            ([0, 0, 0], 6),
            ([0, 1, 2, 3, 4], 8),
            ([0, 0, 0, 0, 0, 0], 62),
            ([0, 0, 1, 2], 12),
            ([0, 1, 0, 1, 0], 20),
            ([0, 0, 2, 1, 3, 2], 26),
            ([0, 1, 1, 3, 0, 5, 4], 24),
            ([0, 0, 0, 3, 3, 3, 6, 2], 30),
            ([0, 1, 2, 2, 1, 0, 3, 7, 4, 9], 156),
            ([0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5], 2274),
        ],
    )
    def test_first_day_been_in_all_rooms(self, next_visit: list[int], expected: int):
        result = run_first_day_been_in_all_rooms(Solution, next_visit)
        assert_first_day_been_in_all_rooms(result, expected)

    @pytest.mark.parametrize(
        "next_visit, expected",
        [
            ([0] * 100000, 607723518),
            (list(range(100000)), 199998),
            ([0] * 50000 + list(range(50000, 100000)), 36430898),
        ],
    )
    def test_first_day_been_in_all_rooms_near_limits(self, next_visit: list[int], expected: int):
        result = run_first_day_been_in_all_rooms(Solution, next_visit)
        assert_first_day_been_in_all_rooms(result, expected)
