import pytest

from leetcode_py import logged_test

from .helpers import assert_count_homogenous, run_count_homogenous
from .solution import Solution


class TestCountNumberOfHomogenousSubstrings:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("abbcccaa", 13),
            ("xy", 2),
            ("zzzzz", 15),
            ("a", 1),
            ("aa", 3),
            ("ab", 2),
            ("aaab", 7),
            ("abbb", 7),
            ("aaaaaaaaaa", 55),
            ("abababab", 8),
            ("aabbccddee", 15),
            ("aaabaaa", 13),
            ("abcdefghijklmnopqrstuvwxyz", 26),
            ("zzzyxxxxqq", 20),
        ],
    )
    def test_count_homogenous(self, s: str, expected: int):
        result = run_count_homogenous(Solution, s)
        assert_count_homogenous(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("a" * 100000, 49965, id="all-same"),
            pytest.param("ab" * 50000, 100000, id="alternating"),
            pytest.param("a" * 50000 + "b" * 50000, 500049986, id="two-halves"),
        ],
    )
    def test_count_homogenous_near_limits(self, s: str, expected: int):
        result = run_count_homogenous(Solution, s)
        assert_count_homogenous(result, expected)
