import pytest

from leetcode_py import logged_test

from .helpers import assert_next_larger_nodes, run_next_larger_nodes
from .solution import Solution


class TestNextGreaterNodeInLinkedList:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "head_list, expected",
        [
            ([2, 1, 5], [5, 5, 0]),
            ([2, 7, 4, 3, 5], [7, 0, 5, 5, 0]),
            ([1], [0]),
            ([1000000000], [0]),
            ([1, 2], [2, 0]),
            ([2, 1], [0, 0]),
            ([3, 3, 3], [0, 0, 0]),
            ([1, 2, 3, 4, 5], [2, 3, 4, 5, 0]),
            ([5, 4, 3, 2, 1], [0, 0, 0, 0, 0]),
            ([1, 1000000000, 1], [1000000000, 0, 0]),
            ([2, 2, 3, 3, 1], [3, 3, 0, 0, 0]),
            ([9, 1, 2, 3, 10], [10, 2, 3, 10, 0]),
            ([1, 7, 5, 1, 9, 2, 5, 1], [7, 9, 9, 9, 0, 5, 0, 0]),
            ([4, 3, 2, 1, 5], [5, 5, 5, 5, 0]),
            ([1, 6, 4, 2, 4, 8], [6, 8, 8, 4, 8, 0]),
            ([10, 9, 11, 4, 5, 7, 7, 5], [11, 11, 0, 5, 7, 0, 0, 0]),
            ([5, 4, 5, 2, 11, 6, 7, 1, 3, 8], [11, 5, 11, 11, 0, 7, 8, 3, 8, 0]),
        ],
    )
    def test_next_larger_nodes(self, head_list: list[int], expected: list[int]):
        result = run_next_larger_nodes(Solution, head_list)
        assert_next_larger_nodes(result, expected)
