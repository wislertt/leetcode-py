import pytest

from leetcode_py import logged_test

from .helpers import assert_number_of_clean_rooms, run_number_of_clean_rooms
from .solution import Solution


class TestNumberOfSpacesCleaningRobotCleaned:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "room, expected",
        [
            ([[0, 0, 0], [1, 1, 0], [0, 0, 0]], 7),
            ([[0, 1, 0], [1, 0, 0], [0, 0, 0]], 1),
            ([[0, 0, 0], [0, 0, 0], [0, 0, 0]], 8),
            ([[0]], 1),
            ([[0, 0, 0, 0, 0]], 5),
            ([[0], [0], [0], [0]], 4),
            ([[0, 0, 1, 0, 0]], 2),
            ([[0], [1], [0]], 1),
            ([[0, 0], [0, 0]], 4),
            ([[0, 1], [0, 0]], 2),
            ([[0, 0, 1, 1], [0, 0, 0, 0], [0, 1, 0, 0]], 4),
            ([[0, 0, 1, 0], [0, 0, 1, 1], [0, 0, 0, 1], [0, 0, 0, 0]], 8),
            (
                [
                    [0, 0, 0, 0, 1],
                    [0, 0, 0, 0, 0],
                    [1, 0, 0, 0, 0],
                    [1, 0, 0, 1, 1],
                    [1, 0, 1, 0, 0],
                ],
                9,
            ),
            (
                [
                    [0, 0, 0, 0, 0],
                    [0, 0, 1, 0, 0],
                    [1, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0],
                    [0, 0, 0, 0, 0],
                ],
                19,
            ),
        ],
    )
    def test_number_of_clean_rooms(self, room: list[list[int]], expected: int):
        result = run_number_of_clean_rooms(Solution, room)
        assert_number_of_clean_rooms(result, expected)

    @pytest.mark.parametrize(
        "room, expected",
        [
            ([[0] * 300 for _ in range(300)], 1196),
            ([[0] * 300], 300),
            ([[0] for _ in range(300)], 300),
            ([[0] * 300] + [[1] * 300 for _ in range(299)], 300),
            ([[0] + [1] * 299 for _ in range(300)], 300),
            ([[int(r % 2 == 1 and c % 2 == 1) for c in range(300)] for r in range(300)], 300),
        ],
    )
    def test_number_of_clean_rooms_near_limits(self, room: list[list[int]], expected: int):
        result = run_number_of_clean_rooms(Solution, room)
        assert_number_of_clean_rooms(result, expected)
