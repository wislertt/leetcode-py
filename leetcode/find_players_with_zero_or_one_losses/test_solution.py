import pytest

from leetcode_py import logged_test

from .helpers import assert_find_winners, run_find_winners
from .solution import Solution


class TestFindPlayersWithZeroOrOneLosses:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "matches, expected",
        [
            (
                [[1, 3], [2, 3], [3, 6], [5, 6], [5, 7], [4, 5], [4, 8], [4, 9], [10, 4], [10, 9]],
                [[1, 2, 10], [4, 5, 7, 8]],
            ),
            ([[2, 3], [1, 3], [5, 4], [6, 4]], [[1, 2, 5, 6], []]),
            ([[1, 2]], [[1], [2]]),
            ([[100000, 1]], [[100000], [1]]),
            ([[1, 2], [2, 1]], [[], [1, 2]]),
            ([[1, 2], [2, 3], [3, 1]], [[], [1, 2, 3]]),
            ([[1, 2], [1, 3], [1, 4]], [[1], [2, 3, 4]]),
            ([[1, 4], [2, 4], [3, 4]], [[1, 2, 3], []]),
            ([[1, 2], [2, 3], [3, 4], [4, 5]], [[1], [2, 3, 4, 5]]),
            ([[9, 8], [7, 6], [5, 4], [3, 2]], [[3, 5, 7, 9], [2, 4, 6, 8]]),
            ([[1, 2], [1, 3], [2, 3], [2, 1], [3, 1], [3, 2]], [[], []]),
            ([[99999, 100000], [100000, 2], [2, 99999], [50000, 2]], [[50000], [99999, 100000]]),
            ([[2, 3], [3, 4], [1, 3], [3, 1], [4, 1], [1, 4]], [[2], []]),
            (
                [[1, 5], [4, 1], [1, 2], [4, 6], [7, 1], [7, 4], [7, 8], [8, 6], [7, 3], [4, 5]],
                [[7], [2, 3, 4, 8]],
            ),
            (
                [
                    [1, 2],
                    [6, 12],
                    [7, 1],
                    [2, 12],
                    [11, 10],
                    [10, 6],
                    [7, 3],
                    [8, 3],
                    [8, 4],
                    [9, 2],
                    [6, 2],
                    [1, 3],
                    [9, 11],
                    [10, 1],
                ],
                [[7, 8, 9], [4, 6, 10, 11]],
            ),
        ],
    )
    def test_find_winners(self, matches: list[list[int]], expected: list[list[int]]):
        result = run_find_winners(Solution, matches)
        assert_find_winners(result, expected)

    @pytest.mark.parametrize(
        "matches, expected",
        [
            ([[i, i + 1] for i in range(1, 100000)], [[1], list(range(2, 100001))]),
            ([[i, i % 100000 + 1] for i in range(1, 100001)], [[], list(range(1, 100001))]),
            ([[1, i] for i in range(100000, 1, -1)], [[1], list(range(2, 100001))]),
            ([[i, 100000] for i in range(1, 100000)], [list(range(1, 100000)), []]),
        ],
    )
    def test_find_winners_near_limits(self, matches: list[list[int]], expected: list[list[int]]):
        result = run_find_winners(Solution, matches)
        assert_find_winners(result, expected)
