import pytest

from leetcode_py import logged_test

from .helpers import assert_num_splits, run_num_splits
from .solution import Solution


class TestNumberOfGoodWaysToSplitAString:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("aacaba", 2),
            ("abcd", 1),
            ("a", 0),
            ("aa", 1),
            ("ab", 1),
            ("aaaaa", 4),
            ("aaa", 2),
            ("abc", 0),
            ("abab", 1),
            ("abba", 1),
            ("aabbcc", 1),
            ("abcabcabc", 4),
            ("zzzzabc", 1),
            ("abcdefghijklmnopqrstuvwxyz", 1),
            ("acbadbaada", 2),
            ("mississippi", 4),
        ],
    )
    def test_num_splits(self, s: str, expected: int):
        result = run_num_splits(Solution, s)
        assert_num_splits(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("a" * 100000, 99999, id="all-a"),
            pytest.param("ab" * 50000, 99997, id="alternating"),
            pytest.param("a" * 50000 + "b" * 50000, 1, id="two-blocks"),
            pytest.param("abcdefghijklmnopqrstuvwxyz" * 3846, 99945, id="alphabet-cycle"),
        ],
    )
    def test_num_splits_near_limits(self, s: str, expected: int):
        result = run_num_splits(Solution, s)
        assert_num_splits(result, expected)
