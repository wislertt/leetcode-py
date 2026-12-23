import pytest

from leetcode_py import logged_test

from .helpers import assert_most_visited, run_most_visited
from .solution import Solution


class TestMostVisitedSectorInACircularTrack:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, rounds, expected",
        [
            (4, [1, 3, 1, 2], [1, 2]),
            (2, [2, 1, 2, 1, 2, 1, 2, 1, 2], [2]),
            (7, [1, 3, 5, 7], [1, 2, 3, 4, 5, 6, 7]),
            (2, [1, 2], [1, 2]),
            (2, [2, 1], [1, 2]),
            (5, [3, 1], [1, 3, 4, 5]),
            (5, [4, 2, 4], [4]),
            (6, [2, 5, 1, 2], [2]),
            (10, [8, 3], [1, 2, 3, 8, 9, 10]),
            (3, [3, 1, 2, 3, 1], [1, 3]),
            (5, [4, 2, 3, 1], [1, 4, 5]),
            (8, [7, 5, 8, 2, 4, 7], [7]),
            (12, [6, 10, 4, 6, 7, 11, 3, 12, 8], [6, 7, 8]),
        ],
    )
    def test_most_visited(self, n: int, rounds: list[int], expected: list[int]):
        result = run_most_visited(Solution, n, rounds)
        assert_most_visited(result, expected)

    @pytest.mark.parametrize(
        "n, rounds, expected",
        [
            (100, [1, 100], list(range(1, 101))),
            (100, [100, 99], list(range(1, 101))),
            (100, [1, 100] * 50 + [1], [1]),
            (100, [50, 49] * 50 + [50], [50]),
            (2, [1, 2] * 50 + [1], [1]),
        ],
    )
    def test_most_visited_near_limits(self, n: int, rounds: list[int], expected: list[int]):
        result = run_most_visited(Solution, n, rounds)
        assert_most_visited(result, expected)
