import pytest

from leetcode_py import logged_test

from .helpers import assert_exp_tree, run_exp_tree
from .solution import Solution


class TestBuildBinaryExpressionTreeFromInfixExpression:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected_list",
        [
            ("3*4-2*5", ["-", "*", "*", "3", "4", "2", "5"]),
            (
                "2-3/(5*2)+1",
                ["+", "-", "1", "2", "/", None, None, None, None, "3", "*", None, None, "5", "2"],
            ),
            ("1+2+3+4+5", ["+", "+", "5", "+", "4", None, None, "+", "3", None, None, "1", "2"]),
            ("7", ["7"]),
            ("((4))", ["4"]),
            ("1+2*3", ["+", "1", "*", None, None, "2", "3"]),
            ("(1+2)*3", ["*", "+", "3", "1", "2"]),
            ("8-3-2", ["-", "-", "2", "8", "3"]),
            ("8/4/2", ["/", "/", "2", "8", "4"]),
            ("8-(3-2)", ["-", "8", "-", None, None, "3", "2"]),
            ("8/(4/2)", ["/", "8", "/", None, None, "4", "2"]),
            ("0*(9+9)", ["*", "0", "+", None, None, "9", "9"]),
            ("(1+2)*(3-4)/5", ["/", "*", "5", "+", "-", None, None, "1", "2", "3", "4"]),
            ("2*3+4*5-6/2", ["-", "+", "/", "*", "*", "6", "2", "2", "3", "4", "5"]),
            (
                "((2+3)*(4-1))/((7-2)*(1+1))",
                ["/", "*", "*", "+", "-", "-", "+", "2", "3", "4", "1", "7", "2", "1", "1"],
            ),
            (
                "9-8+7*6/5-(4+3*(2-1))",
                [
                    "-",
                    "+",
                    "+",
                    "-",
                    "/",
                    "4",
                    "*",
                    "9",
                    "8",
                    "*",
                    "5",
                    None,
                    None,
                    "3",
                    "-",
                    None,
                    None,
                    None,
                    None,
                    "7",
                    "6",
                    None,
                    None,
                    None,
                    None,
                    "2",
                    "1",
                ],
            ),
            (
                "7*2*(4*6)*(9+6)-2+5",
                [
                    "+",
                    "-",
                    "5",
                    "*",
                    "2",
                    None,
                    None,
                    "*",
                    "+",
                    None,
                    None,
                    "*",
                    "*",
                    "9",
                    "6",
                    "7",
                    "2",
                    "4",
                    "6",
                ],
            ),
            ("3+2", ["+", "3", "2"]),
            (
                "((3*9)-9-9-3)",
                ["-", "-", "3", "-", "9", None, None, "*", "9", None, None, "3", "9"],
            ),
            (
                "7-1+1*(2-4)",
                ["+", "-", "*", "7", "1", "1", "-", None, None, None, None, None, None, "2", "4"],
            ),
            ("3*(3+1)+8", ["+", "*", "8", "3", "+", None, None, None, None, "3", "1"]),
        ],
    )
    def test_exp_tree(self, s: str, expected_list: list[str | None]):
        result = run_exp_tree(Solution, s)
        assert_exp_tree(result, expected_list)

    @pytest.mark.parametrize(
        "s, expected_list",
        [
            ("1+" * 49 + "1", ["+", "+", "1"] + ["+", "1", None, None] * 47 + ["1", "1"]),
            ("9*" * 49 + "9", ["*", "*", "9"] + ["*", "9", None, None] * 47 + ["9", "9"]),
            (
                "1-(" * 24 + "1-1" + ")" * 24,
                ["-", "1", "-"] + [None, None, "1", "-"] * 23 + [None, None, "1", "1"],
            ),
            ("(" * 49 + "5" + ")" * 49, ["5"]),
        ],
    )
    def test_exp_tree_near_limits(self, s: str, expected_list: list[str | None]):
        result = run_exp_tree(Solution, s)
        assert_exp_tree(result, expected_list)
