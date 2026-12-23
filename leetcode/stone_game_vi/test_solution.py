import pytest

from leetcode_py import logged_test

from .helpers import assert_stone_game_vi, run_stone_game_vi
from .solution import Solution


class TestStoneGameVI:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "alice_values, bob_values, expected",
        [
            ([1, 3], [2, 1], 1),
            ([1, 2], [3, 1], 0),
            ([2, 4, 3], [1, 6, 7], -1),
            ([1], [1], 1),
            ([1], [100], 1),
            ([100, 100], [100, 100], 0),
            ([1, 1, 1], [1, 1, 1], 1),
            ([1, 1], [100, 100], -1),
            ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5], 1),
            ([9, 9, 9, 9], [1, 1, 1, 1], 1),
            ([10, 1, 1], [1, 10, 10], 1),
            ([77, 78, 2, 13, 21, 50], [62, 91, 2, 51, 94, 31], 1),
            ([11, 66, 73, 89, 57, 59, 69, 53, 46], [87, 85, 41, 86, 59, 34, 38, 35, 39], 1),
            (
                [2, 45, 2, 11, 95, 19, 47, 94, 99, 68, 28, 49],
                [52, 49, 15, 85, 70, 69, 71, 84, 99, 37, 65, 7],
                1,
            ),
            (
                [90, 65, 82, 89, 58, 87, 5, 57, 17, 100, 48, 4, 19, 63, 91],
                [46, 48, 91, 83, 57, 24, 17, 68, 2, 84, 18, 50, 92, 51, 44],
                1,
            ),
        ],
    )
    def test_stone_game_vi(self, alice_values: list[int], bob_values: list[int], expected: int):
        result = run_stone_game_vi(Solution, alice_values, bob_values)
        assert_stone_game_vi(result, expected)

    @pytest.mark.parametrize(
        "alice_values, bob_values, expected",
        [
            ([1] * 100000, [1] * 100000, 0),
            ([100] * 99999, [100] * 99999, 1),
            ([1] * 100000, [100] * 100000, -1),
            ([i % 100 + 1 for i in range(100000)], [100 - i % 100 for i in range(100000)], 0),
        ],
    )
    def test_stone_game_vi_near_limits(
        self, alice_values: list[int], bob_values: list[int], expected: int
    ):
        result = run_stone_game_vi(Solution, alice_values, bob_values)
        assert_stone_game_vi(result, expected)
