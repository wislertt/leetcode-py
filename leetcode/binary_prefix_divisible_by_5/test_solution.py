import pytest

from leetcode_py import logged_test

from .helpers import assert_prefixes_div_by5, run_prefixes_div_by5
from .solution import Solution


class TestBinaryPrefixDivisibleBy5:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([0, 1, 1], [True, False, False]),
            ([1, 1, 1], [False, False, False]),
            ([0], [True]),
            ([1], [False]),
            ([0, 0], [True, True]),
            ([1, 0], [False, False]),
            ([1, 0, 1], [False, False, True]),
            ([1, 0, 1, 0], [False, False, True, True]),
            ([1, 1, 1, 1], [False, False, False, True]),
            ([0, 0, 0, 0, 0], [True, True, True, True, True]),
            ([1, 0, 1, 0, 1], [False, False, True, True, False]),
            ([1, 1, 0, 0, 1], [False, False, False, False, True]),
            ([1, 0, 1, 1, 0, 1], [False, False, True, False, False, True]),
            ([0, 1, 0, 1, 0, 0], [True, False, False, True, True, True]),
            ([1, 1, 1, 1, 0, 0, 0], [False, False, False, True, True, True, True]),
            ([1, 1, 1, 0, 1, 1, 1], [False, False, False, False, False, False, False]),
            ([0, 1, 1, 0, 0, 1, 0], [True, False, False, False, False, True, True]),
            ([1, 0, 0, 0, 1, 1, 0], [False, False, False, False, False, True, True]),
        ],
    )
    def test_prefixes_div_by5(self, nums: list[int], expected: list[bool]):
        result = run_prefixes_div_by5(Solution, nums)
        assert_prefixes_div_by5(result, expected)
