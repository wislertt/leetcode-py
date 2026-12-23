import pytest

from leetcode_py import logged_test

from .helpers import assert_is_good_array, run_is_good_array
from .solution import Solution


class TestCheckIfItIsAGoodArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([12, 5, 7, 23], True),
            ([29, 6, 10], True),
            ([3, 6], False),
            ([1], True),
            ([2], False),
            ([1000000000], False),
            ([7, 7, 7], False),
            ([2, 3], True),
            ([6, 10, 15], True),
            ([2, 4, 6, 8, 10], False),
            ([5, 10, 15, 21], True),
            ([999999937, 1000000000], True),
            ([999999999, 999999996], False),
            ([30, 42, 70, 105], True),
            ([4, 6, 9], True),
            ([1000000000, 1000000000, 1], True),
            ([20, 52, 82, 22, 36, 42], False),
            ([40, 102, 116, 98, 102, 34], False),
            ([82, 62, 106, 4, 116, 70], False),
            ([18, 12, 80, 4, 108, 60], False),
        ],
    )
    def test_is_good_array(self, nums: list[int], expected: bool):
        result = run_is_good_array(Solution, nums)
        assert_is_good_array(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([2] * 100000, False),
            ([10**9] * 99999 + [1], True),
            ([2 * i for i in range(1, 100001)], False),
            ([6, 10] * 49999 + [15], True),
        ],
    )
    def test_is_good_array_near_limits(self, nums: list[int], expected: bool):
        result = run_is_good_array(Solution, nums)
        assert_is_good_array(result, expected)
