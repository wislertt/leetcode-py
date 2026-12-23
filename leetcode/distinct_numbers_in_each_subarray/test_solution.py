import pytest

from leetcode_py import logged_test

from .helpers import assert_distinct_numbers, run_distinct_numbers
from .solution import Solution


class TestDistinctNumbersInEachSubarray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([1, 2, 3, 2, 2, 1, 3], 3, [3, 2, 2, 2, 3]),
            ([1, 1, 1, 1, 2, 3, 4], 4, [1, 2, 3, 4]),
            ([1], 1, [1]),
            ([100000], 1, [1]),
            ([1, 2, 3, 4, 5], 1, [1, 1, 1, 1, 1]),
            ([1, 2, 3, 4, 5], 5, [5]),
            ([1, 2, 3, 4, 5], 2, [2, 2, 2, 2]),
            ([7, 7, 7, 7], 2, [1, 1, 1]),
            ([1, 2, 1, 2, 1, 2], 2, [2, 2, 2, 2, 2]),
            ([1, 2, 1, 2, 1, 2], 3, [2, 2, 2, 2]),
            ([5, 4, 3, 2, 1, 1], 3, [3, 3, 3, 2]),
            ([1, 100000, 1, 100000, 50000], 3, [2, 2, 3]),
            ([4, 4, 1, 2, 2, 3, 3, 3, 1, 4], 4, [3, 3, 3, 2, 2, 2, 3]),
            ([9, 8, 9, 7, 8, 9, 6, 6], 8, [4]),
        ],
    )
    def test_distinct_numbers(self, nums: list[int], k: int, expected: list[int]):
        result = run_distinct_numbers(Solution, nums, k)
        assert_distinct_numbers(result, expected)

    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([1] * 100000, 1, [1] * 100000),
            (list(range(1, 100001)), 100000, [100000]),
            (list(range(1, 100001)), 50000, [50000] * 50001),
            ([1, 2] * 50000, 3, [2] * 99998),
        ],
    )
    def test_distinct_numbers_near_limits(self, nums: list[int], k: int, expected: list[int]):
        result = run_distinct_numbers(Solution, nums, k)
        assert_distinct_numbers(result, expected)
