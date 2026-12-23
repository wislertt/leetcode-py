import pytest

from leetcode_py import logged_test

from .helpers import assert_equal_count_substrings, run_equal_count_substrings
from .solution import Solution


class TestNumberOfEqualCountSubstrings:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, count, expected",
        [
            ("aaabcbbcc", 3, 3),
            ("abcd", 2, 0),
            ("a", 5, 0),
            ("a", 1, 1),
            ("z", 30000, 0),
            ("aaaa", 1, 4),
            ("aaaa", 2, 3),
            ("aaaa", 4, 1),
            ("abcd", 1, 10),
            ("ababab", 2, 3),
            ("ababab", 3, 1),
            ("aabbcc", 2, 6),
            ("aabbccabc", 1, 16),
            ("abbacddc", 2, 5),
            ("aaabaaab", 3, 2),
            ("zzyyzzyyxx", 2, 12),
            ("abcabcabc", 3, 1),
            ("abcdefghijklmnopqrstuvwxyz", 1, 351),
        ],
    )
    def test_equal_count_substrings(self, s: str, count: int, expected: int):
        result = run_equal_count_substrings(Solution, s, count)
        assert_equal_count_substrings(result, expected)

    @pytest.mark.parametrize(
        "s, count, expected",
        [
            pytest.param("a" * 30000, 1, 30000, id="all-a-count-1"),
            pytest.param("a" * 30000, 15000, 15001, id="all-a-half"),
            pytest.param("a" * 30000, 30000, 1, id="all-a-whole"),
            pytest.param("abcdefghijklmnopqrstuvwxyz" * 1153, 1, 779103, id="alphabet-count-1"),
            pytest.param("abcdefghijklmnopqrstuvwxyz" * 1153, 1153, 1, id="alphabet-whole"),
            pytest.param("ab" * 15000, 2, 29997, id="ab-count-2"),
        ],
    )
    def test_equal_count_substrings_near_limits(self, s: str, count: int, expected: int):
        result = run_equal_count_substrings(Solution, s, count)
        assert_equal_count_substrings(result, expected)
