import pytest

from leetcode_py import logged_test

from .helpers import assert_make_string_sorted, run_make_string_sorted
from .solution import Solution


class TestMinimumNumberOfOperationsToMakeStringSorted:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("cba", 5),
            ("aabaa", 2),
            ("a", 0),
            ("z", 0),
            ("ab", 0),
            ("ba", 1),
            ("aaaa", 0),
            ("abcde", 0),
            ("edcba", 119),
            ("bab", 1),
            ("zyxa", 23),
            ("cdbca", 45),
            ("leetcode", 4660),
            ("bbaaa", 9),
            ("dddccdc", 32),
            ("ada", 1),
            ("cbdb", 7),
            ("adc", 1),
        ],
    )
    def test_make_string_sorted(self, s: str, expected: int):
        result = run_make_string_sorted(Solution, s)
        assert_make_string_sorted(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("z" * 3000, 0, id="all-z"),
            pytest.param("b" * 2999 + "a", 2999, id="one-a-at-end"),
            pytest.param("z" + "a" * 2999, 2999, id="one-z-at-front"),
            pytest.param("ba" * 1500, 206100517, id="alternating-ba"),
            pytest.param(
                ("zyxwvutsrqponmlkjihgfedcba" * 116)[:3000], 528293403, id="descending-cycles"
            ),
        ],
    )
    def test_make_string_sorted_near_limits(self, s: str, expected: int):
        result = run_make_string_sorted(Solution, s)
        assert_make_string_sorted(result, expected)
