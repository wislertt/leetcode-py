import pytest

from leetcode_py import logged_test

from .helpers import assert_find_the_distance_value, run_find_the_distance_value
from .solution import Solution


class TestFindTheDistanceValueBetweenTwoArrays:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr1, arr2, d, expected",
        [
            ([4, 5, 8], [10, 9, 1, 8], 2, 2),
            ([1, 4, 2, 3], [-4, -3, 6, 10, 20, 30], 3, 2),
            ([2, 1, 100, 3], [-5, -2, 10, -3, 7], 6, 1),
            ([0], [0], 0, 0),
            ([1], [0], 0, 1),
            ([-1000], [1000], 100, 1),
            ([1000, -1000], [-1000, 1000], 100, 0),
            ([10], [15], 5, 0),
            ([10], [15], 4, 1),
            ([10], [5], 5, 0),
            ([7, 7, 7], [1, 1], 5, 3),
            ([7, 7, 7], [2, 2], 5, 0),
            ([1, 2, 3, 4, 5], [6, 7, 8], 2, 3),
            ([9, 8, 7], [-9, -8, -7], 13, 3),
            ([-30, -17, -20, 6], [12, 1, -8, 21, -26], 2, 4),
            ([-16, 7, -26, -15, -2, 0, 21, 20], [26, -20, -20], 3, 8),
            ([-23, 29, -12, 27], [6, 29], 7, 2),
            ([13, 2, -26, -25, -4, -2], [28, -5, 22, -15], 7, 3),
        ],
    )
    def test_find_the_distance_value(self, arr1: list[int], arr2: list[int], d: int, expected: int):
        result = run_find_the_distance_value(Solution, arr1, arr2, d)
        assert_find_the_distance_value(result, expected)

    @pytest.mark.parametrize(
        "arr1, arr2, d, expected",
        [
            ([1000] * 500, [-1000] * 500, 100, 500),
            ([0] * 500, [100] * 500, 100, 0),
            (list(range(-1000, 0, 2)), list(range(1, 1000, 2)), 100, 451),
        ],
    )
    def test_find_the_distance_value_near_limits(
        self, arr1: list[int], arr2: list[int], d: int, expected: int
    ):
        result = run_find_the_distance_value(Solution, arr1, arr2, d)
        assert_find_the_distance_value(result, expected)
