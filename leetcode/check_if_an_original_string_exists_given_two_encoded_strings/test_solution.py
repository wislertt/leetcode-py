import pytest

from leetcode_py import logged_test

from .helpers import assert_possibly_equals, run_possibly_equals
from .solution import Solution


class TestCheckIfAnOriginalStringExistsGivenTwoEncodedStrings:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s1, s2, expected",
        [
            ("internationalization", "i18n", True),
            ("l123e", "44", True),
            ("a5b", "c5b", False),
            ("a", "a", True),
            ("a", "b", False),
            ("a", "1", True),
            ("a", "2", False),
            ("ab", "2", True),
            ("abc", "a1c", True),
            ("abc", "a1d", False),
            ("12", "12", True),
            ("112s", "g841", True),
            ("ab", "a2", False),
            (
                "98u8v8v8v89u888u998v88u98v88u9v99u989v8u",
                "9v898u98v888v89v998u98v9v888u9v899v998u9",
                False,
            ),
            (
                "999a999a999a999a999a999a999a999a999a999a",
                "999b999b999b999b999b999b999b999b999b999b",
                False,
            ),
            (
                "abababababababababababababababababababab",
                "abababababababababababababababababababab",
                True,
            ),
            (
                "abababababababababababababababababababab",
                "babababababababababababababababababababa",
                False,
            ),
            ("999z", "499a499z", True),
            (
                "999a999a999a999a999a999a999a999a999a999a",
                "a999a999a999a999a999a999a999a999a999a999",
                True,
            ),
        ],
    )
    def test_possibly_equals(self, s1: str, s2: str, expected: bool):
        result = run_possibly_equals(Solution, s1, s2)
        assert_possibly_equals(result, expected)
