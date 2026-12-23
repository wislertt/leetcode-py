import pytest

from leetcode_py import logged_test

from .helpers import assert_replace_non_coprimes, run_replace_non_coprimes
from .solution import Solution


class TestReplaceNonCoprimeNumbersInArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([6, 4, 3, 2, 7, 6, 2], [12, 7, 6]),
            ([2, 2, 1, 1, 3, 3, 3], [2, 1, 1, 3]),
            ([1], [1]),
            ([100000], [100000]),
            ([1, 1, 1, 1], [1, 1, 1, 1]),
            ([2, 3, 5, 7, 11], [2, 3, 5, 7, 11]),
            ([5, 5, 5, 5, 5], [5]),
            ([2, 3, 6], [6]),
            ([5, 7, 11, 385], [385]),
            ([3, 5, 7, 2, 14, 10, 3], [3, 70, 3]),
            ([2, 4, 8, 16, 32], [32]),
            ([99991, 99991], [99991]),
            ([10000, 99990], [99990000]),
            ([99999, 100000], [99999, 100000]),
            ([1, 6, 6, 3, 6, 5], [1, 6, 5]),
            ([4, 1, 5, 14, 5, 13, 7, 14, 14], [4, 1, 5, 14, 5, 13, 14]),
            ([11, 7, 1, 5, 7, 15, 10, 5, 10], [11, 7, 1, 5, 7, 30]),
            ([2, 9, 9, 21, 1, 9, 5, 7, 21, 9, 3], [2, 63, 1, 9, 5, 63]),
            ([1, 21, 15, 5, 6, 2, 4, 15], [1, 420]),
            ([14, 6, 14, 14, 1, 7, 1, 10], [42, 1, 7, 1, 10]),
            ([10, 13, 4, 13, 7, 3, 10, 6], [10, 13, 4, 13, 7, 30]),
            ([14, 6, 5, 7, 11, 3, 14, 10, 9, 13], [42, 5, 7, 11, 3, 70, 9, 13]),
        ],
    )
    def test_replace_non_coprimes(self, nums: list[int], expected: list[int]):
        result = run_replace_non_coprimes(Solution, nums)
        assert_replace_non_coprimes(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([100000] * 100000, [100000]),
            ([1] * 100000, [1] * 100000),
            ([2, 3] * 50000, [2, 3] * 50000),
            ([3] * 99999 + [6], [6]),
            ([2] * 49999 + [3] * 50000 + [6], [6]),
            ([99991, 99989] * 50000, [99991, 99989] * 50000),
        ],
    )
    def test_replace_non_coprimes_near_limits(self, nums: list[int], expected: list[int]):
        result = run_replace_non_coprimes(Solution, nums)
        assert_replace_non_coprimes(result, expected)
