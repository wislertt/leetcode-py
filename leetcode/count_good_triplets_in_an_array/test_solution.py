import pytest

from leetcode_py import logged_test

from .helpers import assert_good_triplets, run_good_triplets
from .solution import Solution


class TestCountGoodTripletsInAnArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums1, nums2, expected",
        [
            ([2, 0, 1, 3], [0, 1, 2, 3], 1),
            ([4, 0, 1, 3, 2], [4, 1, 0, 2, 3], 4),
            ([0, 1, 2], [0, 1, 2], 1),
            ([0, 1, 2], [2, 1, 0], 0),
            ([2, 1, 0], [2, 1, 0], 1),
            ([0, 1, 2], [1, 0, 2], 0),
            ([0, 1, 2, 3, 4], [0, 1, 2, 3, 4], 10),
            ([0, 1, 2, 3, 4], [4, 3, 2, 1, 0], 0),
            ([2, 1, 3, 0], [1, 2, 0, 3], 0),
            ([2, 5, 3, 0, 4, 1], [5, 1, 0, 3, 4, 2], 2),
            ([1, 0, 2, 3, 6, 4, 5], [4, 5, 1, 6, 3, 2, 0], 0),
            ([1, 0, 6, 7, 3, 5, 4, 2], [1, 0, 3, 6, 2, 5, 7, 4], 27),
            ([7, 6, 4, 3, 1, 8, 0, 5, 9, 2], [5, 8, 9, 7, 0, 6, 1, 3, 2, 4], 12),
            ([6, 0, 3, 7, 4, 2, 11, 1, 5, 10, 8, 9], [3, 6, 8, 11, 2, 0, 5, 7, 9, 10, 1, 4], 46),
        ],
    )
    def test_good_triplets(self, nums1: list[int], nums2: list[int], expected: int):
        result = run_good_triplets(Solution, nums1, nums2)
        assert_good_triplets(result, expected)

    @pytest.mark.parametrize(
        "nums1, nums2, expected",
        [
            (list(range(100000)), list(range(100000)), 166661666700000),
            (list(range(100000)), list(range(99999, -1, -1)), 0),
            (list(range(100000)), [*range(1, 100000), 0], 166656666849999),
        ],
    )
    def test_good_triplets_near_limits(self, nums1: list[int], nums2: list[int], expected: int):
        result = run_good_triplets(Solution, nums1, nums2)
        assert_good_triplets(result, expected)
