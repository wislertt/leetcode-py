import pytest

from leetcode_py import logged_test

from .helpers import assert_recover_array, run_recover_array
from .solution import Solution


class TestRecoverTheOriginalArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([2, 10, 6, 4, 8, 12], [3, 7, 11]),
            ([1, 1, 3, 3], [2, 2]),
            ([5, 435], [220]),
            ([1, 3], [2]),
            ([1, 999999999], [500000000]),
            ([1, 2, 3, 4], [2, 3]),
            ([3, 1, 3, 1, 5, 7], [2, 2, 6]),
            ([11, 6, 1, 16], [6, 11]),
            ([4, 4, 4, 4, 8, 8, 8, 8], [6, 6, 6, 6]),
            ([1, 2, 3, 4, 5, 6, 7, 8], [2, 3, 6, 7]),
            ([46, 43, 35, 47, 50, 31], [33, 45, 48]),
            ([29, 35, 57, 41, 63, 47, 40, 35, 41, 46], [32, 38, 43, 44, 60]),
            (
                [30, 43, 44, 58, 37, 31, 19, 31, 31, 19, 42, 54, 56, 18, 25, 46],
                [24, 25, 25, 31, 37, 48, 50, 52],
            ),
            (
                [
                    17,
                    11,
                    18,
                    35,
                    69,
                    72,
                    42,
                    40,
                    37,
                    44,
                    26,
                    67,
                    40,
                    14,
                    52,
                    43,
                    14,
                    66,
                    61,
                    40,
                    68,
                    43,
                    46,
                    41,
                ],
                [24, 27, 27, 30, 31, 39, 48, 53, 54, 55, 56, 59],
            ),
        ],
    )
    def test_recover_array(self, nums: list[int], expected: list[int]):
        result = run_recover_array(Solution, nums)
        assert_recover_array(result, expected, nums)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([1] * 1000 + [999999999] * 1000, [500000000] * 1000),
            ([*range(1, 2001)], [v for i in range(1, 2001, 4) for v in (i + 1, i + 2)]),
            ([10**9 - 2] * 1000 + [10**9] * 1000, [999999999] * 1000),
        ],
    )
    def test_recover_array_near_limits(self, nums: list[int], expected: list[int]):
        result = run_recover_array(Solution, nums)
        assert_recover_array(result, expected, nums)
