import pytest

from leetcode_py import logged_test

from .helpers import assert_widest_pair_of_indices, run_widest_pair_of_indices
from .solution import Solution


class TestWidestPairOfIndicesWithEqualRangeSum:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums1, nums2, expected",
        [
            ([1, 1, 0, 1], [0, 1, 1, 0], 3),
            ([0, 1], [1, 1], 1),
            ([0], [1], 0),
            ([1], [1], 1),
            ([0], [0], 1),
            ([1], [0], 0),
            ([1, 1, 1], [0, 0, 0], 0),
            ([1, 0], [0, 1], 2),
            ([1, 0, 1, 0, 1], [1, 0, 1, 0, 1], 5),
            ([1, 1, 0, 0], [0, 0, 1, 1], 4),
            ([1, 0, 0, 0], [0, 0, 0, 0], 3),
            ([0, 0, 0, 1], [0, 0, 0, 0], 3),
            ([0, 0, 1, 1, 1], [1, 1, 0, 0, 0], 4),
            ([0, 0, 0, 1, 1, 1], [0, 1, 1, 1, 0, 1], 4),
            ([0, 0, 1, 0, 0, 1, 1, 1], [0, 1, 1, 1, 0, 1, 1, 0], 6),
            ([0, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0], [1, 1, 1, 1, 0, 1, 0, 0, 1, 1, 1, 0], 7),
        ],
    )
    def test_widest_pair_of_indices(self, nums1: list[int], nums2: list[int], expected: int):
        result = run_widest_pair_of_indices(Solution, nums1, nums2)
        assert_widest_pair_of_indices(result, expected)

    @pytest.mark.parametrize(
        "nums1, nums2, expected",
        [
            ([1] * 100000, [1] * 100000, 100000),
            ([1] * 100000, [0] * 100000, 0),
            ([1] * 50000 + [0] * 50000, [0] * 50000 + [1] * 50000, 100000),
            ([1] + [0] * 99999, [0] * 100000, 99999),
        ],
    )
    def test_widest_pair_of_indices_near_limits(
        self, nums1: list[int], nums2: list[int], expected: int
    ):
        result = run_widest_pair_of_indices(Solution, nums1, nums2)
        assert_widest_pair_of_indices(result, expected)
