import pytest

from leetcode_py import logged_test

from .helpers import assert_largest_vals_from_labels, run_largest_vals_from_labels
from .solution import Solution


class TestLargestValuesFromLabels:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "values, labels, num_wanted, use_limit, expected",
        [
            ([5, 4, 3, 2, 1], [1, 1, 2, 2, 3], 3, 1, 9),
            ([5, 4, 3, 2, 1], [1, 3, 3, 3, 2], 3, 2, 12),
            ([9, 8, 8, 7, 6], [0, 0, 0, 1, 1], 3, 1, 16),
            ([0], [0], 1, 1, 0),
            ([20000], [20000], 1, 1, 20000),
            ([0, 0, 0], [1, 2, 3], 2, 1, 0),
            ([1, 2, 3, 4], [7, 7, 7, 7], 4, 1, 4),
            ([1, 2, 3, 4], [7, 7, 7, 7], 4, 4, 10),
            ([1, 2, 3, 4], [1, 2, 3, 4], 1, 4, 4),
            ([1, 2, 3, 4], [1, 2, 3, 4], 4, 1, 10),
            ([5, 5, 5, 5, 5], [1, 1, 2, 2, 2], 4, 2, 20),
            ([3, 9, 1, 9, 4, 9], [2, 2, 5, 2, 5, 2], 4, 2, 23),
            ([20000, 19999, 20000, 0], [0, 0, 20000, 20000], 3, 1, 40000),
            ([28, 9, 25, 23, 43, 14], [0, 0, 3, 0, 2, 2], 4, 3, 119),
            ([39, 7, 29, 34, 33, 39, 37, 20], [1, 2, 1, 2, 0, 0, 2, 2], 8, 1, 115),
            ([7, 9, 32, 45, 24, 19, 30, 44, 28], [1, 2, 0, 2, 3, 3, 0, 3, 0], 9, 1, 128),
            ([32, 45, 22, 29, 37, 30, 36, 39, 37, 24], [3, 0, 0, 2, 0, 2, 1, 1, 2, 3], 2, 2, 84),
            (
                [29, 6, 41, 10, 5, 40, 30, 21, 27, 31, 44, 16],
                [0, 2, 3, 2, 0, 0, 1, 2, 3, 2, 1, 0],
                3,
                3,
                125,
            ),
        ],
    )
    def test_largest_vals_from_labels(
        self, values: list[int], labels: list[int], num_wanted: int, use_limit: int, expected: int
    ):
        result = run_largest_vals_from_labels(Solution, values, labels, num_wanted, use_limit)
        assert_largest_vals_from_labels(result, expected)
