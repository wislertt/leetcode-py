import pytest

from leetcode_py import logged_test

from .helpers import assert_find_lonely, run_find_lonely
from .solution import Solution


class TestFindAllLonelyNumbersInTheArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([10, 6, 5, 8], [10, 8]),
            ([1, 3, 5, 3], [1, 5]),
            ([0], [0]),
            ([1000000], [1000000]),
            ([0, 1000000], [0, 1000000]),
            ([0, 1], []),
            ([2, 2], []),
            ([4, 4, 5], []),
            ([1, 2, 3, 4, 5], []),
            ([9, 7, 5, 3, 1], [9, 7, 5, 3, 1]),
            ([0, 0, 2, 4, 4, 6], [2, 6]),
            ([999999, 1000000, 5], [5]),
            ([3, 1, 3, 7, 8, 12, 20, 21, 25], [1, 12, 25]),
        ],
    )
    def test_find_lonely(self, nums: list[int], expected: list[int]):
        result = run_find_lonely(Solution, nums)
        assert_find_lonely(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([7] * 100_000, []),
            (list(range(100_000)), []),
            (list(range(0, 200_000, 2)), list(range(0, 200_000, 2))),
            (list(range(900_001, 1_000_001, 2)) * 2, []),
            ([*range(99_999), 1_000_000], [1_000_000]),
        ],
    )
    def test_find_lonely_near_limits(self, nums: list[int], expected: list[int]):
        result = run_find_lonely(Solution, nums)
        assert_find_lonely(result, expected)
