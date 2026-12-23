import pytest

from leetcode_py import logged_test

from .helpers import assert_element_in_nums, run_element_in_nums
from .solution import Solution


class TestElementsInArrayAfterRemovingAndReplacingElements:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, queries, expected",
        [
            ([0, 1, 2], [[0, 2], [2, 0], [3, 2], [5, 0]], [2, 2, -1, 0]),
            ([2], [[0, 0], [1, 0], [2, 0], [3, 0]], [2, -1, 2, -1]),
            ([0], [[100000, 0]], [0]),
            ([100], [[99999, 0]], [-1]),
            (
                [1, 2],
                [[0, 1], [1, 0], [1, 1], [2, 0], [3, 0], [3, 1], [4, 1]],
                [2, 2, -1, -1, 1, -1, 2],
            ),
            ([5, 5, 5], [[1, 1], [1, 2], [4, 0], [4, 1]], [5, -1, 5, -1]),
            (
                [1, 2, 3, 4, 5],
                [[0, 4], [4, 0], [5, 0], [6, 0], [6, 1], [9, 3], [9, 4], [10, 4]],
                [5, 5, -1, 1, -1, 4, -1, 5],
            ),
            ([9, 8, 7, 6], [[4, 0], [8, 3], [7, 2], [7, 3], [12, 0]], [-1, 6, 7, -1, -1]),
            (
                [10, 20, 30, 40, 50, 60],
                [[100000, 5], [99999, 0], [13, 1], [11, 4], [11, 5]],
                [-1, 40, 30, 50, -1],
            ),
            (
                [1, 32, 33],
                [[17, 2], [5, 1], [17, 2], [17, 0], [9, 0], [17, 2]],
                [-1, 32, -1, 1, -1, -1],
            ),
            (
                [47, 16, 14, 54],
                [[17, 0], [15, 2], [14, 2], [16, 3], [12, 2], [9, 0]],
                [16, 14, -1, 54, -1, 16],
            ),
            (
                [67, 3, 88, 65, 26, 55, 8],
                [[32, 5], [35, 1], [34, 5], [20, 5], [30, 5], [28, 4]],
                [-1, -1, -1, -1, -1, 26],
            ),
            (
                [74, 79, 9, 7, 6, 11, 100, 39, 10, 34],
                [[50, 1], [45, 6], [5, 4], [12, 2], [4, 8], [58, 5]],
                [-1, -1, 34, -1, -1, 11],
            ),
        ],
    )
    def test_element_in_nums(self, nums: list[int], queries: list[list[int]], expected: list[int]):
        result = run_element_in_nums(Solution, nums, queries)
        assert_element_in_nums(result, expected)

    @pytest.mark.parametrize(
        "nums, queries, expected",
        [
            ([*range(100)], [[100000, 99]] * 100000, [99] * 100000),
            ([100] * 100, [[99999, 0]] * 100000, [100] * 100000),
            ([7], [[t, 0] for t in range(100000)], [7, -1] * 50000),
        ],
    )
    def test_element_in_nums_near_limits(
        self, nums: list[int], queries: list[list[int]], expected: list[int]
    ):
        result = run_element_in_nums(Solution, nums, queries)
        assert_element_in_nums(result, expected)
