import pytest

from leetcode_py import logged_test

from .helpers import assert_sort_linked_list, run_sort_linked_list
from .solution import Solution


class TestSortLinkedListAlreadySortedUsingAbsoluteValues:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "head_list, expected_list",
        [
            ([0, 2, -5, 5, 10, -10], [-10, -5, 0, 2, 5, 10]),
            ([0, 1, 2], [0, 1, 2]),
            ([1], [1]),
            ([-1], [-1]),
            ([0], [0]),
            ([-1, -2, -3, -4], [-4, -3, -2, -1]),
            ([1, -2], [-2, 1]),
            ([-1, 2], [-1, 2]),
            ([2, -2], [-2, 2]),
            ([-2, 2], [-2, 2]),
            ([0, 0, 0], [0, 0, 0]),
            ([1, -1, 1, -1], [-1, -1, 1, 1]),
            ([-5000, 5000], [-5000, 5000]),
            ([0, -1, 2, -3, 4, -5, 6], [-5, -3, -1, 0, 2, 4, 6]),
            ([1, 2, 3, -4, -5], [-5, -4, 1, 2, 3]),
            ([-1, -1, 2, 2, -3, -3, 3], [-3, -3, -1, -1, 2, 2, 3]),
            ([0, 0, -7, 7, -7, 100, -5000], [-5000, -7, -7, 0, 0, 7, 100]),
        ],
    )
    def test_sort_linked_list(self, head_list: list[int], expected_list: list[int]):
        result = run_sort_linked_list(Solution, head_list)
        assert_sort_linked_list(result, expected_list)

    @pytest.mark.parametrize(
        "head_list, expected_list",
        [
            pytest.param(
                [0] + [1, -1] * 49999, [-1] * 49999 + [0] + [1] * 49999, id="alternating-signs"
            ),
            pytest.param(
                [-(i // 20) for i in range(100000)],
                [-(i // 20) for i in range(99999, -1, -1)],
                id="all-non-positive",
            ),
            pytest.param(
                [i // 20 for i in range(100000)],
                [i // 20 for i in range(100000)],
                id="all-non-negative",
            ),
        ],
    )
    def test_sort_linked_list_near_limits(self, head_list: list[int], expected_list: list[int]):
        result = run_sort_linked_list(Solution, head_list)
        assert_sort_linked_list(result, expected_list)
