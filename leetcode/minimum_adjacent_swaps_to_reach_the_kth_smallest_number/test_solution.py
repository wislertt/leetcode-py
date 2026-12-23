import pytest

from leetcode_py import logged_test

from .helpers import assert_get_min_swaps, run_get_min_swaps
from .solution import Solution


class TestMinimumAdjacentSwapsToReachTheKthSmallestNumber:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "num, k, expected",
        [
            ("5489355142", 4, 2),
            ("11112", 4, 4),
            ("00123", 1, 1),
            ("12", 1, 1),
            ("09", 1, 1),
            ("132", 1, 2),
            ("115", 2, 2),
            ("1234", 23, 6),
            ("001", 2, 2),
            ("1199", 5, 4),
            ("0123456", 1000, 8),
            ("2147483647", 100, 10),
            ("0000000001", 9, 9),
            ("59884848483559", 1000, 17),
            ("1234567890", 1000, 9),
        ],
    )
    def test_get_min_swaps(self, num: str, k: int, expected: int):
        result = run_get_min_swaps(Solution, num, k)
        assert_get_min_swaps(result, expected)

    @pytest.mark.parametrize(
        "num, k, expected",
        [
            ("0" * 999 + "1", 1, 1),
            ("0" * 500 + "1" * 500, 1000, 501),
            ("0" + "9" * 999, 999, 999),
            ("0123456789" * 100, 1000, 8),
            ("".join(d * 100 for d in "0123456789"), 1000, 55),
        ],
    )
    def test_get_min_swaps_near_limits(self, num: str, k: int, expected: int):
        result = run_get_min_swaps(Solution, num, k)
        assert_get_min_swaps(result, expected)
