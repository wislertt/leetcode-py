import pytest

from leetcode_py import logged_test

from .helpers import assert_kth_factor, run_kth_factor
from .solution import Solution


class TestTheKthFactorOfN:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, k, expected",
        [
            (12, 3, 3),
            (7, 2, 7),
            (4, 4, -1),
            (1, 1, 1),
            (2, 2, 2),
            (16, 3, 4),
            (16, 4, 8),
            (36, 5, 6),
            (36, 6, 9),
            (36, 10, -1),
            (24, 6, 8),
            (997, 2, 997),
            (997, 3, -1),
            (1000, 1, 1),
            (1000, 16, 1000),
            (1000, 1000, -1),
            (961, 2, 31),
        ],
    )
    def test_kth_factor(self, n: int, k: int, expected: int):
        result = run_kth_factor(Solution, n, k)
        assert_kth_factor(result, expected)
