import pytest

from leetcode_py import logged_test

from .helpers import assert_count_distinct, run_count_distinct
from .solution import Solution


class TestNumberOfDistinctSubstringsInAString:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("aabbaba", 21),
            ("abcdefg", 28),
            ("a", 1),
            ("z", 1),
            ("aa", 2),
            ("ab", 3),
            ("aaaaaaaaaa", 10),
            ("abababab", 15),
            ("abcabcabc", 24),
            ("banana", 15),
            ("mississippi", 53),
            ("abcdcba", 25),
            ("aabbccdd", 32),
            ("abcdefghijklmnopqrstuvwxyz", 351),
            ("baaababaabbaaabababb", 150),
            ("bbcbaacabbbaacaccccccaacbcbccbcabababaac", 727),
            ("hehibdehchijffjgcbhhgbhfcdjecjiacicchchahifjchbgebhdghdhhega", 1766),
        ],
    )
    def test_count_distinct(self, s: str, expected: int):
        result = run_count_distinct(Solution, s)
        assert_count_distinct(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("a" * 500, 500, id="limit-0"),
            pytest.param("ab" * 250, 999, id="limit-1"),
            pytest.param(("abcdefghijklmnopqrstuvwxyz" * 20)[:500], 12675, id="limit-2"),
            pytest.param("a" * 499 + "b", 999, id="limit-3"),
        ],
    )
    def test_count_distinct_near_limits(self, s: str, expected: int):
        result = run_count_distinct(Solution, s)
        assert_count_distinct(result, expected)
