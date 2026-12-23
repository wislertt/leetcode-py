import pytest

from leetcode_py import logged_test

from .helpers import assert_maximum_subsequence_count, run_maximum_subsequence_count
from .solution import Solution


class TestMaximizeNumberOfSubsequencesInAString:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "text, pattern, expected",
        [
            ("abdcdbc", "ac", 4),
            ("aabb", "ab", 6),
            ("a", "ab", 1),
            ("b", "ab", 1),
            ("z", "ab", 0),
            ("a", "aa", 1),
            ("aaaa", "aa", 10),
            ("bbbaaa", "ab", 3),
            ("aaabbb", "ab", 12),
            ("abababab", "ab", 14),
            ("fwymvreuftzgrcrxczjacqovduqaiig", "yy", 1),
            ("xyzxyz", "qq", 0),
            ("mpmpmppp", "mp", 17),
            ("cccbacbcab", "bc", 8),
            ("ccaabbabacccbabcabb", "bb", 28),
            ("baabbcaacabaaaab", "ca", 21),
            ("caccbabcaacaaca", "ca", 35),
        ],
    )
    def test_maximum_subsequence_count(self, text: str, pattern: str, expected: int):
        result = run_maximum_subsequence_count(Solution, text, pattern)
        assert_maximum_subsequence_count(result, expected)

    @pytest.mark.parametrize(
        "text, pattern, expected",
        [
            pytest.param("a" * 100000, "aa", 5000050000, id="all-same"),
            pytest.param("a" * 50000 + "b" * 50000, "ab", 2500050000, id="a-then-b"),
            pytest.param("b" * 50000 + "a" * 50000, "ab", 50000, id="b-then-a"),
            pytest.param("ab" * 50000, "ab", 1250075000, id="alternating"),
            pytest.param("z" * 100000, "ab", 0, id="no-match"),
        ],
    )
    def test_maximum_subsequence_count_near_limits(self, text: str, pattern: str, expected: int):
        result = run_maximum_subsequence_count(Solution, text, pattern)
        assert_maximum_subsequence_count(result, expected)
