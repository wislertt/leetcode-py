import pytest

from leetcode_py import logged_test

from .helpers import assert_beauty_sum, run_beauty_sum
from .solution import Solution


class TestSumOfBeautyOfAllSubstrings:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("aabcb", 5),
            ("aabcbaa", 17),
            ("a", 0),
            ("ab", 0),
            ("aa", 0),
            ("aab", 1),
            ("abaacc", 12),
            ("abcde", 0),
            ("zzzzzz", 0),
            ("aaabbb", 8),
            ("abababab", 12),
            ("leetcode", 14),
            ("abcdefghijklmnopqrstuvwxyz", 0),
            ("abbaccaaaa", 49),
            ("ccacccccaabcbacaaaccaaacc", 1015),
        ],
    )
    def test_beauty_sum(self, s: str, expected: int):
        result = run_beauty_sum(Solution, s)
        assert_beauty_sum(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("a" * 500, 0, id="all-same"),
            pytest.param("ab" * 250, 62250, id="alternating"),
            pytest.param("a" * 499 + "b", 124251, id="one-odd-at-end"),
            pytest.param("a" * 250 + "b" * 250, 5208250, id="two-blocks"),
            pytest.param(("abcdefghijklmnopqrstuvwxyz" * 20)[:500], 108471, id="cycled-alphabet"),
        ],
    )
    def test_beauty_sum_near_limits(self, s: str, expected: int):
        result = run_beauty_sum(Solution, s)
        assert_beauty_sum(result, expected)
