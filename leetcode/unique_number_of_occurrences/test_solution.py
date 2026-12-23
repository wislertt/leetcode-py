import pytest

from leetcode_py import logged_test

from .helpers import assert_unique_occurrences, run_unique_occurrences
from .solution import Solution


class TestUniqueNumberOfOccurrences:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, expected",
        [
            ([1, 2, 2, 1, 1, 3], True),
            ([1, 2], False),
            ([-3, 0, 1, -3, 1, 1, 1, -3, 10, 0], True),
            ([0], True),
            ([7, 7], True),
            ([-1000, 1000], False),
            ([-1000, 1000, 1000], True),
            ([1, 1, 2, 2], False),
            ([5, 5, 5, 6, 6, 7, 8], False),
            ([-1, 1, -1, 1, -1], True),
            ([3, 3, 3, 2, 2, 1], True),
            ([1, 2, 3, 1, 2, 3, 1], False),
            ([-1000] * 1000, True),
            (list(range(-500, 500)), False),
            ([v for v in range(44) for _ in range(v + 1)] + [43] * 10, True),
            ([v for v in range(44) for _ in range(v + 1)] + [44] * 10, False),
            ([-2, -2, 0, -1, -2, 2], False),
            ([2, 1, -1, 2, -1, -2, 2, -1, -2], False),
            ([1, -2, -2, 2, -2, 0, -1, -2, -1, 1, 1, 2], False),
            ([0, 2, -1, -1, -2, 2, -2, -2, -2, 1, 1, 1, -2, 1, 0], False),
        ],
    )
    def test_unique_occurrences(self, arr: list[int], expected: bool):
        result = run_unique_occurrences(Solution, arr)
        assert_unique_occurrences(result, expected)
