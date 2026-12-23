import pytest

from leetcode_py import logged_test

from .helpers import assert_max_value, run_max_value
from .solution import Solution


class TestMaximumNumberOfEventsThatCanBeAttendedII:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "events, k, expected",
        [
            ([[1, 2, 4], [3, 4, 3], [2, 3, 1]], 2, 7),
            ([[1, 2, 4], [3, 4, 3], [2, 3, 10]], 2, 10),
            ([[1, 1, 1], [2, 2, 2], [3, 3, 3], [4, 4, 4]], 3, 9),
            ([[1, 1, 1]], 1, 1),
            ([[1, 1000000000, 1000000]], 1, 1000000),
            ([[1, 3, 5], [3, 5, 5]], 2, 5),
            ([[1, 3, 5], [4, 5, 5]], 2, 10),
            ([[1, 5, 3], [1, 5, 3], [1, 5, 3]], 3, 3),
            ([[1, 10, 10], [1, 2, 6], [3, 4, 6]], 2, 12),
            ([[1, 10, 10], [1, 2, 6], [3, 4, 6]], 1, 10),
            ([[5, 6, 2], [1, 2, 2], [3, 4, 2], [7, 8, 2]], 4, 8),
            ([[1, 4, 7], [2, 3, 4], [4, 6, 4], [5, 8, 6], [7, 9, 3]], 2, 13),
            ([[1, 3, 27], [7, 8, 13], [6, 8, 11], [6, 8, 20], [3, 6, 24]], 3, 47),
            (
                [
                    [20, 22, 3],
                    [6, 9, 20],
                    [2, 7, 9],
                    [13, 16, 21],
                    [13, 18, 8],
                    [10, 11, 12],
                    [16, 18, 8],
                ],
                4,
                56,
            ),
            (
                [
                    [6, 8, 28],
                    [17, 21, 16],
                    [10, 13, 13],
                    [19, 23, 30],
                    [8, 8, 8],
                    [15, 18, 9],
                    [7, 8, 24],
                    [12, 15, 20],
                    [14, 15, 18],
                ],
                4,
                89,
            ),
            (
                [
                    [12, 16, 20],
                    [1, 3, 20],
                    [5, 6, 28],
                    [8, 13, 23],
                    [8, 8, 21],
                    [10, 15, 16],
                    [18, 20, 9],
                    [16, 17, 2],
                    [8, 13, 12],
                    [16, 16, 8],
                ],
                4,
                89,
            ),
        ],
    )
    def test_max_value(self, events: list[list[int]], k: int, expected: int):
        result = run_max_value(Solution, events, k)
        assert_max_value(result, expected)

    @pytest.mark.parametrize(
        "events, k, expected",
        [
            pytest.param(
                *([[i, i, 10**6] for i in range(1, 1001)], 1000, 10**9), id="all-disjoint-k-1000"
            ),
            pytest.param(
                *([[1, 10**9, i] for i in range(1, 1001)], 1000, 1000), id="all-overlapping-k-1000"
            ),
            pytest.param(
                *([[i, i, i] for i in range(1, 100001)], 10, 999955), id="many-events-k-10"
            ),
        ],
    )
    def test_max_value_near_limits(self, events: list[list[int]], k: int, expected: int):
        result = run_max_value(Solution, events, k)
        assert_max_value(result, expected)
