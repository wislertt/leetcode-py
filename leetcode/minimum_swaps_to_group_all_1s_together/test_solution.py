import pytest

from leetcode_py import logged_test

from .helpers import assert_min_swaps, run_min_swaps
from .solution import Solution


class TestMinimumSwapsToGroupAll1sTogether:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "data, expected",
        [
            ([1, 0, 1, 0, 1], 1),
            ([0, 0, 0, 1, 0], 0),
            ([1, 0, 1, 0, 1, 0, 0, 1, 1, 0, 1], 3),
            ([0], 0),
            ([1], 0),
            ([1, 0], 0),
            ([0, 0, 0, 0], 0),
            ([1, 1, 1, 1], 0),
            ([1, 0, 1], 1),
            ([1, 0, 0, 0, 0, 1], 1),
            ([0, 0, 1, 1, 1, 0], 0),
            ([1, 1, 0, 0, 0, 1, 1], 2),
            ([1, 1, 1, 0, 1, 0, 0, 1], 1),
            ([0, 1, 0, 1, 0, 1, 0, 1, 0, 1], 2),
            ([0, 0, 1, 1, 0, 0, 1, 1, 1], 2),
            ([1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 1], 2),
            ([1, 0, 1, 1, 1, 1, 1, 0, 0, 0, 1, 1], 2),
            ([0, 0, 1, 0, 1, 0, 1, 0, 0, 1, 1, 1, 0], 2),
        ],
    )
    def test_min_swaps(self, data: list[int], expected: int):
        result = run_min_swaps(Solution, data)
        assert_min_swaps(result, expected)
