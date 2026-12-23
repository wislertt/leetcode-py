import pytest

from leetcode_py import logged_test

from .helpers import assert_max_taxi_earnings, run_max_taxi_earnings
from .solution import Solution


class TestMaximumEarningsFromTaxi:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, rides, expected",
        [
            (5, [[2, 5, 4], [1, 5, 1]], 7),
            (20, [[1, 6, 1], [3, 10, 2], [10, 12, 3], [11, 12, 2], [12, 15, 2], [13, 18, 1]], 20),
            (2, [[1, 2, 1]], 2),
            (2, [[1, 2, 100000]], 100001),
            (5, [[1, 3, 2], [3, 5, 2]], 8),
            (5, [[1, 3, 2], [2, 5, 2]], 5),
            (4, [[1, 4, 3], [1, 4, 3], [1, 4, 3]], 6),
            (10, [[1, 10, 1], [1, 4, 5], [4, 7, 5], [7, 10, 5]], 24),
            (10, [[1, 10, 100], [1, 4, 5], [4, 7, 5], [7, 10, 5]], 109),
            (10, [[7, 9, 1], [4, 6, 1], [1, 3, 1]], 9),
            (100000, [[1, 100000, 100000]], 199999),
            (6, [[2, 5, 7], [1, 6, 7], [3, 4, 3], [3, 4, 4]], 12),
            (
                10,
                [[4, 9, 6], [9, 10, 3], [3, 5, 7], [3, 9, 10], [9, 10, 3], [5, 7, 7], [1, 5, 10]],
                27,
            ),
            (
                15,
                [
                    [5, 13, 1],
                    [5, 14, 7],
                    [1, 10, 3],
                    [6, 13, 2],
                    [7, 9, 2],
                    [1, 8, 6],
                    [9, 13, 5],
                    [1, 11, 3],
                    [2, 6, 7],
                ],
                24,
            ),
            (
                30,
                [
                    [2, 14, 1],
                    [3, 28, 4],
                    [10, 29, 1],
                    [10, 22, 1],
                    [10, 26, 8],
                    [2, 28, 6],
                    [7, 13, 8],
                    [19, 27, 4],
                    [2, 10, 3],
                    [1, 12, 2],
                ],
                35,
            ),
        ],
    )
    def test_max_taxi_earnings(self, n: int, rides: list[list[int]], expected: int):
        result = run_max_taxi_earnings(Solution, n, rides)
        assert_max_taxi_earnings(result, expected)

    @pytest.mark.parametrize(
        "n, rides, expected",
        [
            (100000, [[i, i + 1, 100000] for i in range(1, 30001)], 3000030000),
            (100000, [[1, 100000, i] for i in range(1, 30001)], 129999),
            (30001, [[i, 30001, 1] for i in range(1, 30001)], 30001),
        ],
    )
    def test_max_taxi_earnings_near_limits(self, n: int, rides: list[list[int]], expected: int):
        result = run_max_taxi_earnings(Solution, n, rides)
        assert_max_taxi_earnings(result, expected)
