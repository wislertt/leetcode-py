import pytest

from leetcode_py import logged_test

from .helpers import assert_evaluate, run_evaluate
from .solution import Solution


class TestEvaluateTheBracketPairsOfAString:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, knowledge, expected",
        [
            ("(name)is(age)yearsold", [["name", "bob"], ["age", "two"]], "bobistwoyearsold"),
            ("hi(name)", [["a", "b"]], "hi?"),
            ("(a)(a)(a)aaa", [["a", "yes"]], "yesyesyesaaa"),
            ("a", [], "a"),
            ("(a)", [], "?"),
            ("(a)", [["a", "b"]], "b"),
            ("abcdef", [["abc", "x"]], "abcdef"),
            ("(x)(y)(z)", [["y", "middle"]], "?middle?"),
            ("(ab)(a)(b)", [["a", "one"], ["b", "two"], ["ab", "three"]], "threeonetwo"),
            ("start(key)", [["key", "end"]], "startend"),
            ("(abcdefghij)", [["abcdefghij", "jihgfedcba"]], "jihgfedcba"),
            ("(a)b(b)a", [["a", "b"], ["b", "a"]], "bbaa"),
            ("(longerkeythanten)x", [["a", "b"]], "?x"),
            ("y(e)yxy(e)(b)", [["a", "stu"]], "y?yxy??"),
            ("y(e)(b)x(a)(a)(b)", [["cd", "qr"], ["a", "stu"]], "y??xstustu?"),
            ("(a)(cd)(e)", [["a", "qr"], ["e", "p"], ["b", "p"]], "qr?p"),
            ("(e)(e)(a)(a)(cd)", [["cd", "stu"]], "????stu"),
        ],
    )
    def test_evaluate(self, s: str, knowledge: list[list[str]], expected: str):
        result = run_evaluate(Solution, s, knowledge)
        assert_evaluate(result, expected)

    @pytest.mark.parametrize(
        "s, knowledge, expected",
        [
            pytest.param("a" * 100000, [], "a" * 100000, id="plain-text"),
            pytest.param(
                "(a)" * 33333, [["a", "abcdefghij"]], "abcdefghij" * 33333, id="many-pairs"
            ),
            pytest.param("(" + "z" * 99998 + ")", [], "?", id="one-long-key"),
            pytest.param(
                "(a)(b)(zz)" * 10000,
                [
                    [str(i).translate(str.maketrans("0123456789", "abcdefghij")), "v"]
                    for i in range(100000)
                ],
                "vv?" * 10000,
                id="max-knowledge",
            ),
        ],
    )
    def test_evaluate_near_limits(self, s: str, knowledge: list[list[str]], expected: str):
        result = run_evaluate(Solution, s, knowledge)
        assert_evaluate(result, expected)
