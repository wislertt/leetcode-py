import pytest

from leetcode_py import logged_test

from .helpers import assert_min_wasted_space, run_min_wasted_space
from .solution import Solution


class TestMinimumSpaceWastedFromPackaging:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "packages, boxes, expected",
        [
            ([2, 3, 5], [[4, 8], [2, 8]], 6),
            ([2, 3, 5], [[1, 4], [2, 3], [3, 4]], -1),
            ([3, 5, 8, 10, 11, 12], [[12], [11, 9], [10, 5, 14]], 9),
            ([1], [[1]], 0),
            ([2], [[1]], -1),
            ([1], [[100000]], 99999),
            ([5, 5, 5, 5], [[5], [6]], 0),
            ([1, 2, 3, 4], [[4, 3, 2, 1]], 0),
            ([4, 3, 2, 1], [[4]], 6),
            ([7, 1, 7, 1], [[8], [1, 7], [2, 9]], 0),
            ([3, 6, 9], [[9, 1, 2], [3, 6, 8]], 9),
            ([10, 10, 20], [[100, 15, 25], [20], [11, 19]], 15),
            ([5, 10, 4, 1, 9], [[7], [1, 7, 4], [2]], -1),
            ([4, 12, 12, 17, 19, 17, 11, 8], [[24], [5, 16, 8], [14, 11, 4], [15]], 92),
            (
                [3, 13, 7, 18, 21, 12, 27, 19, 26, 29],
                [[30, 8, 29, 18], [20, 10, 4, 12], [27, 7, 20], [26, 28], [7]],
                40,
            ),
            (
                [39, 44, 17, 27, 30, 28, 28, 36, 11, 31, 28, 45, 12, 16, 33],
                [[47, 27], [33], [14, 24, 17], [52, 38, 23], [45, 17, 14, 39], [5, 50, 7, 11]],
                78,
            ),
        ],
    )
    def test_min_wasted_space(self, packages: list[int], boxes: list[list[int]], expected: int):
        result = run_min_wasted_space(Solution, packages, boxes)
        assert_min_wasted_space(result, expected)

    @pytest.mark.parametrize(
        "packages, boxes, expected",
        [
            pytest.param([1] * 100000, [[100000]], 999899937, id="all-small-one-huge-box"),
            pytest.param(list(range(1, 100001)), [list(range(1, 100001))], 0, id="exact-fit"),
            pytest.param(list(range(100000, 0, -1)), [[100000]], 999949972, id="reversed-one-box"),
            pytest.param([1] * 100000, [[i] for i in range(1, 100001)], 0, id="many-suppliers"),
            pytest.param(
                [100000] * 100000,
                [[i] for i in range(1, 100000)] + [[100000]],
                0,
                id="last-supplier",
            ),
            pytest.param(
                list(range(1, 100001)),
                [[i] for i in range(1, 100001)],
                999949972,
                id="one-fitting-supplier",
            ),
        ],
    )
    def test_min_wasted_space_near_limits(
        self, packages: list[int], boxes: list[list[int]], expected: int
    ):
        result = run_min_wasted_space(Solution, packages, boxes)
        assert_min_wasted_space(result, expected)
