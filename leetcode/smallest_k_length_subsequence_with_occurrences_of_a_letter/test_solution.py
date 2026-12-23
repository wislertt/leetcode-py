import pytest

from leetcode_py import logged_test

from .helpers import assert_smallest_subsequence, run_smallest_subsequence
from .solution import Solution


class TestSmallestKLengthSubsequenceWithOccurrencesOfALetter:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, k, letter, repetition, expected",
        [
            ("leet", 3, "e", 1, "eet"),
            ("leetcode", 4, "e", 2, "ecde"),
            ("bb", 2, "b", 2, "bb"),
            ("a", 1, "a", 1, "a"),
            ("cba", 1, "c", 1, "c"),
            ("cba", 3, "a", 1, "cba"),
            ("abcde", 3, "e", 1, "abe"),
            ("zzzaaa", 3, "z", 2, "zza"),
            ("aaabbb", 3, "b", 3, "bbb"),
            ("abababab", 4, "b", 2, "aabb"),
            ("edcbaedcba", 4, "d", 2, "dada"),
            ("mississippi", 5, "s", 3, "isiss"),
            ("banana", 3, "n", 2, "ann"),
            ("yxzyxzyx", 5, "z", 2, "xzxzx"),
            ("bbceeddebbddc", 8, "e", 3, "bbceedde"),
            ("aaeebcabeeedb", 4, "b", 2, "aabb"),
            ("abdebcdcecbedde", 3, "e", 1, "abe"),
        ],
    )
    def test_smallest_subsequence(
        self, s: str, k: int, letter: str, repetition: int, expected: str
    ):
        result = run_smallest_subsequence(Solution, s, k, letter, repetition)
        assert_smallest_subsequence(result, expected)

    @pytest.mark.parametrize(
        "s, k, letter, repetition, expected",
        [
            pytest.param("e" * 50000, 50000, "e", 50000, "e" * 50000, id="all-same"),
            pytest.param("ba" * 25000, 25000, "b", 25000, "b" * 25000, id="alternating"),
            pytest.param(
                "b" * 25000 + "a" * 25000, 25000, "b", 1, "b" + "a" * 24999, id="descending-blocks"
            ),
            pytest.param("z" * 49999 + "a", 1, "a", 1, "a", id="smallest-last"),
            pytest.param(
                "a" * 25000 + "b" * 25000,
                30000,
                "b",
                25000,
                "a" * 5000 + "b" * 25000,
                id="letter-last",
            ),
        ],
    )
    def test_smallest_subsequence_near_limits(
        self, s: str, k: int, letter: str, repetition: int, expected: str
    ):
        result = run_smallest_subsequence(Solution, s, k, letter, repetition)
        assert_smallest_subsequence(result, expected)
