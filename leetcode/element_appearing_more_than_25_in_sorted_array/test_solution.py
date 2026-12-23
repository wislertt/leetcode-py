import pytest

from leetcode_py import logged_test

from .helpers import assert_find_special_integer, run_find_special_integer
from .solution import Solution


class TestElementAppearingMoreThan25InSortedArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, expected",
        [
            ([1, 2, 2, 6, 6, 6, 6, 7, 10], 6),
            ([1, 1], 1),
            ([0], 0),
            ([100000], 100000),
            ([5, 5, 5, 5], 5),
            ([1, 2, 3, 3], 3),
            ([1, 1, 2, 3], 1),
            ([1, 2, 3, 4, 5, 6, 7, 7, 7], 7),
            ([0, 0, 0, 1, 2, 3, 4, 5], 0),
            ([1, 2, 3, 4, 4, 4, 5, 6], 4),
            ([0, 50000, 100000, 100000, 100000], 100000),
            ([0, 1, 1, 1, 2, 3, 4, 4, 5, 5, 5, 5], 5),
            ([1, 2, 2, 2, 2, 2, 4, 4, 5, 6], 2),
            ([0, 0, 1, 1, 2, 2, 3, 4, 6, 6, 6, 6], 6),
            ([0, 1, 3, 3, 5, 6], 3),
            ([0, 1, 1, 1, 2, 2, 3, 3, 5, 6], 1),
        ],
    )
    def test_find_special_integer(self, arr: list[int], expected: int):
        result = run_find_special_integer(Solution, arr)
        assert_find_special_integer(result, expected)

    @pytest.mark.parametrize(
        "arr, expected",
        [
            ([0] * 2501 + list(range(1, 7500)), 0),
            (list(range(7499)) + [100000] * 2501, 100000),
            (list(range(3000)) + [3000] * 2501 + list(range(3001, 7500)), 3000),
            ([7] * 10000, 7),
        ],
    )
    def test_find_special_integer_near_limits(self, arr: list[int], expected: int):
        result = run_find_special_integer(Solution, arr)
        assert_find_special_integer(result, expected)
