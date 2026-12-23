import pytest

from leetcode_py import logged_test

from .helpers import assert_number_of_good_subsets, run_number_of_good_subsets
from .solution import Solution


class TestTheNumberOfGoodSubsets:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([1, 2, 3, 4], 6),
            ([4, 2, 3, 15], 5),
            ([1], 0),
            ([2], 1),
            ([30], 1),
            ([4], 0),
            ([1, 1, 1], 0),
            ([4, 8, 9, 12, 16], 0),
            ([2, 2], 2),
            ([1, 1, 2], 4),
            ([2, 3, 5, 7, 11, 13, 17, 19, 23, 29], 1023),
            ([6, 10, 15], 3),
            ([30, 7, 7, 1], 10),
            (
                [
                    1,
                    2,
                    3,
                    4,
                    5,
                    6,
                    7,
                    8,
                    9,
                    10,
                    11,
                    12,
                    13,
                    14,
                    15,
                    16,
                    17,
                    18,
                    19,
                    20,
                    21,
                    22,
                    23,
                    24,
                    25,
                    26,
                    27,
                    28,
                    29,
                    30,
                ],
                6654,
            ),
            ([16, 15, 21, 10, 23, 14], 13),
            ([12, 20, 6, 1, 11, 10, 9, 11, 29], 34),
            ([10, 30, 24, 25, 24, 2, 11, 19, 28, 30, 1, 1], 76),
            ([3, 13, 17, 17, 17, 27, 23, 17, 6, 18, 22, 27, 24, 22], 139),
        ],
    )
    def test_number_of_good_subsets(self, nums: list[int], expected: int):
        result = run_number_of_good_subsets(Solution, nums)
        assert_number_of_good_subsets(result, expected)

    @pytest.mark.parametrize(
        "nums, expected",
        [
            ([2] * 100000, 100000),
            ([1] * 100000, 0),
            ([1] * 99999 + [2], 303861760),
            ([30] * 100000, 100000),
            (list(range(1, 31)) * 3333, 142530352),
        ],
    )
    def test_number_of_good_subsets_near_limits(self, nums: list[int], expected: int):
        result = run_number_of_good_subsets(Solution, nums)
        assert_number_of_good_subsets(result, expected)
