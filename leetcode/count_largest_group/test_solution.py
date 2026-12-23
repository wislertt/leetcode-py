import pytest

from leetcode_py import logged_test

from .helpers import assert_count_largest_group, run_count_largest_group
from .solution import Solution


class TestCountLargestGroup:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (13, 4),
            (2, 2),
            (1, 1),
            (9, 9),
            (10, 1),
            (11, 2),
            (19, 9),
            (20, 1),
            (24, 5),
            (46, 6),
            (99, 1),
            (100, 1),
            (999, 2),
            (1000, 2),
            (9999, 1),
            (10000, 1),
        ],
    )
    def test_count_largest_group(self, n: int, expected: int):
        result = run_count_largest_group(Solution, n)
        assert_count_largest_group(result, expected)
