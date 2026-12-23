import pytest

from leetcode_py import logged_test

from .helpers import assert_can_distribute, run_can_distribute
from .solution import Solution


class TestDistributeRepeatingIntegers:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "nums, quantity, expected",
        [
            ([1, 2, 3, 4], [2], False),
            ([1, 2, 3, 3], [2], True),
            ([1, 1, 2, 2], [2, 2], True),
            ([1], [1], True),
            ([1], [2], False),
            ([7, 7, 7], [1, 1, 1], True),
            ([7, 7, 7], [1, 1, 1, 1], False),
            ([1, 1, 1, 1, 1, 2, 2, 2, 2], [3, 2, 2, 2], True),
            ([1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3], [4, 3, 3, 2, 2], True),
            ([1, 1, 1, 1, 2, 2, 2, 2], [3, 3, 2], False),
            ([3, 1, 2, 3, 1, 3], [3, 2], True),
            ([1, 1, 2, 2, 3, 3], [3], False),
            ([5, 5, 5, 5, 5, 5, 5, 5, 5, 5], [1, 2, 3, 4], True),
            ([1000, 999, 1000, 999, 1000], [2, 3], True),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1], True),
        ],
    )
    def test_can_distribute(self, nums: list[int], quantity: list[int], expected: bool):
        result = run_can_distribute(Solution, nums, quantity)
        assert_can_distribute(result, expected)

    @pytest.mark.parametrize(
        "nums, quantity, expected",
        [
            (list(range(1, 51)) * 2000, [2000] * 10, True),
            (list(range(1, 51)) * 2000, [2001], False),
            ([1000] * 100000, [10000] * 10, True),
            ([1000] * 100000, [100000, 1], False),
            (list(range(1, 51)) * 2000, [1000] * 9 + [2000], True),
        ],
    )
    def test_can_distribute_near_limits(self, nums: list[int], quantity: list[int], expected: bool):
        result = run_can_distribute(Solution, nums, quantity)
        assert_can_distribute(result, expected)
