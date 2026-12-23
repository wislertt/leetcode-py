import pytest

from leetcode_py import logged_test

from .helpers import assert_stone_game_viii, run_stone_game_viii
from .solution import Solution


class TestStoneGameVIII:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "stones, expected",
        [
            ([-1, 2, -3, 4, -5], 5),
            ([7, -6, 5, 10, 5, -2, -6], 13),
            ([-10, -12], -22),
            ([1, 1], 2),
            ([-10000, -10000], -20000),
            ([10000, 10000], 20000),
            ([10000, -10000], 0),
            ([0, 0, 0, 0], 0),
            ([1, 2, 3, 4, 5, 6], 21),
            ([-1, -2, -3, -4, -5], 5),
            ([5, -100, 100], 5),
            ([3, 3, -7, 3, 3], 5),
            ([2043, -5813, 103, 3797, 4730, 2290, -3186], 3964),
            ([-994, 6900, 4527, -8166, -865, -9622, 4708, 4793, -3069, 5863], 6358),
            ([-47, 2708, -3052, -6340, -2132, -8396, 9403, -878, -1028, -4035, -5425, -1205], 1456),
        ],
    )
    def test_stone_game_viii(self, stones: list[int], expected: int):
        result = run_stone_game_viii(Solution, stones)
        assert_stone_game_viii(result, expected)

    @pytest.mark.parametrize(
        "stones, expected",
        [
            ([10000] * 100000, 1000000000),
            ([-10000] * 100000, 10000),
            ([10000, -10000] * 50000, 10000),
            ([-10000, 10000] * 50000, 0),
            (list(range(-10000, 10001)), 0),
        ],
    )
    def test_stone_game_viii_near_limits(self, stones: list[int], expected: int):
        result = run_stone_game_viii(Solution, stones)
        assert_stone_game_viii(result, expected)
