import pytest

from leetcode_py import logged_test

from .helpers import assert_num_of_ways, run_num_of_ways
from .solution import Solution


class TestNumberOfWaysToReorderArrayToGetSameBST:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([2, 1, 3], 1),
            ([3, 4, 5, 1, 2], 5),
            ([1, 2, 3], 0),
            ([1], 0),
            ([1, 2], 0),
            ([2, 1], 0),
            ([3, 2, 1], 0),
            ([4, 2, 6, 1, 3, 5, 7], 79),
            ([3, 1, 2, 5, 4], 5),
            ([4, 5, 1, 2, 3], 3),
            ([1, 2, 3, 6, 4, 5], 0),
            ([7, 4, 3, 6, 2, 5, 1], 9),
            ([7, 2, 5, 8, 6, 4, 1, 3], 104),
            ([3, 11, 10, 2, 8, 9, 12, 1, 7, 13, 15, 6, 4, 5, 14], 150149),
            (
                [
                    18,
                    7,
                    25,
                    14,
                    10,
                    11,
                    28,
                    23,
                    27,
                    29,
                    30,
                    13,
                    15,
                    1,
                    3,
                    9,
                    21,
                    2,
                    8,
                    6,
                    16,
                    20,
                    19,
                    12,
                    4,
                    24,
                    17,
                    22,
                    5,
                    26,
                ],
                829955988,
            ),
            (
                [
                    60,
                    48,
                    1,
                    46,
                    3,
                    29,
                    14,
                    50,
                    28,
                    57,
                    43,
                    55,
                    45,
                    49,
                    35,
                    59,
                    36,
                    19,
                    32,
                    31,
                    54,
                    22,
                    53,
                    15,
                    26,
                    33,
                    44,
                    2,
                    10,
                    39,
                    7,
                    13,
                    11,
                    23,
                    41,
                    40,
                    17,
                    18,
                    4,
                    38,
                    20,
                    47,
                    16,
                    24,
                    8,
                    52,
                    9,
                    25,
                    30,
                    21,
                    51,
                    42,
                    58,
                    12,
                    6,
                    5,
                    56,
                    37,
                    34,
                    27,
                ],
                204938491,
            ),
        ],
    )
    def test_num_of_ways(self, nums: list[int], expected: int):
        result = run_num_of_ways(Solution, nums)
        assert_num_of_ways(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            (list(range(1, 1001)), 0),
            (list(range(1000, 0, -1)), 0),
            ([500, *range(499, 0, -1), *range(501, 1001)], 579917917),
            (sorted(range(1, 1001), key=lambda x: (-(x & -x), x)), 282145074),
            ([1 + i * 617 % 1000 for i in range(1000)], 641157174),
        ],
    )
    def test_num_of_ways_near_limits(self, nums: list[int], expected: int):
        result = run_num_of_ways(Solution, nums)
        assert_num_of_ways(result, expected)
