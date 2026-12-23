import pytest

from leetcode_py import logged_test

from .helpers import assert_max_sum_two_no_overlap, run_max_sum_two_no_overlap
from .solution import Solution


class TestMaximumSumOfTwoNonOverlappingSubarrays:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, first_len, second_len, expected",
        [
            ([0, 6, 5, 2, 2, 5, 1, 9, 4], 1, 2, 20),
            ([3, 8, 1, 3, 2, 1, 8, 9, 0], 3, 2, 29),
            ([2, 1, 5, 6, 0, 9, 5, 0, 3, 8], 4, 3, 31),
            ([0, 0], 1, 1, 0),
            ([1000, 1000], 1, 1, 2000),
            ([7, 3, 5], 1, 2, 15),
            ([7, 3, 5], 2, 1, 15),
            ([4, 4, 4, 4, 4, 4], 2, 3, 20),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9], 2, 4, 39),
            ([9, 8, 7, 6, 5, 4, 3, 2, 1], 2, 4, 39),
            ([1, 10, 10, 10, 1, 1], 3, 1, 31),
            ([0, 0, 1000, 0, 0, 1000, 0, 0], 1, 1, 2000),
            ([10, 1, 1, 1, 9, 9, 9], 3, 1, 37),
            ([9, 9, 9, 1, 1, 1, 10], 3, 1, 37),
            ([5, 0, 0, 0, 0, 0, 0, 5], 4, 4, 10),
            ([18, 17, 1, 1, 10, 10, 1, 11, 20, 8, 14, 12], 5, 2, 100),
            ([58, 40, 7, 61, 23, 1, 23, 25, 73, 89, 74, 4, 73, 91, 96], 3, 6, 548),
            (
                [
                    770,
                    976,
                    215,
                    707,
                    14,
                    625,
                    341,
                    33,
                    482,
                    169,
                    542,
                    110,
                    643,
                    578,
                    481,
                    917,
                    725,
                    601,
                ],
                1,
                9,
                5742,
            ),
            (
                [
                    421,
                    169,
                    358,
                    784,
                    676,
                    365,
                    193,
                    955,
                    602,
                    369,
                    482,
                    383,
                    861,
                    800,
                    51,
                    478,
                    118,
                    255,
                    866,
                    286,
                ],
                7,
                7,
                7418,
            ),
        ],
    )
    def test_max_sum_two_no_overlap(
        self, nums: list[int], first_len: int, second_len: int, expected: int
    ):
        result = run_max_sum_two_no_overlap(Solution, nums, first_len, second_len)
        assert_max_sum_two_no_overlap(result, expected)
