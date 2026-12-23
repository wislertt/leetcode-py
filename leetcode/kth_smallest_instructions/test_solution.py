import pytest

from leetcode_py import logged_test

from .helpers import assert_kth_smallest_path, run_kth_smallest_path
from .solution import Solution


class TestKthSmallestInstructions:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "destination, k, expected",
        [
            ([2, 3], 1, "HHHVV"),
            ([2, 3], 2, "HHVHV"),
            ([2, 3], 3, "HHVVH"),
            ([2, 3], 10, "VVHHH"),
            ([1, 1], 1, "HV"),
            ([1, 1], 2, "VH"),
            ([1, 15], 1, "HHHHHHHHHHHHHHHV"),
            ([1, 15], 16, "VHHHHHHHHHHHHHHH"),
            ([15, 1], 1, "HVVVVVVVVVVVVVVV"),
            ([15, 1], 9, "VVVVVVVVHVVVVVVV"),
            ([3, 3], 11, "VHHHVV"),
            ([4, 2], 7, "VHVHVV"),
            ([5, 5], 126, "HVVVVVHHHH"),
            ([5, 5], 127, "VHHHHHVVVV"),
            ([15, 15], 1, "HHHHHHHHHHHHHHHVVVVVVVVVVVVVVV"),
            ([15, 15], 155117520, "VVVVVVVVVVVVVVVHHHHHHHHHHHHHHH"),
            ([15, 15], 77558760, "HVVVVVVVVVVVVVVVHHHHHHHHHHHHHH"),
            ([15, 15], 77558761, "VHHHHHHHHHHHHHHHVVVVVVVVVVVVVV"),
            ([8, 4], 486, "VVVVVVHHVVHH"),
            ([7, 5], 49, "HHVHVHVVVVVH"),
            ([8, 8], 11142, "VVHVHVHVHVHVHVHH"),
            ([2, 6], 13, "HHVHHVHH"),
        ],
    )
    def test_kth_smallest_path(self, destination: list[int], k: int, expected: str):
        result = run_kth_smallest_path(Solution, destination, k)
        assert_kth_smallest_path(result, expected)
