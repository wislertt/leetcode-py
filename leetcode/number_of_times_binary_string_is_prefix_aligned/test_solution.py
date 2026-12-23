import pytest

from leetcode_py import logged_test

from .helpers import assert_num_times_all_blue, run_num_times_all_blue
from .solution import Solution


class TestNumberOfTimesBinaryStringIsPrefixAligned:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "flips, expected",
        [
            ([3, 2, 4, 1, 5], 2),
            ([4, 1, 2, 3], 1),
            ([1], 1),
            ([1, 2], 2),
            ([2, 1], 1),
            ([1, 2, 3, 4, 5], 5),
            ([5, 4, 3, 2, 1], 1),
            ([2, 1, 4, 3, 6, 5], 3),
            ([1, 3, 2], 2),
            ([3, 1, 2], 1),
            ([2, 3, 4, 5, 1], 1),
            ([1, 5, 4, 3, 2, 6], 3),
            ([1, 4, 7, 6, 2, 3, 5], 2),
            ([1, 8, 3, 4, 7, 5, 6, 2], 2),
            ([6, 3, 1, 5, 7, 9, 2, 4, 8, 10], 2),
            ([3, 9, 2, 10, 5, 11, 4, 8, 6, 7, 12, 1], 1),
        ],
    )
    def test_num_times_all_blue(self, flips: list[int], expected: int):
        result = run_num_times_all_blue(Solution, flips)
        assert_num_times_all_blue(result, expected)

    @pytest.mark.parametrize(
        "flips, expected", [(list(range(1, 50001)), 50000), (list(range(50000, 0, -1)), 1)]
    )
    def test_num_times_all_blue_near_limits(self, flips: list[int], expected: int):
        result = run_num_times_all_blue(Solution, flips)
        assert_num_times_all_blue(result, expected)
