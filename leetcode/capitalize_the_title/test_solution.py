import pytest

from leetcode_py import logged_test

from .helpers import assert_capitalize_title, run_capitalize_title
from .solution import Solution


class TestCapitalizeTheTitle:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "title, expected",
        [
            ("capiTalIze tHe titLe", "Capitalize The Title"),
            ("First leTTeR of EACH Word", "First Letter of Each Word"),
            ("i lOve leetcode", "i Love Leetcode"),
            ("a", "a"),
            ("A", "a"),
            ("OF", "of"),
            ("tHE", "The"),
            ("WORD", "Word"),
            ("a B c D", "a b c d"),
            ("AB cd Ef gH", "ab cd ef gh"),
            ("Hello World", "Hello World"),
            ("tO bE oR nOt To Be", "to be or Not to be"),
            ("aaa AAA aAa AaA", "Aaa Aaa Aaa Aaa"),
            ("The Quick Brown Fox", "The Quick Brown Fox"),
            ("bYXZ Za YbZba Y", "Byxz za Ybzba y"),
            ("YZ bca XYY", "yz Bca Xyy"),
            ("aZ cY a XZ XYc X", "az cy a xz Xyc x"),
        ],
    )
    def test_capitalize_title(self, title: str, expected: str):
        result = run_capitalize_title(Solution, title)
        assert_capitalize_title(result, expected)

    @pytest.mark.parametrize(
        "title, expected",
        [
            pytest.param("Z" * 100, "Z" + "z" * 99, id="one-long-word"),
            pytest.param(" ".join(["A"] * 50), " ".join(["a"] * 50), id="fifty-short-words"),
            pytest.param(" ".join(["aBc"] * 25), " ".join(["Abc"] * 25), id="many-long-words"),
        ],
    )
    def test_capitalize_title_near_limits(self, title: str, expected: str):
        result = run_capitalize_title(Solution, title)
        assert_capitalize_title(result, expected)
