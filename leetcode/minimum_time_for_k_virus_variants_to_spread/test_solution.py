import pytest

from leetcode_py import logged_test

from .helpers import assert_min_days_k_variants, run_min_days_k_variants
from .solution import Solution


class TestMinimumTimeForKVirusVariantsToSpread:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "points, k, expected",
        [
            ([[1, 1], [6, 1]], 2, 3),
            ([[3, 3], [1, 2], [9, 2]], 2, 2),
            ([[3, 3], [1, 2], [9, 2]], 3, 4),
            ([[5, 5], [5, 5]], 2, 0),
            ([[1, 1], [1, 2]], 2, 1),
            ([[1, 1], [2, 2]], 2, 1),
            ([[1, 1], [100, 100]], 2, 99),
            ([[1, 100], [100, 1]], 2, 99),
            ([[1, 1], [1, 100], [100, 1], [100, 100]], 4, 100),
            ([[1, 1], [1, 100], [100, 1], [100, 100]], 2, 50),
            ([[1, 1], [3, 1], [2, 2]], 3, 1),
            ([[7, 7], [7, 7], [90, 90], [90, 90], [90, 90]], 3, 0),
            ([[1, 1], [2, 1], [3, 1], [4, 1], [5, 1]], 5, 2),
            ([[6, 2], [8, 7], [2, 2], [9, 10]], 3, 6),
            ([[12, 2], [18, 19], [7, 4], [8, 18], [12, 18], [1, 12]], 3, 6),
            (
                [
                    [26, 5],
                    [28, 39],
                    [1, 44],
                    [2, 44],
                    [13, 18],
                    [48, 19],
                    [40, 22],
                    [2, 46],
                    [10, 37],
                ],
                4,
                9,
            ),
            (
                [
                    [87, 86],
                    [27, 48],
                    [76, 54],
                    [20, 68],
                    [39, 48],
                    [7, 35],
                    [10, 78],
                    [30, 82],
                    [11, 79],
                    [95, 37],
                    [98, 21],
                    [84, 90],
                    [100, 20],
                    [80, 77],
                    [27, 61],
                ],
                5,
                17,
            ),
        ],
    )
    def test_min_days_k_variants(self, points: list[list[int]], k: int, expected: int):
        result = run_min_days_k_variants(Solution, points, k)
        assert_min_days_k_variants(result, expected)

    @pytest.mark.parametrize(
        "points, k, expected",
        [
            ([[1, 1], [100, 100]] * 25, 50, 99),
            ([[1, 1], [100, 100]] * 25, 25, 0),
            ([[42, 17]] * 50, 50, 0),
            ([[i, i] for i in range(1, 51)], 50, 49),
            ([[i, 101 - i] for i in range(1, 100, 2)], 2, 2),
        ],
    )
    def test_min_days_k_variants_near_limits(self, points: list[list[int]], k: int, expected: int):
        result = run_min_days_k_variants(Solution, points, k)
        assert_min_days_k_variants(result, expected)
