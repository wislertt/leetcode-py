import pytest

from leetcode_py import logged_test

from .helpers import assert_get_strongest, run_get_strongest
from .solution import Solution


class TestTheKStrongestValuesInAnArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, k, expected",
        [
            ([1, 2, 3, 4, 5], 2, [5, 1]),
            ([1, 1, 3, 5, 5], 2, [5, 5]),
            ([6, 7, 11, 7, 6, 8], 5, [11, 8, 6, 6, 7]),
            ([6, -3, 7, 2, 11], 3, [-3, 11, 2]),
            ([-7, 22, 17, 3], 2, [22, 17]),
            ([1], 1, [1]),
            ([2, 1], 1, [2]),
            ([4, 4, 4, 4], 3, [4, 4, 4]),
            ([1, 2, 3, 4, 5], 5, [5, 1, 4, 2, 3]),
            ([-100000, 0, 100000], 2, [100000, -100000]),
            ([-5, -4, -3, -2, -1], 3, [-1, -5, -2]),
            ([10, 9, 8, 7, 6, 5], 4, [10, 9, 5, 8]),
            ([-11, -12, -11, -6, 1, -13, -17], 1, [1]),
            ([20, -10, -1, -8, 5, -17, 4, 19, 1, 10], 5, [20, 19, -17, -10, 10]),
            ([-8, -19, -19, -12, 6, 4, -10, -4, -9, 9, -1, -10, -3, -14, -12], 4, [9, 6, 4, -19]),
        ],
    )
    def test_get_strongest(self, arr: list[int], k: int, expected: list[int]):
        result = run_get_strongest(Solution, arr, k)
        assert_get_strongest(result, expected)

    @pytest.mark.parametrize(
        "arr, k, expected",
        [
            ([100000] * 100000, 100000, [100000] * 100000),
            ([-100000, 100000] * 50000, 50000, [100000] * 50000),
            (list(range(-50000, 50000)), 3, [49999, -50000, 49998]),
        ],
    )
    def test_get_strongest_near_limits(self, arr: list[int], k: int, expected: list[int]):
        result = run_get_strongest(Solution, arr, k)
        assert_get_strongest(result, expected)
