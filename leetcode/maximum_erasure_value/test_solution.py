import pytest

from leetcode_py import logged_test

from .helpers import assert_maximum_unique_subarray, run_maximum_unique_subarray
from .solution import Solution


class TestMaximumErasureValue:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([4, 2, 4, 5, 6], 17),
            ([5, 2, 1, 2, 5, 2, 1, 2, 5], 8),
            ([1], 1),
            ([10000], 10000),
            ([7, 7, 7, 7], 7),
            ([1, 2, 3, 4, 5], 15),
            ([5, 4, 3, 2, 1, 1], 15),
            ([1, 1, 2, 3, 4], 10),
            ([100, 1, 100, 2], 103),
            ([10000, 1, 1, 9999, 2], 10002),
            ([3, 1, 2, 3, 4, 1], 10),
            ([1, 5, 4, 5, 1, 1, 1, 3, 3, 4], 10),
            ([8, 5, 3, 4, 5, 6, 5, 4, 7, 4, 7, 8, 7, 1, 7], 22),
            ([5, 5, 1, 2, 4, 7, 5, 1, 7, 7, 10, 3, 3, 4, 5, 9, 1, 2, 9, 8], 24),
            (
                [
                    13,
                    23,
                    8,
                    17,
                    2,
                    9,
                    28,
                    14,
                    21,
                    27,
                    9,
                    23,
                    17,
                    1,
                    28,
                    13,
                    24,
                    30,
                    25,
                    7,
                    10,
                    7,
                    7,
                    7,
                    21,
                ],
                249,
            ),
        ],
    )
    def test_maximum_unique_subarray(self, nums: list[int], expected: int):
        result = run_maximum_unique_subarray(Solution, nums)
        assert_maximum_unique_subarray(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([10000] * 100000, 10000),
            (list(range(1, 10001)) * 10, 50005000),
            ([1] * 90000 + list(range(1, 10001)), 50005000),
            ([i % 2 + 1 for i in range(100000)], 3),
        ],
    )
    def test_maximum_unique_subarray_near_limits(self, nums: list[int], expected: int):
        result = run_maximum_unique_subarray(Solution, nums)
        assert_maximum_unique_subarray(result, expected)
