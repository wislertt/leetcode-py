import pytest

from leetcode_py import logged_test

from .helpers import assert_equal_to_descendants, run_equal_to_descendants
from .solution import Solution


class TestCountNodesEqualToSumOfDescendants:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "root_list, expected",
        [
            ([10, 3, 4, 2, 1], 2),
            ([2, 3, None, 2, None], 0),
            ([0], 1),
            ([5], 0),
            ([1, 1], 1),
            ([0, 0, 0], 3),
            ([6, 1, 2, 3], 1),
            ([3, 1, 2], 1),
            ([4, None, 2, None, 2], 2),
            ([20, 4, 6, 2, 2, 3, 3], 3),
            ([100000, 50000, 50000], 1),
            ([7, 7, None, 0], 2),
            ([1, 0, 0, 1, 3, 2], 0),
            ([2, 2, 1, 0, 2, 0, 1, 2], 2),
            ([2, 3, 3, 3], 1),
            ([3, 0, 0, 2, 1, 1, 0, 2, 3, 0, 0, 0], 4),
            ([0, 1, 3, 2, 1, 2, 1, 0, 3], 2),
        ],
    )
    def test_equal_to_descendants(self, root_list: list[int | None], expected: int):
        result = run_equal_to_descendants(Solution, root_list)
        assert_equal_to_descendants(result, expected)

    @pytest.mark.parametrize(
        "root_list, expected",
        [
            ([0] + [None, 0] * 99999, 100000),
            ([100000] + [100000, None] * 99999, 1),
            ([0] * 100000, 100000),
            ([100000] * 100000, 1),
        ],
    )
    def test_equal_to_descendants_near_limits(self, root_list: list[int | None], expected: int):
        result = run_equal_to_descendants(Solution, root_list)
        assert_equal_to_descendants(result, expected)
