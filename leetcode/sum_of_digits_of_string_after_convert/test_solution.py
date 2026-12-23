import pytest

from leetcode_py import logged_test

from .helpers import assert_get_lucky, run_get_lucky
from .solution import Solution


class TestSumOfDigitsOfStringAfterConvert:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, k, expected",
        [
            ("iiii", 1, 36),
            ("leetcode", 2, 6),
            ("zbax", 2, 8),
            ("a", 1, 1),
            ("a", 10, 1),
            ("j", 1, 1),
            ("z", 1, 8),
            ("z", 2, 8),
            ("abc", 1, 6),
            ("hello", 2, 7),
            ("aaaaaaaaaa", 1, 10),
            ("aaaaaaaaaa", 2, 1),
            ("ssssssssss", 1, 100),
            ("abcdefghijklmnopqrstuvwxyz", 1, 135),
            ("abcdefghijklmnopqrstuvwxyz", 3, 9),
        ],
    )
    def test_get_lucky(self, s: str, k: int, expected: int):
        result = run_get_lucky(Solution, s, k)
        assert_get_lucky(result, expected)

    @pytest.mark.parametrize(
        "s, k, expected",
        [
            pytest.param("z" * 100, 1, 800, id="all-z-k1"),
            pytest.param("z" * 100, 10, 8, id="all-z-k10"),
            pytest.param("s" * 100, 1, 1000, id="max-digit-sum-k1"),
            pytest.param("s" * 100, 2, 1, id="max-digit-sum-k2"),
        ],
    )
    def test_get_lucky_near_limits(self, s: str, k: int, expected: int):
        result = run_get_lucky(Solution, s, k)
        assert_get_lucky(result, expected)
