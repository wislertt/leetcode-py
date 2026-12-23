import pytest

from leetcode_py import logged_test

from .helpers import assert_num_triplets, run_num_triplets
from .solution import Solution


class TestNumberOfWaysWhereSquareOfNumberIsEqualToProductOfTwoNumbers:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums1, nums2, expected",
        [
            ([7, 4], [5, 2, 8, 9], 1),
            ([1, 1], [1, 1, 1], 9),
            ([7, 7, 8, 3], [1, 2, 9, 7], 2),
            ([1], [1], 0),
            ([1], [1, 1], 1),
            ([2], [1, 4], 1),
            ([4], [4, 4], 1),
            ([3], [5, 7], 0),
            ([100000], [100000, 100000], 1),
            ([100000], [99999, 100000], 0),
            ([6], [2, 3, 4, 9, 12, 18, 36, 1], 4),
            ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5], 2),
            ([2, 4, 4, 8, 8], [4, 4, 16, 2], 12),
            ([3, 3, 2, 2, 4, 1], [2, 1, 4, 3, 3, 2], 12),
            ([4, 6, 6, 3, 2, 7, 8, 3, 5, 8], [5, 3, 4, 7, 5, 3, 5, 8, 8, 8], 18),
            (
                [6, 12, 6, 9, 5, 10, 8, 6, 1, 5, 8, 6, 6, 4, 4, 12, 7, 6, 2, 8],
                [4, 12, 5, 4, 2, 4, 8, 11, 8, 3, 4, 8, 10, 6, 1, 2, 4, 10, 1, 4],
                129,
            ),
            (
                [
                    5,
                    1,
                    12,
                    19,
                    20,
                    6,
                    17,
                    3,
                    10,
                    17,
                    9,
                    20,
                    20,
                    5,
                    7,
                    13,
                    7,
                    9,
                    3,
                    15,
                    18,
                    8,
                    19,
                    10,
                    20,
                    10,
                    6,
                    1,
                    6,
                    9,
                    14,
                    20,
                    20,
                    14,
                    10,
                    16,
                    11,
                    12,
                    13,
                    10,
                ],
                [
                    11,
                    12,
                    14,
                    9,
                    15,
                    18,
                    16,
                    14,
                    20,
                    17,
                    14,
                    4,
                    16,
                    4,
                    16,
                    16,
                    10,
                    11,
                    5,
                    8,
                    13,
                    12,
                    12,
                    7,
                    17,
                    17,
                    16,
                    3,
                    16,
                    12,
                    17,
                    3,
                    6,
                    2,
                    15,
                    15,
                    14,
                    6,
                    9,
                    3,
                ],
                274,
            ),
        ],
    )
    def test_num_triplets(self, nums1: list[int], nums2: list[int], expected: int):
        result = run_num_triplets(Solution, nums1, nums2)
        assert_num_triplets(result, expected)

    @pytest.mark.parametrize(
        "nums1, nums2, expected",
        [
            ([1] * 1000, [1] * 1000, 999000000),
            ([100000] * 1000, [100000] * 1000, 999000000),
            ([100000] * 1000, [99999] * 1000, 0),
            (list(range(1, 1001)), [100000] * 1000, 0),
        ],
    )
    def test_num_triplets_near_limits(self, nums1: list[int], nums2: list[int], expected: int):
        result = run_num_triplets(Solution, nums1, nums2)
        assert_num_triplets(result, expected)
