import pytest

from leetcode_py import logged_test

from .helpers import assert_is_possible, run_is_possible
from .solution import Solution


class TestConstructTargetArrayWithMultipleSums:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "target, expected",
        [
            ([9, 3, 5], True),
            ([1, 1, 1, 2], False),
            ([8, 5], True),
            ([1], True),
            ([2], False),
            ([1000000000], False),
            ([1, 1], True),
            ([2, 2], False),
            ([1, 1000000000], True),
            ([1000000000, 1000000000], False),
            ([2, 900000001], True),
            ([5, 50], False),
            ([1, 1, 2], False),
            ([3, 5, 1], True),
            ([25, 7, 13, 4], True),
            ([33, 17, 9, 5], False),
            ([9, 9, 9], False),
        ],
    )
    def test_is_possible(self, target: list[int], expected: bool):
        result = run_is_possible(Solution, target)
        assert_is_possible(result, expected)

    @pytest.mark.parametrize(
        "target, expected",
        [
            ([1] * 50000, True),
            ([1] * 49999 + [50000], True),
            ([50000] + [1] * 49998 + [99999], True),
            ([1] * 49999 + [1000000000], False),
            ([1000000000] * 50000, False),
            (list(range(1, 50001)), False),
        ],
    )
    def test_is_possible_near_limits(self, target: list[int], expected: bool):
        result = run_is_possible(Solution, target)
        assert_is_possible(result, expected)
