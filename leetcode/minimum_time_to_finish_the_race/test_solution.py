import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_finish_time, run_minimum_finish_time
from .solution import Solution


class TestMinimumTimeToFinishTheRace:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "tires, change_time, num_laps, expected",
        [
            ([[2, 3], [3, 4]], 5, 4, 21),
            ([[1, 10], [2, 2], [3, 4]], 6, 5, 25),
            ([[1, 2]], 1, 1, 1),
            ([[100000, 100000]], 100000, 1, 100000),
            ([[5, 2]], 3, 6, 45),
            ([[1, 2]], 100000, 20, 102046),
            ([[3, 2], [3, 2], [3, 2]], 10, 7, 59),
            ([[1, 5], [2, 4], [3, 3], [4, 2]], 8, 9, 57),
            ([[10, 2], [1, 100000]], 2, 8, 22),
            ([[99, 7]], 1, 12, 1199),
            ([[17, 4], [20, 3], [4, 5], [13, 3]], 1, 10, 49),
            ([[15, 3], [9, 5], [12, 3], [1, 3], [12, 2], [13, 3]], 38, 15, 217),
            ([[17, 5], [14, 2], [11, 4], [15, 3], [8, 3]], 2, 23, 228),
            ([[6, 4], [8, 2], [12, 3], [8, 5]], 48, 7, 200),
            ([[9, 2], [11, 4], [20, 5]], 30, 8, 198),
            ([[16, 5], [15, 3], [15, 4]], 33, 26, 1176),
        ],
    )
    def test_minimum_finish_time(
        self, tires: list[list[int]], change_time: int, num_laps: int, expected: int
    ):
        result = run_minimum_finish_time(Solution, tires, change_time, num_laps)
        assert_minimum_finish_time(result, expected)

    @pytest.mark.parametrize(
        "tires, change_time, num_laps, expected",
        [
            ([[1, 2]] * 100000, 100000, 1000, 8214040),
            ([[100000, 100000]] * 100000, 100000, 1000, 199900000),
            ([[i, 2] for i in range(1, 100001)], 100000, 1000, 8214040),
            ([[100001 - i, max(2, i)] for i in range(1, 100001)], 1, 1000, 1999),
        ],
    )
    def test_minimum_finish_time_near_limits(
        self, tires: list[list[int]], change_time: int, num_laps: int, expected: int
    ):
        result = run_minimum_finish_time(Solution, tires, change_time, num_laps)
        assert_minimum_finish_time(result, expected)
