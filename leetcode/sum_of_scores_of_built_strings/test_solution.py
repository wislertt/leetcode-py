import pytest

from leetcode_py import logged_test

from .helpers import assert_sum_scores, run_sum_scores
from .solution import Solution


class TestSumOfScoresOfBuiltStrings:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("babab", 9),
            ("azbazbzaz", 14),
            ("a", 1),
            ("z", 1),
            ("ab", 2),
            ("aa", 3),
            ("aaaaa", 15),
            ("abcde", 5),
            ("abacaba", 12),
            ("aabaaab", 14),
            ("abcabcabc", 18),
            ("zzzzyzzzz", 25),
            ("aaaaab", 16),
            ("baaaaa", 6),
            ("aabxaabxcaabxaabxay", 41),
            ("bababbabbaab", 23),
            ("babbbcbabacababccccb", 33),
            ("abbbabbbbaabaabaaaabbababaaaba", 55),
        ],
    )
    def test_sum_scores(self, s: str, expected: int):
        result = run_sum_scores(Solution, s)
        assert_sum_scores(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("a" * 100000, 5000050000, id="all-a"),
            pytest.param("ab" * 50000, 2500050000, id="alternating"),
            pytest.param("a" * 99999 + "b", 4999950001, id="a-then-b"),
            pytest.param("b" + "a" * 99999, 100000, id="b-then-a"),
            pytest.param("abcdefghijklmnopqrstuvwxy" * 4000, 200050000, id="period-25"),
        ],
    )
    def test_sum_scores_near_limits(self, s: str, expected: int):
        result = run_sum_scores(Solution, s)
        assert_sum_scores(result, expected)
