import pytest

from leetcode_py import logged_test

from .helpers import assert_rearrange_barcodes, run_rearrange_barcodes
from .solution import Solution


class TestDistantBarcodes:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "barcodes, expected",
        [
            ([1, 1, 1, 2, 2, 2], [2, 1, 2, 1, 2, 1]),
            ([1, 1, 1, 1, 2, 2, 3, 3], [1, 3, 1, 3, 1, 2, 1, 2]),
            ([1], [1]),
            ([10000], [10000]),
            ([1, 2], [1, 2]),
            ([7, 7, 3], [7, 3, 7]),
            ([3, 7, 7], [7, 3, 7]),
            ([1, 2, 2, 2, 3], [2, 1, 2, 3, 2]),
            ([5, 5, 5, 5, 1, 2, 3], [5, 1, 5, 2, 5, 3, 5]),
            ([1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6]),
            ([6, 5, 4, 3, 2, 1], [1, 2, 3, 4, 5, 6]),
            ([2, 2, 1, 1, 3, 3], [1, 2, 3, 1, 2, 3]),
            ([1, 1, 2, 2, 2, 2, 3, 3], [2, 1, 2, 3, 2, 1, 2, 3]),
            ([10000, 1, 10000, 1, 10000], [10000, 1, 10000, 1, 10000]),
            ([1, 2, 3, 3, 3, 3, 3, 4, 5], [3, 1, 3, 2, 3, 4, 3, 5, 3]),
            ([9, 9, 9, 8, 8, 8, 7, 7, 7, 6], [7, 8, 9, 7, 8, 9, 6, 7, 8, 9]),
            ([5, 1, 5, 5, 2, 2, 3, 4, 5, 3, 5], [5, 2, 5, 3, 5, 1, 5, 2, 3, 4, 5]),
            ([2, 2, 2, 2, 3, 4, 4, 3, 1, 1], [2, 1, 2, 3, 2, 4, 1, 2, 3, 4]),
            (
                [4, 5, 2, 5, 5, 3, 4, 4, 4, 3, 4, 3, 4, 3, 4, 2, 5, 5, 1, 2],
                [4, 5, 4, 3, 4, 5, 4, 2, 3, 4, 5, 2, 3, 4, 5, 1, 2, 3, 4, 5],
            ),
            (
                [1, 2, 5, 3, 3, 5, 4, 1, 3, 1, 5, 2, 1, 5],
                [1, 5, 1, 3, 5, 1, 2, 3, 5, 1, 2, 3, 4, 5],
            ),
        ],
    )
    def test_rearrange_barcodes(self, barcodes: list[int], expected: list[int]):
        result = run_rearrange_barcodes(Solution, barcodes)
        assert_rearrange_barcodes(result, expected)
