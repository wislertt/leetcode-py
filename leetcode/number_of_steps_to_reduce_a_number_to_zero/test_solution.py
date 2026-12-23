import pytest

from leetcode_py import logged_test

from .helpers import assert_number_of_steps, run_number_of_steps
from .solution import Solution


class TestNumberOfStepsToReduceANumberToZero:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "num, expected",
        [
            (14, 6),
            (8, 4),
            (123, 12),
            (0, 0),
            (1, 1),
            (2, 2),
            (3, 3),
            (7, 5),
            (16, 5),
            (100, 9),
            (1023, 19),
            (1024, 11),
            (99999, 26),
            (524287, 37),
            (524288, 20),
            (1000000, 26),
        ],
    )
    def test_number_of_steps(self, num: int, expected: int):
        result = run_number_of_steps(Solution, num)
        assert_number_of_steps(result, expected)
