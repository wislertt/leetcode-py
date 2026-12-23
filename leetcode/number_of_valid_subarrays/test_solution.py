import pytest

from leetcode_py import logged_test

from .helpers import assert_valid_subarrays, run_valid_subarrays
from .solution import Solution


class TestNumberOfValidSubarrays:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([1, 4, 2, 5, 3], 11),
            ([3, 2, 1], 3),
            ([2, 2, 2], 6),
            ([0], 1),
            ([100000], 1),
            ([1, 2], 3),
            ([2, 1], 2),
            ([0, 100000, 0], 5),
            ([1, 2, 3, 4, 5], 15),
            ([5, 4, 3, 2, 1, 0], 6),
            ([0, 0, 0, 0, 0], 15),
            ([3, 1, 3, 1, 3, 1], 12),
            ([1, 3, 1, 3, 1, 3], 15),
            ([5, 6, 7, 1, 2, 3], 12),
            ([4, 4, 3, 3, 5, 5, 3], 16),
            ([1, 1, 3, 1, 2, 3, 2, 3], 29),
            ([5, 1, 8, 0, 0, 3, 7, 7, 4, 5], 28),
            (
                [73110, 56485, 26066, 89150, 7348, 18963, 35210, 27322, 16367, 57147, 32652, 44374],
                26,
            ),
            ([14, 19, 13, 3, 2, 17, 1, 2, 17, 1, 14, 0, 16, 2, 8], 27),
        ],
    )
    def test_valid_subarrays(self, nums: list[int], expected: int):
        result = run_valid_subarrays(Solution, nums)
        assert_valid_subarrays(result, expected)
