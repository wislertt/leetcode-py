import pytest

from leetcode_py import logged_test

from .helpers import assert_is_transformable, run_is_transformable
from .solution import Solution


class TestCheckIfStringIsTransformableWithSubstringSortOperations:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, t, expected",
        [
            ("84532", "34852", True),
            ("34521", "23415", True),
            ("12345", "12435", False),
            ("1", "1", True),
            ("1", "2", False),
            ("10", "01", True),
            ("01", "10", False),
            ("4321", "1234", True),
            ("1234", "4321", False),
            ("1122", "1122", True),
            ("2121", "1122", True),
            ("2211", "1212", True),
            ("112", "122", False),
            ("9000", "0009", True),
            ("5230", "0523", True),
            ("5230", "3520", False),
            ("31420", "13042", True),
            ("9876543", "7896543", True),
            ("4023146", "0423146", True),
            ("2033212", "0122233", True),
            ("2033212", "2213320", False),
            ("1322203", "1022233", True),
            ("1322203", "2133220", False),
            ("1010132", "0011123", True),
            ("1010132", "0211031", False),
            ("1221112", "1221112", True),
            ("1221112", "1122211", False),
            ("2222101", "0122221", True),
            ("2222101", "2221012", True),
        ],
    )
    def test_is_transformable(self, s: str, t: str, expected: bool):
        result = run_is_transformable(Solution, s, t)
        assert_is_transformable(result, expected)

    @pytest.mark.parametrize(
        "s, t, expected",
        [
            pytest.param(
                "9876543210" * 10000, "".join(sorted("9876543210" * 10000)), True, id="sort-all"
            ),
            pytest.param(
                "".join(sorted("9876543210" * 10000)), "9876543210" * 10000, False, id="unsort-all"
            ),
            pytest.param("1" * 99999 + "0", "0" + "1" * 99999, True, id="zero-to-front"),
            pytest.param("0" + "1" * 99999, "1" * 99999 + "0", False, id="zero-to-back"),
            pytest.param("7" * 100000, "7" * 100000, True, id="all-same"),
        ],
    )
    def test_is_transformable_near_limits(self, s: str, t: str, expected: bool):
        result = run_is_transformable(Solution, s, t)
        assert_is_transformable(result, expected)
