import pytest

from leetcode_py import logged_test

from .helpers import assert_count_pairs, run_count_pairs
from .solution import Solution


class TestCountArrayPairsDivisibleByK:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([1, 2, 3, 4, 5], 2, 7),
            ([1, 2, 3, 4], 5, 0),
            ([7], 7, 0),
            ([2, 3], 6, 1),
            ([1, 1, 1, 1], 1, 6),
            ([5, 5, 5, 5], 5, 6),
            ([2, 2, 2, 2], 4, 6),
            ([1, 1, 1, 12], 12, 3),
            ([100000, 100000], 100000, 1),
            ([99999, 100000, 1], 99991, 0),
            ([99991, 1, 2, 99991], 99991, 5),
            ([2, 4, 8, 16, 32, 64], 64, 11),
            ([6, 10, 15, 30, 7, 11], 30, 8),
            ([33, 31, 7, 46, 13, 46, 3, 17], 6, 4),
            ([1, 1, 48, 42, 46, 45, 42, 37, 2, 50, 40, 18, 25, 45, 11], 12, 31),
            (
                [
                    27,
                    36,
                    38,
                    1,
                    24,
                    43,
                    27,
                    22,
                    15,
                    1,
                    35,
                    1,
                    33,
                    9,
                    4,
                    19,
                    4,
                    42,
                    31,
                    29,
                    8,
                    17,
                    19,
                    3,
                    38,
                ],
                36,
                40,
            ),
            (
                [
                    1,
                    17,
                    37,
                    49,
                    39,
                    38,
                    12,
                    43,
                    5,
                    34,
                    31,
                    30,
                    40,
                    45,
                    23,
                    27,
                    48,
                    19,
                    9,
                    31,
                    50,
                    27,
                    47,
                    30,
                    34,
                    19,
                    23,
                    38,
                    31,
                    42,
                    9,
                    10,
                    22,
                    48,
                    17,
                    7,
                    19,
                    5,
                    20,
                    4,
                ],
                60,
                67,
            ),
        ],
    )
    def test_count_pairs(self, nums: list[int], k: int, expected: int):
        result = run_count_pairs(Solution, nums, k)
        assert_count_pairs(result, expected)

    @pytest.mark.parametrize(
        "nums, k, expected",
        [
            ([100000] * 100000, 100000, 4999950000),
            ([1] * 100000, 100000, 0),
            (list(range(1, 100001)), 1, 4999950000),
            (list(range(1, 100001)), 2, 3749975000),
        ],
    )
    def test_count_pairs_near_limits(self, nums: list[int], k: int, expected: int):
        result = run_count_pairs(Solution, nums, k)
        assert_count_pairs(result, expected)
