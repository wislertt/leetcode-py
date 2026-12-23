import pytest

from leetcode_py import logged_test

from .helpers import assert_distance_between_bus_stops, run_distance_between_bus_stops
from .solution import Solution


class TestDistanceBetweenBusStops:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "distance, start, destination, expected",
        [
            ([1, 2, 3, 4], 0, 1, 1),
            ([1, 2, 3, 4], 0, 2, 3),
            ([1, 2, 3, 4], 0, 3, 4),
            ([5], 0, 0, 0),
            ([3, 8], 0, 1, 3),
            ([3, 8], 1, 0, 3),
            ([1, 2, 3, 4], 3, 0, 4),
            ([1, 2, 3, 4], 2, 2, 0),
            ([0, 0, 0], 0, 2, 0),
            ([5, 5, 5, 5], 3, 1, 10),
            ([7, 10, 1, 12, 11, 14, 5, 0], 7, 2, 17),
            ([10000, 0, 10000, 1], 2, 0, 10000),
            ([32, 10, 16, 2, 2, 17], 3, 4, 2),
            ([5, 16, 47, 47, 46, 28, 0, 16, 14], 6, 6, 0),
            ([45, 28, 4, 30, 10, 27, 42, 37, 43, 38, 50, 37], 4, 10, 194),
        ],
    )
    def test_distance_between_bus_stops(
        self, distance: list[int], start: int, destination: int, expected: int
    ):
        result = run_distance_between_bus_stops(Solution, distance, start, destination)
        assert_distance_between_bus_stops(result, expected)

    @pytest.mark.parametrize(
        "distance, start, destination, expected",
        [
            ([10000] * 10000, 0, 5000, 50000000),
            ([10000] * 10000, 9999, 0, 10000),
            (list(range(10000)), 9999, 5000, 12507499),
        ],
    )
    def test_distance_between_bus_stops_near_limits(
        self, distance: list[int], start: int, destination: int, expected: int
    ):
        result = run_distance_between_bus_stops(Solution, distance, start, destination)
        assert_distance_between_bus_stops(result, expected)
