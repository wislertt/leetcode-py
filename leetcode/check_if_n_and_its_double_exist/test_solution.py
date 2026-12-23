import pytest

from leetcode_py import logged_test

from .helpers import assert_check_if_exist, run_check_if_exist
from .solution import Solution


class TestCheckIfNAndItsDoubleExist:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, expected",
        [
            ([10, 2, 5, 3], True),
            ([3, 1, 7, 11], False),
            ([0, 0], True),
            ([0, 1], False),
            ([1, 2], True),
            ([2, 1], True),
            ([5, 5], False),
            ([-2, -4], True),
            ([-4, -2], True),
            ([-2, 4], False),
            ([7, 1, 14, 11], True),
            ([-10, 12, -20, -8, 15], True),
            ([1000, 500], True),
            ([-1000, -500], True),
            ([-1000, 1000], False),
            ([1, 3, 5, 7, 9], False),
            ([0, -2, 3, 5, 0], True),
            ([-1, -12, -16, -13, -4, 5], False),
            ([3, -4, -7, 15, 0, 13, 8, 6], True),
        ],
    )
    def test_check_if_exist(self, arr: list[int], expected: bool):
        result = run_check_if_exist(Solution, arr)
        assert_check_if_exist(result, expected)

    @pytest.mark.parametrize(
        "arr, expected",
        [
            ([1] * 499 + [2], True),
            (list(range(501, 1001)), False),
            ([-1000] + [1] * 498 + [-500], True),
        ],
    )
    def test_check_if_exist_near_limits(self, arr: list[int], expected: bool):
        result = run_check_if_exist(Solution, arr)
        assert_check_if_exist(result, expected)
