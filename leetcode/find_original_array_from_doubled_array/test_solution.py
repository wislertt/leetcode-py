import pytest

from leetcode_py import logged_test

from .helpers import assert_find_original_array, run_find_original_array
from .solution import Solution


class TestFindOriginalArrayFromDoubledArray:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "changed, expected",
        [
            ([1, 3, 4, 2, 6, 8], [1, 3, 4]),
            ([6, 3, 0, 1], []),
            ([1], []),
            ([0, 0], [0]),
            ([0], []),
            ([0, 0, 0], []),
            ([0, 0, 0, 0], [0, 0]),
            ([1, 2], [1]),
            ([2, 1, 2, 4], [1, 2]),
            ([1, 1, 2, 2], [1, 1]),
            ([1, 2, 4, 8], [1, 4]),
            ([4, 4, 16, 8, 8, 2], [2, 4, 8]),
            ([1, 2, 4], []),
            ([3, 3, 3, 3], []),
            ([50000, 100000], [50000]),
            ([100000, 100000], []),
            ([13, 38, 19, 6, 26, 12, 2, 4], [2, 6, 13, 19]),
            ([0, 18, 13, 9, 18, 9, 26, 18, 2, 36, 0, 4], [0, 2, 9, 9, 13, 18]),
        ],
    )
    def test_find_original_array(self, changed: list[int], expected: list[int]):
        result = run_find_original_array(Solution, changed)
        assert_find_original_array(result, expected)

    @pytest.mark.parametrize(
        "changed, expected",
        [
            ([1] * 50000 + [2] * 50000, [1] * 50000),
            ([0] * 100000, [0] * 50000),
            ([100000] * 100000, []),
        ],
    )
    def test_find_original_array_near_limits(self, changed: list[int], expected: list[int]):
        result = run_find_original_array(Solution, changed)
        assert_find_original_array(result, expected)
