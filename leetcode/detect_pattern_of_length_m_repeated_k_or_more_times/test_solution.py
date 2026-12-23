import pytest

from leetcode_py import logged_test

from .helpers import assert_contains_pattern, run_contains_pattern
from .solution import Solution


class TestDetectPatternOfLengthMRepeatedKOrMoreTimes:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, m, k, expected",
        [
            ([1, 2, 4, 4, 4, 4], 1, 3, True),
            ([1, 2, 1, 2, 1, 1, 1, 3], 2, 2, True),
            ([1, 2, 1, 2, 1, 3], 2, 3, False),
            ([1, 1], 1, 2, True),
            ([1, 2], 1, 2, False),
            ([1, 2], 100, 100, False),
            ([1, 2, 3, 1, 2, 3], 3, 2, True),
            ([1, 2, 3, 1, 2], 3, 2, False),
            ([2, 2, 2, 2], 2, 2, True),
            ([2, 2, 2], 2, 2, False),
            ([1, 2, 3, 4, 5, 6], 1, 2, False),
            ([3, 1, 2, 1, 2, 1, 2], 2, 3, True),
            ([1, 2, 1, 3, 1, 2], 2, 2, False),
            ([100, 100, 5, 100, 100, 5], 3, 2, True),
            ([1, 2, 2, 1, 1, 1], 2, 2, False),
            ([1, 1, 2, 1, 2, 2, 1, 1, 2], 3, 2, False),
            ([2, 1, 2, 2, 2, 1, 2, 1, 2, 1], 3, 2, False),
            ([2, 2, 1, 1, 1, 2, 1, 2, 2, 2], 2, 2, True),
        ],
    )
    def test_contains_pattern(self, arr: list[int], m: int, k: int, expected: bool):
        result = run_contains_pattern(Solution, arr, m, k)
        assert_contains_pattern(result, expected)

    @pytest.mark.parametrize(
        "arr, m, k, expected",
        [
            ([100] * 100, 1, 100, True),
            ([1, 2] * 50, 2, 50, True),
            ([1] * 99 + [2], 1, 100, False),
            (list(range(1, 51)) * 2, 50, 2, True),
            (list(range(1, 101)), 100, 100, False),
        ],
    )
    def test_contains_pattern_near_limits(self, arr: list[int], m: int, k: int, expected: bool):
        result = run_contains_pattern(Solution, arr, m, k)
        assert_contains_pattern(result, expected)
