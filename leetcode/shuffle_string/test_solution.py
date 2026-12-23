import pytest

from leetcode_py import logged_test

from .helpers import assert_restore_string, run_restore_string
from .solution import Solution


class TestShuffleString:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, indices, expected",
        [
            ("codeleet", [4, 5, 6, 7, 0, 2, 1, 3], "leetcode"),
            ("abc", [0, 1, 2], "abc"),
            ("a", [0], "a"),
            ("ab", [1, 0], "ba"),
            ("ab", [0, 1], "ab"),
            ("aaaa", [3, 2, 1, 0], "aaaa"),
            ("abcde", [4, 3, 2, 1, 0], "edcba"),
            ("aiohn", [3, 1, 4, 2, 0], "nihao"),
            ("aaiougrt", [4, 0, 2, 6, 7, 3, 1, 5], "arigatou"),
            ("abc", [1, 2, 0], "cab"),
            ("aabb", [0, 2, 1, 3], "abab"),
            ("zyxwvu", [5, 0, 4, 1, 3, 2], "ywuvxz"),
        ],
    )
    def test_restore_string(self, s: str, indices: list[int], expected: str):
        result = run_restore_string(Solution, s, indices)
        assert_restore_string(result, expected)

    @pytest.mark.parametrize(
        "s, indices, expected",
        [
            ("a" * 100, list(range(100)), "a" * 100),
            ("a" * 50 + "b" * 50, list(range(99, -1, -1)), "b" * 50 + "a" * 50),
            ("z" + "a" * 99, [99, *range(99)], "a" * 99 + "z"),
        ],
    )
    def test_restore_string_near_limits(self, s: str, indices: list[int], expected: str):
        result = run_restore_string(Solution, s, indices)
        assert_restore_string(result, expected)
