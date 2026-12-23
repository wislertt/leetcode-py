import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_swap, run_minimum_swap
from .solution import Solution


class TestMinimumSwapsToMakeStringsEqual:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s1, s2, expected",
        [
            ("xx", "yy", 1),
            ("xy", "yx", 2),
            ("xx", "xy", -1),
            ("x", "x", 0),
            ("y", "y", 0),
            ("x", "y", -1),
            ("xy", "xy", 0),
            ("xxxx", "yyyy", 2),
            ("xxx", "yyy", -1),
            ("xxyy", "yyxx", 2),
            ("xyxy", "yxyx", 2),
            ("xxxxyy", "yyyyxx", 3),
            ("xxyyxyxyxx", "xyyxyxxxyx", 4),
            ("xxxyyy", "yyyxxx", 4),
            ("xxy", "yyx", -1),
            ("xyyy", "xyxx", 1),
            ("yxxyy", "xxyyx", -1),
            ("xyxyyy", "yyxyxy", 2),
        ],
    )
    def test_minimum_swap(self, s1: str, s2: str, expected: int):
        result = run_minimum_swap(Solution, s1, s2)
        assert_minimum_swap(result, expected)

    @pytest.mark.parametrize(
        "s1, s2, expected",
        [
            pytest.param("x" * 1000, "y" * 1000, 500, id="all-differ"),
            pytest.param("xy" * 500, "yx" * 500, 500, id="alternating"),
            pytest.param("x" * 999 + "y", "y" * 999 + "x", 501, id="odd-groups"),
            pytest.param("x" * 1000, "x" * 999 + "y", -1, id="impossible"),
            pytest.param("y" * 1000, "y" * 1000, 0, id="already-equal"),
        ],
    )
    def test_minimum_swap_near_limits(self, s1: str, s2: str, expected: int):
        result = run_minimum_swap(Solution, s1, s2)
        assert_minimum_swap(result, expected)
