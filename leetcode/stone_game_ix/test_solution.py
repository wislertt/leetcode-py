import pytest

from leetcode_py import logged_test

from .helpers import assert_stone_game_ix, run_stone_game_ix
from .solution import Solution


class TestStoneGameIX:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "stones, expected",
        [
            ([2, 1], True),
            ([2], False),
            ([5, 1, 2, 4, 3], False),
            ([1], False),
            ([3], False),
            ([1, 1], False),
            ([2, 2], False),
            ([1, 1, 1], False),
            ([3, 3, 3], False),
            ([1, 1, 1, 3], True),
            ([2, 2, 2, 2, 3], True),
            ([1, 1, 1, 1, 2, 3], True),
            ([1, 1, 1, 2, 3], False),
            ([1, 2, 3, 3], True),
            ([10000, 9998], True),
            ([10000, 10000, 10000, 10000, 9999], True),
            ([7, 7, 7, 7, 8, 8, 9], False),
            ([20, 3, 20, 17, 2, 12, 15, 17, 4], True),
            ([16, 30, 6, 24, 6, 23, 28, 14, 17, 25], True),
            ([10, 11, 30, 24, 17], True),
            ([26, 15, 13, 27, 16, 18, 8, 9, 21], False),
            ([17, 30, 4], False),
            ([6, 7, 2, 19, 8, 1, 27, 19, 4, 23], True),
            ([10, 9, 18, 22, 28, 29, 25, 25, 19], True),
        ],
    )
    def test_stone_game_ix(self, stones: list[int], expected: bool):
        result = run_stone_game_ix(Solution, stones)
        assert_stone_game_ix(result, expected)

    @pytest.mark.parametrize(
        "stones, expected",
        [
            ([10000] * 100000, False),
            ([9999] * 100000, False),
            ([10000, 9998] * 50000, True),
            ([10000] * 99996 + [9998] + [9999] * 3, True),
            ([10000] * 50001 + [9998] * 49999, True),
        ],
    )
    def test_stone_game_ix_near_limits(self, stones: list[int], expected: bool):
        result = run_stone_game_ix(Solution, stones)
        assert_stone_game_ix(result, expected)
