import pytest

from leetcode_py import logged_test

from .helpers import assert_two_out_of_three, run_two_out_of_three
from .solution import Solution


class TestTwoOutOfThree:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums1, nums2, nums3, expected",
        [
            ([1, 1, 3, 2], [2, 3], [3], [3, 2]),
            ([3, 1], [2, 3], [1, 2], [2, 3, 1]),
            ([1, 2, 2], [4, 3, 3], [5], []),
            ([1], [1], [1], [1]),
            ([1], [2], [3], []),
            ([1], [1], [2], [1]),
            ([1], [2], [1], [1]),
            ([2], [1], [1], [1]),
            ([100], [100], [1], [100]),
            ([5, 5, 5], [6], [7], []),
            ([1, 2, 3], [4, 5, 6], [1, 4, 7], [1, 4]),
            ([10], [2, 8, 4, 3, 3, 10, 10, 6], [4], [4, 10]),
            ([3, 3, 5, 4, 7, 5, 10, 4], [10, 3], [4, 2, 6, 6, 8], [3, 4, 10]),
            ([6, 4, 10], [3, 1, 9, 3, 6, 5, 1], [1, 10, 9, 9, 10, 1, 1], [1, 6, 9, 10]),
            ([2, 1, 4], [10, 3, 1, 4], [3, 3, 9, 6], [1, 3, 4]),
            ([8, 2, 9, 9, 9, 3, 4, 3], [5, 1, 10, 3, 1, 10, 6, 10], [9, 5, 3, 2], [2, 3, 5, 9]),
        ],
    )
    def test_two_out_of_three(
        self, nums1: list[int], nums2: list[int], nums3: list[int], expected: list[int]
    ):
        result = run_two_out_of_three(Solution, nums1, nums2, nums3)
        assert_two_out_of_three(result, expected)

    @pytest.mark.parametrize(
        "nums1, nums2, nums3, expected",
        [
            (list(range(1, 101)), list(range(1, 101)), [1] * 100, list(range(1, 101))),
            ([1] * 100, [2] * 100, [3] * 100, []),
        ],
    )
    def test_two_out_of_three_near_limits(
        self, nums1: list[int], nums2: list[int], nums3: list[int], expected: list[int]
    ):
        result = run_two_out_of_three(Solution, nums1, nums2, nums3)
        assert_two_out_of_three(result, expected)
