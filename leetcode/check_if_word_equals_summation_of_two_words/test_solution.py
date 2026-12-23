import pytest

from leetcode_py import logged_test

from .helpers import assert_is_sum_equal, run_is_sum_equal
from .solution import Solution


class TestCheckIfWordEqualsSummationOfTwoWords:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "first_word, second_word, target_word, expected",
        [
            ("acb", "cba", "cdb", True),
            ("aaa", "a", "aab", False),
            ("aaa", "a", "aaaa", True),
            ("a", "a", "a", True),
            ("b", "c", "d", True),
            ("j", "b", "ba", True),
            ("j", "j", "bi", True),
            ("j", "j", "bj", False),
            ("jjjjjjjj", "a", "jjjjjjjj", True),
            ("jjjjjjjj", "b", "jjjjjjjj", False),
            ("aaaaaaab", "aaaaaaac", "d", True),
            ("eeeeeeee", "eeeeeeee", "iiiiiiii", True),
            ("bcd", "efg", "fhj", True),
            ("ab", "ab", "ab", False),
            ("hahfbde", "ihbefid", "bfhijhbh", True),
            ("jgd", "j", "jhd", False),
            ("c", "c", "e", True),
            ("ibjba", "hcadhch", "hcifgdi", False),
        ],
    )
    def test_is_sum_equal(
        self, first_word: str, second_word: str, target_word: str, expected: bool
    ):
        result = run_is_sum_equal(Solution, first_word, second_word, target_word)
        assert_is_sum_equal(result, expected)
