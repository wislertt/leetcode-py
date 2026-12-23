import pytest

from leetcode_py import logged_test

from .helpers import assert_can_form_array, run_can_form_array
from .solution import Solution


class TestCheckArrayFormationThroughConcatenation:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "arr, pieces, expected",
        [
            ([15, 88], [[88], [15]], True),
            ([49, 18, 16], [[16, 18, 49]], False),
            ([91, 4, 64, 78], [[78], [4, 64], [91]], True),
            ([1], [[1]], True),
            ([1], [[2]], False),
            ([100], [[100]], True),
            ([1, 2, 3], [[2], [1, 3]], False),
            ([1, 2, 3], [[3], [1, 2]], True),
            ([1, 2, 3], [[1, 2, 3]], True),
            ([1, 2, 3], [[3, 2, 1]], False),
            ([1, 2, 3, 4], [[3, 4], [1, 2]], True),
            ([1, 2, 3, 4], [[2, 3], [1], [4]], True),
            ([1, 2, 3, 4], [[1, 2], [4, 3]], False),
            ([5, 6, 7], [[5], [6], [8]], False),
            ([10, 20, 30, 40, 50], [[40, 50], [10], [20, 30]], True),
            ([10, 20, 30, 40, 50], [[10, 30], [20], [40, 50]], False),
            ([7, 3, 9, 2, 8, 1], [[8, 1], [7, 3, 9], [2]], True),
        ],
    )
    def test_can_form_array(self, arr: list[int], pieces: list[list[int]], expected: bool):
        result = run_can_form_array(Solution, arr, pieces)
        assert_can_form_array(result, expected)

    @pytest.mark.parametrize(
        "arr, pieces, expected",
        [
            (list(range(1, 101)), [[i] for i in range(100, 0, -1)], True),
            (list(range(1, 101)), [list(range(1, 101))], True),
            (list(range(1, 101)), [list(range(51, 101)), list(range(50, 0, -1))], False),
        ],
    )
    def test_can_form_array_near_limits(
        self, arr: list[int], pieces: list[list[int]], expected: bool
    ):
        result = run_can_form_array(Solution, arr, pieces)
        assert_can_form_array(result, expected)
