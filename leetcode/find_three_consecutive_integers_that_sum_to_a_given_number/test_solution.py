import pytest

from leetcode_py import logged_test

from .helpers import assert_sum_of_three, run_sum_of_three
from .solution import Solution


class TestFindThreeConsecutiveIntegersThatSumToAGivenNumber:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "num, expected",
        [
            (33, [10, 11, 12]),
            (4, []),
            (0, [-1, 0, 1]),
            (1, []),
            (2, []),
            (3, [0, 1, 2]),
            (5, []),
            (6, [1, 2, 3]),
            (7, []),
            (99, [32, 33, 34]),
            (100, []),
            (3000, [999, 1000, 1001]),
            (1000000000000000, []),
            (999999999999999, [333333333333332, 333333333333333, 333333333333334]),
            (999999999999998, []),
            (999999999999996, [333333333333331, 333333333333332, 333333333333333]),
        ],
    )
    def test_sum_of_three(self, num: int, expected: list[int]):
        result = run_sum_of_three(Solution, num)
        assert_sum_of_three(result, expected)
