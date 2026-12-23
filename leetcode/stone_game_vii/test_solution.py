import pytest

from leetcode_py import logged_test

from .helpers import assert_stone_game_vii, run_stone_game_vii
from .solution import Solution


class TestStoneGameVII:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "stones, expected",
        [
            ([5, 3, 1, 4, 2], 6),
            ([7, 90, 5, 1, 100, 10, 10, 2], 122),
            ([1, 1], 1),
            ([1, 1000], 1000),
            ([1000, 1000], 1000),
            ([3, 7, 2], 3),
            ([1, 1000, 1], 1),
            ([4, 4, 4, 4], 8),
            ([1, 2, 3, 4, 5, 6], 12),
            ([9, 8, 7, 6, 5, 4, 3], 18),
            ([1000, 1, 1, 1000], 1001),
            ([71, 515, 460, 951, 624, 577, 1, 499, 753], 1838),
            ([626, 557, 826, 796, 943, 745, 997, 490, 241, 203, 172, 999], 3805),
            ([767, 396, 444, 908, 109, 254, 949, 211, 6, 412, 272, 892, 504, 265, 707], 2943),
        ],
    )
    def test_stone_game_vii(self, stones: list[int], expected: int):
        result = run_stone_game_vii(Solution, stones)
        assert_stone_game_vii(result, expected)

    @pytest.mark.parametrize(
        "stones, expected",
        [
            ([1000] * 1000, 500000),
            (list(range(1, 1001)), 250500),
            ([1, 1000] * 500, 500000),
            ([1] * 999, 499),
        ],
    )
    def test_stone_game_vii_near_limits(self, stones: list[int], expected: int):
        result = run_stone_game_vii(Solution, stones)
        assert_stone_game_vii(result, expected)
