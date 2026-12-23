import pytest

from leetcode_py import logged_test

from .helpers import assert_is_possible_divide, run_is_possible_divide
from .solution import Solution


class TestDivideArrayInSetsOfKConsecutiveNumbers:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([1, 2, 3, 3, 4, 4, 5, 6], 4, True),
            ([3, 2, 1, 2, 3, 4, 3, 4, 5, 9, 10, 11], 3, True),
            ([1, 2, 3, 4], 3, False),
            ([3, 3, 2, 2, 1, 1], 3, True),
            ([1], 1, True),
            ([5, 5, 5], 1, True),
            ([1, 2], 2, True),
            ([1, 3], 2, False),
            ([1, 1], 2, False),
            ([1, 2, 3, 4, 5, 6], 2, True),
            ([1, 2, 3, 4, 5, 6], 6, True),
            ([1, 1, 2, 2, 3, 4], 3, False),
            ([1, 2, 3, 7, 8, 9], 3, True),
            ([1, 2, 4, 5, 6, 7], 3, False),
            ([999999998, 1000000000, 999999999], 3, True),
            ([1, 1000000000], 1, True),
            ([3, 1, 1, 6, 5, 4], 2, False),
            ([6, 1, 5, 1, 6, 2], 2, False),
            ([4, 3, 1, 3, 5, 5], 2, False),
            ([6, 3, 5, 5], 2, False),
        ],
    )
    def test_is_possible_divide(self, nums: list[int], k: int, expected: bool):
        result = run_is_possible_divide(Solution, nums, k)
        assert_is_possible_divide(result, expected)

    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            (list(range(1, 100001)), 100000, True),
            (list(range(1, 100001)), 2, True),
            ([10**9] * 100000, 1, True),
            ([1] * 50000 + [2] * 50000, 2, True),
            ([1] * 50001 + [2] * 49999, 2, False),
            (list(range(1, 200000, 2)), 2, False),
        ],
    )
    def test_is_possible_divide_near_limits(self, nums: list[int], k: int, expected: bool):
        result = run_is_possible_divide(Solution, nums, k)
        assert_is_possible_divide(result, expected)
