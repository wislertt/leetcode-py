import pytest

from leetcode_py import logged_test

from .helpers import assert_check_tree, run_check_tree
from .solution import Solution


class TestRootEqualsSumOfChildren:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "root_list, expected",
        [
            ([10, 4, 6], True),
            ([5, 3, 1], False),
            ([0, 0, 0], True),
            ([2, 1, 1], True),
            ([-5, -2, -3], True),
            ([0, -7, 7], True),
            ([100, 50, 50], True),
            ([-100, -50, -50], True),
            ([100, 100, 100], False),
            ([-100, -100, -100], False),
            ([100, -100, 100], False),
            ([1, 2, 3], False),
            ([7, 7, 0], True),
            ([-7, 0, -7], True),
            ([9, 4, 6], False),
            ([11, 4, 6], False),
            ([-10, 4, 6], False),
        ],
    )
    def test_check_tree(self, root_list: list[int | None], expected: bool):
        result = run_check_tree(Solution, root_list)
        assert_check_tree(result, expected)
