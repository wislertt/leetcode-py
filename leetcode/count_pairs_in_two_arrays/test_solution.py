import pytest

from leetcode_py import logged_test

from .helpers import assert_count_pairs, run_count_pairs
from .solution import Solution


class TestCountPairsInTwoArrays:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums1, nums2, expected",
        [
            ([2, 1, 2, 1], [1, 2, 1, 2], 1),
            ([1, 10, 6, 2], [1, 4, 1, 5], 5),
            ([1], [1], 0),
            ([100000], [1], 0),
            ([2, 2], [1, 1], 1),
            ([3, 1], [1, 3], 0),
            ([4, 1], [1, 3], 1),
            ([5, 5, 5, 5], [5, 5, 5, 5], 0),
            ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1], 4),
            ([10, 20, 30, 40], [1, 2, 3, 4], 6),
            ([1, 1, 1], [100000, 100000, 100000], 0),
            ([100000, 1, 1], [1, 100000, 2], 1),
            ([4, 1, 1, 3, 3, 5], [1, 4, 1, 4, 3, 1], 8),
            ([5, 5, 10, 9, 1, 7, 8, 5, 9], [4, 5, 1, 8, 4, 6, 8, 9, 6], 22),
            (
                [17, 19, 11, 10, 15, 9, 7, 11, 10, 11, 20, 17, 11, 3, 7],
                [11, 8, 18, 3, 19, 17, 9, 14, 18, 4, 10, 18, 20, 16, 7],
                43,
            ),
            (
                [
                    60238,
                    12797,
                    52024,
                    82059,
                    8899,
                    24453,
                    25444,
                    13548,
                    6666,
                    56931,
                    32695,
                    48544,
                    61942,
                    10512,
                    68444,
                    26648,
                    8990,
                    27367,
                    4466,
                    84048,
                    93039,
                    10069,
                    40119,
                    10515,
                    3769,
                ],
                [
                    42142,
                    58211,
                    86392,
                    85214,
                    11931,
                    92952,
                    54566,
                    49947,
                    43170,
                    60722,
                    51788,
                    5837,
                    11152,
                    36093,
                    16584,
                    64903,
                    53308,
                    9195,
                    73571,
                    97469,
                    8619,
                    40884,
                    11935,
                    87650,
                    11481,
                ],
                99,
            ),
        ],
    )
    def test_count_pairs(self, nums1: list[int], nums2: list[int], expected: int):
        result = run_count_pairs(Solution, nums1, nums2)
        assert_count_pairs(result, expected)

    @pytest.mark.parametrize(
        "nums1, nums2, expected",
        [
            ([100000] * 100000, [1] * 100000, 4999950000),
            ([1] * 100000, [1] * 100000, 0),
            ([100000] * 50000 + [1] * 50000, [1] * 50000 + [100000] * 50000, 1249975000),
            (list(range(1, 100001)), [50000] * 100000, 2500000000),
        ],
    )
    def test_count_pairs_near_limits(self, nums1: list[int], nums2: list[int], expected: int):
        result = run_count_pairs(Solution, nums1, nums2)
        assert_count_pairs(result, expected)
