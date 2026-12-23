import pytest

from leetcode_py import logged_test

from .helpers import assert_count_elements, run_count_elements
from .solution import Solution


class TestCountElementsWithStrictlySmallerAndGreaterElements:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([11, 7, 2, 15], 2),
            ([-3, 3, 3, 90], 2),
            ([1], 0),
            ([1, 2], 0),
            ([5, 5, 5, 5], 0),
            ([1, 2, 3], 1),
            ([3, 2, 1], 1),
            ([1, 1, 2, 2], 0),
            ([1, 2, 2, 2, 3], 3),
            ([-100000, 0, 100000], 1),
            ([-100000, 100000], 0),
            ([1, 2, 3, 4, 5, 6, 7, 8], 6),
            ([4, 4, 1, 9, 9, 6, 6, 6], 5),
            ([-5, -1, -3, -5, -1], 1),
            ([5, -5, 2, 5, -2, 3, -6, -4, 3], 6),
            ([-1, -2, 2, 3, 2, -4, 2, 2, -4, 5, 2], 8),
            ([-5, 4, -6, 1, 4, 0, -5, -4, 2, 2], 7),
            ([-2, -4, 6, -1, 1, -1, 2], 5),
            ([-100000] + [0] * 98 + [100000], 98),
            (list(range(100)), 98),
            ([100000] * 100, 0),
        ],
    )
    def test_count_elements(self, nums: list[int], expected: int):
        result = run_count_elements(Solution, nums)
        assert_count_elements(result, expected)
