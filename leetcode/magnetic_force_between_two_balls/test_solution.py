import pytest

from leetcode_py import logged_test

from .helpers import assert_max_distance, run_max_distance
from .solution import Solution


class TestMagneticForceBetweenTwoBalls:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "position, m, expected",
        [
            ([1, 2, 3, 4, 7], 3, 3),
            ([5, 4, 3, 2, 1, 1000000000], 2, 999999999),
            ([1, 2], 2, 1),
            ([1, 1000000000], 2, 999999999),
            ([79, 74, 57, 22], 4, 5),
            ([1, 2, 3, 4, 5], 5, 1),
            ([10, 20, 30, 40, 50], 3, 20),
            ([50, 10, 40, 20, 30], 2, 40),
            ([1, 2, 8, 4, 9], 3, 3),
            ([1, 100, 101, 102, 200], 3, 99),
            ([1, 2, 3, 1000000000], 3, 2),
            ([44, 103, 1, 67, 176, 146], 3, 73),
            ([47, 63, 100, 32, 9, 179, 91, 142], 3, 82),
            ([82, 183, 118, 30, 24, 2, 64, 178, 199, 101], 3, 98),
            ([85, 59, 140, 16, 13, 150, 182, 44, 126, 48, 197, 22], 9, 10),
        ],
    )
    def test_max_distance(self, position: list[int], m: int, expected: int):
        result = run_max_distance(Solution, position, m)
        assert_max_distance(result, expected)

    @pytest.mark.parametrize(
        "position, m, expected",
        [
            (list(range(1, 100001)), 2, 99999),
            (list(range(100000, 0, -1)), 100000, 1),
            (list(range(1, 100001)), 4, 33333),
            ([i * 10000 for i in range(1, 100001)], 1000, 1000000),
        ],
    )
    def test_max_distance_near_limits(self, position: list[int], m: int, expected: int):
        result = run_max_distance(Solution, position, m)
        assert_max_distance(result, expected)
