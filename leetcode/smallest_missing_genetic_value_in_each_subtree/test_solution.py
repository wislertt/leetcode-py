import pytest

from leetcode_py import logged_test

from .helpers import assert_smallest_missing_value_subtree, run_smallest_missing_value_subtree
from .solution import Solution


class TestSmallestMissingGeneticValueInEachSubtree:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "parents, nums, expected",
        [
            ([-1, 0, 0, 2], [1, 2, 3, 4], [5, 1, 1, 1]),
            ([-1, 0, 1, 0, 3, 3], [5, 4, 6, 2, 1, 3], [7, 1, 1, 4, 2, 1]),
            ([-1, 2, 3, 0, 2, 4, 1], [2, 3, 4, 5, 6, 7, 8], [1, 1, 1, 1, 1, 1, 1]),
            ([-1, 0], [1, 2], [3, 1]),
            ([-1, 0], [2, 1], [3, 2]),
            ([-1, 0], [100000, 99999], [1, 1]),
            ([-1, 0, 1, 2, 3], [1, 2, 3, 4, 5], [6, 1, 1, 1, 1]),
            ([-1, 0, 1, 2, 3], [5, 4, 3, 2, 1], [6, 5, 4, 3, 2]),
            ([-1, 0, 0, 0, 0], [3, 1, 2, 4, 5], [6, 2, 1, 1, 1]),
            ([-1, 2, 0], [2, 1, 3], [4, 2, 2]),
            ([-1, 0, 0, 1, 1, 2, 2], [4, 2, 6, 1, 3, 5, 7], [8, 4, 1, 2, 1, 1, 1]),
            ([-1, 0, 0, 2, 1, 0], [7, 3, 4, 2, 6, 5], [1, 1, 1, 1, 1, 1]),
            ([-1, 0, 4, 5, 5, 0, 1, 3], [9, 1, 8, 3, 6, 4, 7, 5], [2, 2, 1, 1, 1, 1, 1, 1]),
            (
                [-1, 4, 3, 0, 9, 1, 7, 3, 0, 0],
                [2, 11, 8, 6, 9, 4, 1, 3, 7, 5],
                [10, 1, 1, 2, 1, 1, 2, 2, 1, 1],
            ),
        ],
    )
    def test_smallest_missing_value_subtree(
        self, parents: list[int], nums: list[int], expected: list[int]
    ):
        result = run_smallest_missing_value_subtree(Solution, parents, nums)
        assert_smallest_missing_value_subtree(result, expected)

    @pytest.mark.parametrize(
        "parents, nums, expected",
        [
            pytest.param(
                [-1, *range(99999)],
                list(range(1, 100001)),
                [100001, *[1] * 99999],
                id="chain-ascending",
            ),
            pytest.param(
                [-1, *range(99999)],
                list(range(100000, 0, -1)),
                list(range(100001, 1, -1)),
                id="chain-descending",
            ),
            pytest.param(
                [-1] + [0] * 99999, list(range(1, 100001)), [100001, *[1] * 99999], id="star"
            ),
        ],
    )
    def test_smallest_missing_value_subtree_near_limits(
        self, parents: list[int], nums: list[int], expected: list[int]
    ):
        result = run_smallest_missing_value_subtree(Solution, parents, nums)
        assert_smallest_missing_value_subtree(result, expected)
