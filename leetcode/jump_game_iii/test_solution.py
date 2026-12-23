import pytest

from leetcode_py import logged_test

from .helpers import assert_can_reach, run_can_reach
from .solution import Solution


class TestJumpGameIII:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, start, expected",
        [
            ([4, 2, 3, 0, 3, 1, 2], 5, True),
            ([4, 2, 3, 0, 3, 1, 2], 0, True),
            ([3, 0, 2, 1, 2], 2, False),
            ([0], 0, True),
            ([1, 0], 0, True),
            ([1, 1], 0, False),
            ([0, 1], 1, True),
            ([1, 1, 1, 1, 0], 0, True),
            ([0, 1, 1, 1, 1], 4, True),
            ([2, 0, 2, 0], 0, False),
            ([2, 2, 2, 2, 2, 0], 0, False),
            ([2, 2, 2, 2, 2, 0], 1, True),
            ([5, 0, 0, 0, 0, 0], 0, True),
            ([3, 3, 3, 3, 3, 3, 0], 3, True),
            ([7, 8, 1, 2, 4, 7, 8, 2, 5, 5, 7, 6], 4, False),
            ([7, 7, 5, 0, 7, 4, 3, 4], 7, True),
            ([2, 0, 4, 8, 1, 5, 8, 6, 4], 4, False),
            ([0, 3, 2, 4, 4, 4, 6], 4, True),
            ([8, 1, 8, 0, 4, 8, 2, 2, 7], 8, False),
        ],
    )
    def test_can_reach(self, arr: list[int], start: int, expected: bool):
        result = run_can_reach(Solution, arr, start)
        assert_can_reach(result, expected)

    @pytest.mark.parametrize(
        "arr, start, expected",
        [
            ([1] * 49999 + [0], 0, True),
            ([0] + [1] * 49999, 49999, True),
            ([1] * 50000, 0, False),
            ([2] * 49999 + [0], 1, True),
            ([2] * 49999 + [0], 0, False),
        ],
    )
    def test_can_reach_near_limits(self, arr: list[int], start: int, expected: bool):
        result = run_can_reach(Solution, arr, start)
        assert_can_reach(result, expected)
