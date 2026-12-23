import pytest

from leetcode_py import logged_test

from .helpers import assert_get_target_copy, run_get_target_copy
from .solution import Solution


class TestFindACorrespondingNodeOfABinaryTreeInACloneOfThatTree:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "tree_list, target_val, expected",
        [
            ([7, 4, 3, None, None, 6, 19], 3, 3),
            ([7], 7, 7),
            ([8, None, 6, None, 5, None, 4, None, 3, None, 2, None, 1], 4, 4),
            ([1, 2, 3], 1, 1),
            ([1, 2, 3], 2, 2),
            ([1, 2, 3], 3, 3),
            ([1, 2], 2, 2),
            ([5, 4, None, 3, None, 2, None, 1], 1, 1),
            ([1, 2, 3, 4, 5, 6, 7], 7, 7),
            ([10, 5, 15, 3, 7, None, 18], 7, 7),
            ([-1, 0, -2, None, 9], 9, 9),
            ([3, None, 1, 4, None, 2], 2, 2),
            ([91, 82, 32, 30, 90, 56, 76, 22, 43, 41], 30, 30),
            (
                [89, 48, 81, 65, 5, 12, 85, 49, 98, 4, 25, 47, 40, 11, 92, 45, 63, 74, 95, 70],
                63,
                63,
            ),
        ],
    )
    def test_get_target_copy(self, tree_list: list[int | None], target_val: int, expected: int):
        result = run_get_target_copy(Solution, tree_list, target_val)
        assert_get_target_copy(result, expected)

    @pytest.mark.parametrize(
        "tree_list, target_val, expected",
        [
            ([1, *(v for i in range(2, 10001) for v in (None, i))], 10000, 10000),
            (list(range(1, 10001)), 10000, 10000),
        ],
    )
    def test_get_target_copy_near_limits(
        self, tree_list: list[int | None], target_val: int, expected: int
    ):
        result = run_get_target_copy(Solution, tree_list, target_val)
        assert_get_target_copy(result, expected)
