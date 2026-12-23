import pytest

from leetcode_py import logged_test

from .helpers import assert_max_power, run_max_power
from .solution import Solution


class TestConsecutiveCharacters:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("leetcode", 2),
            ("abbcccddddeeeeedcba", 5),
            ("a", 1),
            ("ab", 1),
            ("aa", 2),
            ("abcdefghijklmnopqrstuvwxyz", 1),
            ("aaabbb", 3),
            ("abbbbb", 5),
            ("aaaaab", 5),
            ("aabaaaa", 4),
            ("ababababab", 1),
            ("zzzzzzzzzz", 10),
            ("hooraaaaaaaaaaay", 11),
            ("triplepillooooow", 5),
            ("baccaacb", 2),
            ("cabababcbbaacbcbaaaa", 4),
            ("ccacbcacabacabacbbbcaacabbabbaabaaaabaaa", 4),
        ],
    )
    def test_max_power(self, s: str, expected: int):
        result = run_max_power(Solution, s)
        assert_max_power(result, expected)

    @pytest.mark.parametrize(
        "s, expected", [("a" * 500, 500), ("ab" * 250, 1), ("a" * 249 + "b" + "c" * 250, 250)]
    )
    def test_max_power_near_limits(self, s: str, expected: int):
        result = run_max_power(Solution, s)
        assert_max_power(result, expected)
