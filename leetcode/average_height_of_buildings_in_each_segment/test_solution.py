import pytest

from leetcode_py import logged_test

from .helpers import assert_average_height_of_buildings, run_average_height_of_buildings
from .solution import Solution


class TestAverageHeightOfBuildingsInEachSegment:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "buildings, expected",
        [
            ([[1, 4, 2], [3, 9, 4]], [[1, 3, 2], [3, 4, 3], [4, 9, 4]]),
            ([[1, 3, 2], [2, 5, 3], [2, 8, 3]], [[1, 3, 2], [3, 8, 3]]),
            ([[1, 2, 1], [5, 6, 1]], [[1, 2, 1], [5, 6, 1]]),
            ([[0, 1, 1]], [[0, 1, 1]]),
            ([[0, 100000000, 100000]], [[0, 100000000, 100000]]),
            ([[1, 3, 5], [3, 6, 5]], [[1, 6, 5]]),
            ([[1, 3, 5], [3, 6, 6]], [[1, 3, 5], [3, 6, 6]]),
            ([[2, 7, 4], [2, 7, 4], [2, 7, 4]], [[2, 7, 4]]),
            ([[2, 7, 1], [2, 7, 2]], [[2, 7, 1]]),
            (
                [[0, 10, 1], [2, 4, 9], [6, 8, 9]],
                [[0, 2, 1], [2, 4, 5], [4, 6, 1], [6, 8, 5], [8, 10, 1]],
            ),
            ([[0, 10, 5], [3, 7, 5]], [[0, 10, 5]]),
            ([[10, 20, 7], [1, 5, 3]], [[1, 5, 3], [10, 20, 7]]),
            ([[0, 5, 2], [1, 4, 3], [2, 3, 4]], [[0, 2, 2], [2, 3, 3], [3, 5, 2]]),
            (
                [[99999999, 100000000, 100000], [0, 1, 1]],
                [[0, 1, 1], [99999999, 100000000, 100000]],
            ),
            ([[1, 12, 6], [0, 3, 6], [1, 12, 5], [6, 8, 6], [9, 11, 6]], [[0, 1, 6], [1, 12, 5]]),
            (
                [[0, 10, 6], [8, 9, 3], [0, 10, 6], [8, 12, 4]],
                [[0, 8, 6], [8, 9, 4], [9, 10, 5], [10, 12, 4]],
            ),
            ([[6, 11, 6], [4, 5, 2], [2, 4, 4]], [[2, 4, 4], [4, 5, 2], [6, 11, 6]]),
            (
                [[1, 12, 4], [6, 7, 2], [1, 4, 6], [5, 8, 3], [9, 10, 4]],
                [[1, 4, 5], [4, 5, 4], [5, 8, 3], [8, 12, 4]],
            ),
            ([[0, 11, 1], [8, 9, 6], [2, 10, 1], [8, 12, 1]], [[0, 8, 1], [8, 9, 2], [9, 12, 1]]),
            (
                [[4, 9, 5], [2, 10, 6], [6, 11, 1]],
                [[2, 4, 6], [4, 6, 5], [6, 9, 4], [9, 10, 3], [10, 11, 1]],
            ),
        ],
    )
    def test_average_height_of_buildings(
        self, buildings: list[list[int]], expected: list[list[int]]
    ):
        result = run_average_height_of_buildings(Solution, buildings)
        assert_average_height_of_buildings(result, expected)

    @pytest.mark.parametrize(
        "buildings, expected",
        [
            ([[i, i + 1, 7] for i in range(100000)], [[0, 100000, 7]]),
            (
                [[i, i + 1, 1 + i % 2] for i in range(100000)],
                [[i, i + 1, 1 + i % 2] for i in range(100000)],
            ),
            ([[0, 100000000, 100000]] * 100000, [[0, 100000000, 100000]]),
            ([[i, 200000 - i, 3] for i in range(100000)], [[0, 200000, 3]]),
        ],
    )
    def test_average_height_of_buildings_near_limits(
        self, buildings: list[list[int]], expected: list[list[int]]
    ):
        result = run_average_height_of_buildings(Solution, buildings)
        assert_average_height_of_buildings(result, expected)
