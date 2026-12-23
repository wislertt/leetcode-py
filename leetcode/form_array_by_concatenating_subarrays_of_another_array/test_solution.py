import pytest

from leetcode_py import logged_test

from .helpers import assert_can_choose, run_can_choose
from .solution import Solution


class TestFormArrayByConcatenatingSubarraysOfAnotherArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "groups, nums, expected",
        [
            ([[1, -1, -1], [3, -2, 0]], [1, -1, 0, 1, -1, -1, 3, -2, 0], True),
            ([[10, -2], [1, 2, 3, 4]], [1, 2, 3, 4, 10, -2], False),
            ([[1, 2, 3], [3, 4]], [7, 7, 1, 2, 3, 4, 7, 7], False),
            ([[1]], [1], True),
            ([[1]], [2], False),
            ([[1, 2]], [1], False),
            ([[1], [1]], [1], False),
            ([[1], [1]], [1, 1], True),
            ([[1, 2], [3, 4]], [1, 2, 3, 4], True),
            ([[1, 1, 2]], [1, 1, 1, 2], True),
            ([[1, 2, 1, 2, 3]], [1, 2, 1, 2, 1, 2, 3], True),
            ([[1, 2, 1], [2, 1]], [1, 2, 1, 2, 0], False),
            ([[1, 2, 1], [2, 1]], [1, 2, 1, 2, 1, 0], True),
            ([[-10000000, 10000000]], [0, -10000000, 10000000], True),
            ([[5, 6], [7]], [7, 5, 6], False),
            ([[1]], [1, 0, 0, 1, 0, 0, 0, 1, 1], True),
            ([[1], [0, 1], [0, 1]], [0, 1, 0, 0, 0, 1, 1, 1], False),
            ([[0, 1, 0]], [1, 0, 1, 1, 1, 0, 1, 1, 0, 1], False),
            ([[0, 0], [1]], [0, 0, 1, 1, 1, 0, 0, 1], True),
            ([[0, 1]], [1, 0, 1, 0, 0, 0, 1, 1, 0], True),
        ],
    )
    def test_can_choose(self, groups: list[list[int]], nums: list[int], expected: bool):
        result = run_can_choose(Solution, groups, nums)
        assert_can_choose(result, expected)

    @pytest.mark.parametrize(
        "groups, nums, expected",
        [
            ([[1] * 1000], [1] * 1000, True),
            ([[1] * 499 + [2]], [1] * 999 + [2], True),
            ([[1] * 499 + [2]], [1] * 1000, False),
            ([[i] for i in range(1000)], list(range(1000)), True),
            ([[1]] * 1000, [1] * 999 + [2], False),
        ],
    )
    def test_can_choose_near_limits(self, groups: list[list[int]], nums: list[int], expected: bool):
        result = run_can_choose(Solution, groups, nums)
        assert_can_choose(result, expected)
