import pytest

from leetcode_py import logged_test

from .helpers import assert_duplicate_zeros, run_duplicate_zeros
from .solution import Solution


class TestDuplicateZeros:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, expected",
        [
            ([1, 0, 2, 3, 0, 4, 5, 0], [1, 0, 0, 2, 3, 0, 0, 4]),
            ([1, 2, 3], [1, 2, 3]),
            ([0], [0]),
            ([9], [9]),
            ([0, 1], [0, 0]),
            ([1, 0], [1, 0]),
            ([0, 0, 0], [0, 0, 0]),
            ([1, 2, 0], [1, 2, 0]),
            ([1, 0, 2], [1, 0, 0]),
            ([0, 1, 2, 3], [0, 0, 1, 2]),
            ([0, 0, 1, 2], [0, 0, 0, 0]),
            ([8, 4, 5, 0, 0, 0, 0, 7], [8, 4, 5, 0, 0, 0, 0, 0]),
            ([1, 5, 2, 0, 6, 8, 0, 6, 0], [1, 5, 2, 0, 0, 6, 8, 0, 0]),
            ([4, 6, 7, 8, 5, 6], [4, 6, 7, 8, 5, 6]),
            ([4, 1, 0, 0, 0, 0, 0, 0, 7, 0], [4, 1, 0, 0, 0, 0, 0, 0, 0, 0]),
            (
                [7, 1, 9, 7, 0, 0, 0, 0, 2, 9, 5, 9, 0, 9, 0],
                [7, 1, 9, 7, 0, 0, 0, 0, 0, 0, 0, 0, 2, 9, 5],
            ),
            (
                [2, 6, 0, 0, 0, 1, 2, 5, 7, 7, 0, 0, 9, 8, 7, 7, 0, 0, 0, 4, 9, 1, 4, 0],
                [2, 6, 0, 0, 0, 0, 0, 0, 1, 2, 5, 7, 7, 0, 0, 0, 0, 9, 8, 7, 7, 0, 0, 0],
            ),
        ],
    )
    def test_duplicate_zeros(self, arr: list[int], expected: list[int]):
        result = run_duplicate_zeros(Solution, arr)
        assert_duplicate_zeros(result, expected)
