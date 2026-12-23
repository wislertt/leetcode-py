import pytest

from leetcode_py import logged_test

from .helpers import assert_sum_root_to_leaf, run_sum_root_to_leaf
from .solution import Solution


class TestSumOfRootToLeafBinaryNumbers:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "root_list, expected",
        [
            ([1, 0, 1, 0, 1, 0, 1], 22),
            ([0], 0),
            ([1], 1),
            ([1, 1], 3),
            ([1, 0], 2),
            ([1, None, 0], 2),
            ([0, None, 1], 1),
            ([0, 0, 0], 0),
            ([1, 1, 1], 6),
            ([1, 0, 1], 5),
            ([0, 1, None, 1, None, 0, None, 1], 13),
            ([1, None, 1, None, 1, None, 1], 15),
            ([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 120),
            ([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 0),
            ([1, None, 1, None, 1, None, 1, None, 1, None, 1, None, 1, None, 1], 255),
            ([0, None, 0, 0, 1, None, 0, 0, 1, 1, 0, 0, 1, 0], 16),
            ([1, 0, 1, 1, 1, 0, 1, None, 1, 0, 0, 0], 50),
            ([0, 1, 0, 1, None, 1, None, 0, 0, 0, 1, None, None, 1, 1], 37),
            ([1, 0, None, 0, None, 1, 0, 0, 0], 44),
        ],
    )
    def test_sum_root_to_leaf(self, root_list: list[int | None], expected: int):
        result = run_sum_root_to_leaf(Solution, root_list)
        assert_sum_root_to_leaf(result, expected)
