import pytest

from leetcode_py import logged_test

from .helpers import assert_arrays_intersection, run_arrays_intersection
from .solution import Solution


class TestIntersectionOfThreeSortedArrays:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr1, arr2, arr3, expected",
        [
            ([1, 2, 3, 4, 5], [1, 2, 5, 7, 9], [1, 3, 4, 5, 8], [1, 5]),
            (
                [197, 418, 523, 876, 1356],
                [501, 880, 1593, 1710, 1870],
                [521, 682, 1337, 1395, 1764],
                [],
            ),
            ([1], [1], [1], [1]),
            ([1], [1], [2], []),
            ([1, 2000], [1, 2000], [1, 2000], [1, 2000]),
            ([2000], [1, 1999, 2000], [2, 2000], [2000]),
            ([1, 2, 3], [4, 5, 6], [7, 8, 9], []),
            ([1, 2, 3], [1, 2, 3], [4, 5, 6], []),
            ([1, 2], [2, 3], [1, 3], []),
            ([5], [1, 2, 3, 4, 5, 6], [3, 4, 5], [5]),
            ([1, 3, 5, 7], [2, 4, 6, 8], [1, 2, 3, 4], []),
            ([3, 6, 8, 9, 14, 15], [3, 4, 7, 9, 10, 15], [2, 5, 8, 9, 11, 15], [9, 15]),
            (
                [1, 3, 4, 6, 7, 12, 14, 15],
                [7, 8, 9, 10, 12, 13, 14, 15],
                [3, 4, 5, 7, 8, 9, 10, 13],
                [7],
            ),
            (
                [1, 2, 3, 5, 6, 7, 8, 9, 10, 14],
                [2, 4, 5, 7, 9, 10, 11, 13, 14, 15],
                [1, 4, 5, 7, 8, 9, 10, 13, 14, 15],
                [5, 7, 9, 10, 14],
            ),
            (
                list(range(1, 1001)),
                list(range(2, 2001, 2)),
                list(range(3, 2001, 3)),
                list(range(6, 1001, 6)),
            ),
            (
                list(range(1001, 2001)),
                list(range(1001, 2001)),
                list(range(1001, 2001)),
                list(range(1001, 2001)),
            ),
            (list(range(1, 1001)), list(range(1001, 2001)), list(range(1, 2001, 2)), []),
        ],
    )
    def test_arrays_intersection(
        self, arr1: list[int], arr2: list[int], arr3: list[int], expected: list[int]
    ):
        result = run_arrays_intersection(Solution, arr1, arr2, arr3)
        assert_arrays_intersection(result, expected)
