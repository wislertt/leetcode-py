import pytest

from leetcode_py import logged_test

from .helpers import assert_earliest_and_latest, run_earliest_and_latest
from .solution import Solution


class TestTheEarliestAndLatestRoundsWherePlayersCompete:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, first_player, second_player, expected",
        [
            (11, 2, 4, [3, 4]),
            (5, 1, 5, [1, 1]),
            (2, 1, 2, [1, 1]),
            (3, 1, 2, [2, 2]),
            (3, 2, 3, [2, 2]),
            (4, 1, 2, [2, 2]),
            (4, 2, 3, [1, 1]),
            (5, 2, 3, [3, 3]),
            (7, 3, 5, [1, 1]),
            (8, 4, 5, [1, 1]),
            (10, 1, 2, [4, 4]),
            (15, 7, 9, [1, 1]),
            (16, 1, 2, [4, 4]),
            (17, 5, 12, [2, 5]),
            (20, 9, 10, [2, 5]),
            (27, 13, 14, [2, 5]),
            (27, 1, 26, [2, 2]),
            (28, 1, 2, [5, 5]),
            (28, 1, 28, [1, 1]),
            (28, 27, 28, [5, 5]),
            (28, 13, 16, [1, 1]),
            (28, 8, 22, [2, 5]),
        ],
    )
    def test_earliest_and_latest(
        self, n: int, first_player: int, second_player: int, expected: list[int]
    ):
        result = run_earliest_and_latest(Solution, n, first_player, second_player)
        assert_earliest_and_latest(result, expected)
