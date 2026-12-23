import pytest

from leetcode_py import logged_test

from .helpers import assert_is_consecutive, run_is_consecutive
from .solution import Solution


class TestCheckIfAnArrayIsConsecutive:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([1, 3, 4, 2], True),
            ([1, 3], False),
            ([3, 5, 4], True),
            ([0], True),
            ([100000], True),
            ([7, 7], False),
            ([1, 2, 2, 4], False),
            ([1, 2, 3, 4, 5], True),
            ([5, 4, 3, 2, 1], True),
            ([0, 100000], False),
            ([99998, 100000, 99999], True),
            ([2, 2, 2], False),
            ([0, 2, 1, 3, 5], False),
            ([10, 12, 11, 13, 10], False),
            ([38, 34, 33, 38, 36], False),
            ([20, 21, 20], False),
            ([7, 3, 6, 3], False),
            ([39, 41, 40, 42, 43], True),
            ([45, 40, 45, 43, 44], False),
        ],
    )
    def test_is_consecutive(self, nums: list[int], expected: bool):
        result = run_is_consecutive(Solution, nums)
        assert_is_consecutive(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            (list(range(100000)), True),
            (list(range(100000, 0, -1)), True),
            ([*range(99999), 0], False),
            ([*range(99999), 100000], False),
            ([100000] * 100000, False),
        ],
    )
    def test_is_consecutive_near_limits(self, nums: list[int], expected: bool):
        result = run_is_consecutive(Solution, nums)
        assert_is_consecutive(result, expected)
