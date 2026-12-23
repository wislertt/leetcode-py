import pytest

from leetcode_py import logged_test

from .helpers import assert_watering_plants, run_watering_plants
from .solution import Solution


class TestWateringPlants:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "plants, capacity, expected",
        [
            ([2, 2, 3, 3], 5, 14),
            ([1, 1, 1, 4, 2, 3], 4, 30),
            ([7, 7, 7, 7, 7, 7, 7], 8, 49),
            ([1], 1, 1),
            ([1000000], 1000000000, 1),
            ([1, 1], 1, 4),
            ([1, 1], 2, 2),
            ([3, 2, 1], 6, 3),
            ([3, 2, 1], 5, 7),
            ([1, 2, 3, 4, 5], 5, 23),
            ([5, 4, 3, 2, 1], 5, 19),
            ([2, 4, 5, 1, 2], 6, 17),
            ([4, 4, 3, 7, 4, 9, 4, 1], 12, 36),
            ([9, 6, 1, 7, 3], 12, 13),
            ([3, 8, 5, 6, 8, 3], 11, 18),
            ([4, 7, 8, 3, 8, 6], 11, 28),
            ([8, 8, 3, 3, 7, 9, 8, 9], 15, 54),
        ],
    )
    def test_watering_plants(self, plants: list[int], capacity: int, expected: int):
        result = run_watering_plants(Solution, plants, capacity)
        assert_watering_plants(result, expected)

    @pytest.mark.parametrize(
        "plants, capacity, expected",
        [
            ([1000000] * 1000, 1000000, 1000000),
            ([1000000] * 1000, 1000000000, 1000),
            ([1] * 1000, 1, 1000000),
        ],
    )
    def test_watering_plants_near_limits(self, plants: list[int], capacity: int, expected: int):
        result = run_watering_plants(Solution, plants, capacity)
        assert_watering_plants(result, expected)
