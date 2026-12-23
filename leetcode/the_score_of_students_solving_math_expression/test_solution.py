import pytest

from leetcode_py import logged_test

from .helpers import assert_score_of_students, run_score_of_students
from .solution import Solution


class TestTheScoreOfStudentsSolvingMathExpression:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, answers, expected",
        [
            ("7+3*1*2", [20, 13, 42], 7),
            ("3+5*2", [13, 0, 10, 13, 13, 16, 16], 19),
            ("6+0*1", [12, 9, 6, 4, 8, 6], 10),
            ("0+0", [0], 5),
            ("0*0", [1], 0),
            ("9+9", [18, 81, 0], 5),
            ("9*9", [81, 81, 18], 10),
            ("1+2*3+4", [11, 13, 15, 21, 11, 0], 16),
            ("2+3*4", [14, 20, 14, 20, 9], 14),
            ("1*1*1*1", [1, 1, 0, 2], 10),
            ("5+2*0+3", [8, 0, 3, 5, 21, 1000], 9),
            ("9*9*9*0+1", [1, 0, 729, 730, 1000], 7),
            ("0*9*9*9*9+2", [2, 0, 1000, 11], 7),
            ("8*9+9*9*9+9", [810, 1000, 0, 729], 5),
            ("3*2+3*9", [87, 33, 628, 81, 135], 11),
            ("5+5*5*3*9+1+4*6", [710, 729, 709, 44, 705], 11),
            ("3*0+5+2+8", [29, 15, 731, 45, 25], 11),
            ("4+6*5+2+6", [42, 130, 52, 882, 76], 11),
            ("0+6+5+3+8", [22, 652], 5),
        ],
    )
    def test_score_of_students(self, s: str, answers: list[int], expected: int):
        result = run_score_of_students(Solution, s, answers)
        assert_score_of_students(result, expected)

    @pytest.mark.parametrize(
        "s, answers, expected",
        [
            ("1+1+1+1+1+1+1+1+1+1+1+1+1+1+1+1", [16] * 10000, 50000),
            ("2*3+2*3+2*3+2*3+2*3+2*3+2*3+2*3", list(range(1001)) * 9, 2889),
            ("9*9*9*9*9*9*9*9*0+9*9*9+1+1*1*1", [731] * 5000 + [0] * 5000, 25000),
        ],
    )
    def test_score_of_students_near_limits(self, s: str, answers: list[int], expected: int):
        result = run_score_of_students(Solution, s, answers)
        assert_score_of_students(result, expected)
