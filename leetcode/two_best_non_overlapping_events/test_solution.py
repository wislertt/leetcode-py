import pytest

from leetcode_py import logged_test

from .helpers import assert_max_two_events, run_max_two_events
from .solution import Solution


class TestTwoBestNonOverlappingEvents:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "events, expected",
        [
            ([[1, 3, 2], [4, 5, 2], [2, 4, 3]], 4),
            ([[1, 3, 2], [4, 5, 2], [1, 5, 5]], 5),
            ([[1, 5, 3], [1, 5, 1], [6, 6, 5]], 8),
            ([[1, 1, 1], [1, 1, 1]], 1),
            ([[1, 1, 1], [2, 2, 1]], 2),
            ([[1, 2, 4], [2, 3, 5]], 5),
            ([[1, 2, 4], [3, 4, 5]], 9),
            ([[5, 6, 7], [1, 2, 3]], 10),
            ([[1, 10, 100], [2, 3, 40], [4, 5, 50]], 100),
            ([[1, 1000000000, 1000000], [1, 1000000000, 1000000]], 1000000),
            ([[1, 1, 1000000], [1000000000, 1000000000, 1000000]], 2000000),
            ([[1, 2, 1], [3, 4, 2], [5, 6, 3], [7, 8, 4]], 7),
            ([[10, 20, 8], [1, 9, 2], [21, 30, 3], [5, 15, 9]], 12),
            ([[7, 15, 8], [12, 16, 36], [24, 27, 14], [12, 14, 34], [8, 13, 2], [17, 19, 1]], 50),
            (
                [
                    [24, 30, 20],
                    [22, 30, 12],
                    [5, 12, 47],
                    [26, 26, 28],
                    [2, 10, 9],
                    [16, 18, 4],
                    [25, 27, 36],
                    [4, 10, 6],
                ],
                83,
            ),
            (
                [
                    [24, 30, 50],
                    [10, 14, 50],
                    [10, 14, 12],
                    [30, 37, 22],
                    [27, 28, 39],
                    [30, 32, 19],
                    [26, 34, 4],
                    [30, 36, 34],
                    [4, 4, 11],
                    [15, 22, 6],
                ],
                100,
            ),
        ],
    )
    def test_max_two_events(self, events: list[list[int]], expected: int):
        result = run_max_two_events(Solution, events)
        assert_max_two_events(result, expected)

    @pytest.mark.parametrize(
        "events, expected",
        [
            ([[i, i, 1] for i in range(1, 100001)], 2),
            ([[1, 10**9, 10**6] for _ in range(100000)], 1000000),
            ([[i, i + 1, i] for i in range(100000, 0, -1)], 199998),
        ],
    )
    def test_max_two_events_near_limits(self, events: list[list[int]], expected: int):
        result = run_max_two_events(Solution, events)
        assert_max_two_events(result, expected)
