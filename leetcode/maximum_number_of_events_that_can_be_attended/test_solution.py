import pytest

from leetcode_py import logged_test

from .helpers import assert_max_events, run_max_events
from .solution import Solution


class TestMaximumNumberOfEventsThatCanBeAttended:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "events, expected",
        [
            ([[1, 2], [2, 3], [3, 4]], 3),
            ([[1, 2], [2, 3], [3, 4], [1, 2]], 4),
            ([[1, 1]], 1),
            ([[100000, 100000]], 1),
            ([[1, 100000]], 1),
            ([[1, 1], [1, 1], [1, 1]], 1),
            ([[1, 2], [1, 2], [1, 2]], 2),
            ([[1, 4], [4, 4], [2, 2], [3, 4], [1, 1]], 4),
            ([[1, 5], [1, 5], [1, 5], [2, 3], [2, 3]], 5),
            ([[1, 10], [2, 2], [2, 2], [2, 2]], 2),
            ([[5, 6], [1, 2], [9, 9], [3, 3]], 4),
            ([[3, 3], [1, 3], [2, 3], [1, 1], [2, 2]], 3),
            ([[1, 3], [1, 3], [1, 3], [3, 4]], 4),
            ([[1, 2], [50000, 50000], [50000, 50000], [99999, 100000]], 3),
            ([[2, 5], [5, 8], [3, 3], [6, 6], [5, 5], [2, 2], [7, 8], [3, 4]], 7),
            ([[10, 11], [5, 7], [1, 1], [6, 9], [1, 4], [6, 7], [6, 8]], 7),
            (
                [
                    [2, 4],
                    [6, 7],
                    [1, 4],
                    [1, 1],
                    [10, 11],
                    [3, 4],
                    [3, 6],
                    [3, 5],
                    [9, 10],
                    [5, 8],
                    [8, 9],
                ],
                11,
            ),
            ([[4, 4], [8, 9], [2, 3], [4, 6], [7, 9], [3, 5], [10, 10], [6, 8], [5, 8]], 9),
        ],
    )
    def test_max_events(self, events: list[list[int]], expected: int):
        result = run_max_events(Solution, events)
        assert_max_events(result, expected)

    @pytest.mark.parametrize(
        "events, expected",
        [
            ([[1, 100000]] * 100000, 100000),
            ([[1, 1]] * 100000, 1),
            ([[i, i] for i in range(1, 100001)], 100000),
            ([[1, 50000]] * 100000, 50000),
            ([[i, 100000] for i in range(100000, 0, -1)], 100000),
        ],
    )
    def test_max_events_near_limits(self, events: list[list[int]], expected: int):
        result = run_max_events(Solution, events)
        assert_max_events(result, expected)
