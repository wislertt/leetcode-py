import pytest

from leetcode_py import logged_test

from .helpers import assert_modify_string, run_modify_string
from .solution import Solution


class TestReplaceAllSToAvoidConsecutiveRepeatingCharacters:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s",
        [
            "?zs",
            "ubv?w",
            "?",
            "a",
            "??",
            "???????",
            "a?",
            "?a",
            "a?a",
            "a?b",
            "b?a",
            "??ab??",
            "z?z?z",
            "ab?ac?ab",
            "abcdefg",
            "?b?a?c?",
            "j?qg??b",
            "yw?w?abz??cb",
        ],
    )
    def test_modify_string(self, s: str):
        result = run_modify_string(Solution, s)
        assert_modify_string(result, s)

    @pytest.mark.parametrize("s", ["?" * 100, "ab" * 50, "a?" * 50, "??b" * 33 + "?"])
    def test_modify_string_near_limits(self, s: str):
        result = run_modify_string(Solution, s)
        assert_modify_string(result, s)
