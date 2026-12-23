import pytest

from leetcode_py import logged_test

from .helpers import assert_min_time_to_type, run_min_time_to_type
from .solution import Solution


class TestMinimumTimeToTypeWordUsingSpecialTypewriter:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "word, expected",
        [
            ("abc", 5),
            ("bza", 7),
            ("zjpc", 34),
            ("a", 1),
            ("z", 2),
            ("n", 14),
            ("m", 13),
            ("o", 13),
            ("aaaa", 4),
            ("an", 15),
            ("abcdefghij", 19),
            ("zyxw", 8),
            ("pvm", 29),
            ("pyfr", 43),
            ("xsodnk", 42),
            ("togsesrl", 71),
            ("ees", 19),
            ("vysf", 31),
        ],
    )
    def test_min_time_to_type(self, word: str, expected: int):
        result = run_min_time_to_type(Solution, word)
        assert_min_time_to_type(result, expected)

    @pytest.mark.parametrize(
        "word, expected", [("a" * 100, 100), ("an" * 50, 1387), ("az" * 50, 199)]
    )
    def test_min_time_to_type_near_limits(self, word: str, expected: int):
        result = run_min_time_to_type(Solution, word)
        assert_min_time_to_type(result, expected)
