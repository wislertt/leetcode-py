import pytest

from leetcode_py import logged_test

from .helpers import assert_can_make_arithmetic_progression, run_can_make_arithmetic_progression
from .solution import Solution


class TestCanMakeArithmeticProgressionFromSequence:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, expected",
        [
            ([3, 5, 1], True),
            ([1, 2, 4], False),
            ([1, 2], True),
            ([7, 7], True),
            ([0, 0, 0, 0], True),
            ([0, 0, 1, 1], False),
            ([1, 2, 3, 4, 5], True),
            ([10, 8, 6, 4], True),
            ([-1, -5, -3], True),
            ([-1000000, 1000000], True),
            ([-1000000, 0, 1000000], True),
            ([-1000000, 1, 1000000], False),
            ([1, 1, 2], False),
            ([13, 1, 9, 5], True),
            ([4, 2, 8, 6, 11], False),
        ],
    )
    def test_can_make_arithmetic_progression(self, arr: list[int], expected: bool):
        result = run_can_make_arithmetic_progression(Solution, arr)
        assert_can_make_arithmetic_progression(result, expected)

    @pytest.mark.parametrize(
        "arr, expected",
        [
            (list(range(-500000, 500000, 1000))[::-1], True),
            ([*range(999), 1000], False),
            ([1000000] * 1000, True),
        ],
    )
    def test_can_make_arithmetic_progression_near_limits(self, arr: list[int], expected: bool):
        result = run_can_make_arithmetic_progression(Solution, arr)
        assert_can_make_arithmetic_progression(result, expected)
