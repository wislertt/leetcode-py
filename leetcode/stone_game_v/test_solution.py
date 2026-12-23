import pytest

from leetcode_py import logged_test

from .helpers import assert_stone_game_v, run_stone_game_v
from .solution import Solution


class TestStoneGameV:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "stone_value, expected",
        [
            ([6, 2, 3, 4, 5, 5], 18),
            ([7, 7, 7, 7, 7, 7, 7], 28),
            ([4], 0),
            ([1, 1], 1),
            ([1, 2], 1),
            ([1000000, 1000000], 1000000),
            ([2, 1, 1], 3),
            ([1, 2, 3, 4, 5], 10),
            ([5, 4, 3, 2, 1], 10),
            ([10, 1, 1, 1, 1, 10], 15),
            ([98, 77, 24, 49, 6, 12, 2, 44, 51, 96], 330),
            ([3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 8], 39),
            ([1, 1, 1000000, 1, 1], 3),
        ],
    )
    def test_stone_game_v(self, stone_value: list[int], expected: int):
        result = run_stone_game_v(Solution, stone_value)
        assert_stone_game_v(result, expected)

    @pytest.mark.parametrize(
        "stone_value, expected",
        [([1000000] * 500, 494000000), (list(range(1, 501)), 124094), ([1] * 499 + [1000000], 991)],
    )
    def test_stone_game_v_near_limits(self, stone_value: list[int], expected: int):
        result = run_stone_game_v(Solution, stone_value)
        assert_stone_game_v(result, expected)
