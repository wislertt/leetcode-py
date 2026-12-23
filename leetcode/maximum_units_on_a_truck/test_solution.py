import pytest

from leetcode_py import logged_test

from .helpers import assert_maximum_units, run_maximum_units
from .solution import Solution


class TestMaximumUnitsOnATruck:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "box_types, truck_size, expected",
        [
            ([[1, 3], [2, 2], [3, 1]], 4, 8),
            ([[5, 10], [2, 5], [4, 7], [3, 9]], 10, 91),
            ([[1, 1]], 1, 1),
            ([[1, 1000]], 1000000, 1000),
            ([[1000, 1000]], 1, 1000),
            ([[3, 4]], 3, 12),
            ([[3, 4]], 2, 8),
            ([[2, 5], [3, 5], [4, 5]], 7, 35),
            ([[1, 1], [1, 2], [1, 3], [1, 4]], 2, 7),
            ([[4, 1], [3, 2], [2, 3], [1, 4]], 6, 16),
            ([[10, 1], [1, 10]], 5, 14),
            ([[2, 3], [2, 3], [1, 9]], 4, 18),
            ([[7, 20], [1, 17], [3, 18], [7, 18], [3, 17]], 12, 230),
            ([[8, 3], [5, 6], [5, 10], [2, 14], [1, 7], [6, 11], [2, 17], [9, 5]], 30, 260),
            (
                [
                    [1, 20],
                    [6, 12],
                    [5, 12],
                    [9, 3],
                    [4, 15],
                    [5, 3],
                    [3, 20],
                    [9, 3],
                    [3, 7],
                    [6, 5],
                    [1, 18],
                    [9, 6],
                ],
                25,
                323,
            ),
        ],
    )
    def test_maximum_units(self, box_types: list[list[int]], truck_size: int, expected: int):
        result = run_maximum_units(Solution, box_types, truck_size)
        assert_maximum_units(result, expected)

    @pytest.mark.parametrize(
        "box_types, truck_size, expected",
        [
            ([[1000, 1000]] * 1000, 10**6, 10**9),
            ([[1000, 1]] * 1000, 10**6, 10**6),
            ([[1000, u] for u in range(1, 1001)], 1000, 10**6),
            ([[1, u] for u in range(1, 1001)], 500, 375250),
        ],
    )
    def test_maximum_units_near_limits(
        self, box_types: list[list[int]], truck_size: int, expected: int
    ):
        result = run_maximum_units(Solution, box_types, truck_size)
        assert_maximum_units(result, expected)
