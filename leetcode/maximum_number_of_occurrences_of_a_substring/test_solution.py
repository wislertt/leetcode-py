import pytest

from leetcode_py import logged_test

from .helpers import assert_max_freq, run_max_freq
from .solution import Solution


class TestMaximumNumberOfOccurrencesOfASubstring:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, max_letters, min_size, max_size, expected",
        [
            ("aababcaab", 2, 3, 4, 2),
            ("aaaa", 1, 3, 3, 2),
            ("a", 1, 1, 1, 1),
            ("z", 26, 1, 1, 1),
            ("abcde", 2, 3, 3, 0),
            ("abcde", 3, 3, 3, 1),
            ("abababab", 2, 2, 4, 4),
            ("abababab", 1, 2, 2, 0),
            ("aaaaaaaa", 1, 1, 8, 8),
            ("abcabcabc", 3, 3, 3, 3),
            ("aabbccddee", 1, 2, 2, 1),
            ("abcdefghijklmnopqrstuvwxyz", 26, 26, 26, 1),
            ("abcdefghijklmnopqrstuvwxyz", 1, 1, 26, 1),
            ("bbbabaabbb", 2, 2, 5, 4),
            ("abacbccccbccbbbcacaa", 2, 2, 5, 4),
            ("dabaddccabadddbcaadbccadbacbbd", 2, 2, 5, 4),
            ("baaaaaabbbabbaabbababbbbbbabaaabbbaaaaababbaabaaaa", 2, 2, 5, 16),
        ],
    )
    def test_max_freq(self, s: str, max_letters: int, min_size: int, max_size: int, expected: int):
        result = run_max_freq(Solution, s, max_letters, min_size, max_size)
        assert_max_freq(result, expected)

    @pytest.mark.parametrize(
        "s, max_letters, min_size, max_size, expected",
        [
            pytest.param("a" * 100000, 1, 1, 26, 100000, id="all-a-min-size-1"),
            pytest.param("a" * 100000, 1, 26, 26, 99975, id="all-a-size-26"),
            pytest.param(
                ("abcdefghijklmnopqrstuvwxyz" * 3847)[:100000],
                26,
                26,
                26,
                3846,
                id="alphabet-cycle",
            ),
            pytest.param("ab" * 50000, 1, 2, 26, 0, id="too-many-letters"),
        ],
    )
    def test_max_freq_near_limits(
        self, s: str, max_letters: int, min_size: int, max_size: int, expected: int
    ):
        result = run_max_freq(Solution, s, max_letters, min_size, max_size)
        assert_max_freq(result, expected)
