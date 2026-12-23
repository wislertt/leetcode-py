import pytest

from leetcode_py import logged_test

from .helpers import assert_nim_game, run_nim_game
from .solution import Solution


class TestGameOfNim:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "piles, expected",
        [
            ([1], True),
            ([1, 1], False),
            ([1, 2, 3], False),
            ([7], True),
            ([7, 7], False),
            ([1, 2], True),
            ([3, 5, 6], False),
            ([4, 5, 6], True),
            ([2, 2, 2], True),
            ([1, 1, 1], True),
            ([1, 4, 5], False),
            ([2, 4, 6], False),
            ([1, 2, 3, 4], True),
            ([7, 7, 7, 7, 7, 7, 7], True),
            ([1, 1, 1, 1, 1, 1, 1], True),
            ([1, 2, 3, 4, 5, 6, 7], False),
            ([7, 6, 5, 4, 3, 2], True),
            ([7, 6, 4], True),
            ([2, 7, 6, 2, 7, 6], False),
            ([4, 5, 6], True),
            ([1, 5, 6, 2, 3, 2, 5], True),
            ([6, 7], True),
            ([7, 6, 5, 7, 2, 7], True),
        ],
    )
    def test_nim_game(self, piles: list[int], expected: bool):
        result = run_nim_game(Solution, piles)
        assert_nim_game(result, expected)
