import pytest

from leetcode_py import logged_test

from .helpers import assert_max_average_ratio, run_max_average_ratio
from .solution import Solution


class TestMaximumAveragePassRatio:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "classes, extra_students, expected",
        [
            ([[1, 2], [3, 5], [2, 2]], 2, 0.78333),
            ([[2, 4], [3, 9], [4, 5], [2, 10]], 4, 0.53485),
            ([[1, 1]], 1, 1.0),
            ([[1, 2]], 1, 0.666667),
            ([[1, 100000]], 1, 2e-05),
            ([[2, 2], [5, 5]], 3, 1.0),
            ([[1, 5], [1, 5]], 3, 0.380952),
            ([[50, 100], [1, 3]], 2, 0.55),
            ([[1, 10], [9, 10]], 10, 0.725),
            ([[5, 10], [1, 2], [50, 100]], 6, 0.638889),
            ([[6, 13], [15, 30], [11, 12], [5, 5], [25, 25]], 16, 0.839286),
            ([[20, 22], [7, 21], [17, 25], [1, 22], [6, 19]], 10, 0.522364),
            ([[1, 12], [3, 23], [22, 30], [19, 26], [11, 23], [4, 4]], 9, 0.593903),
            ([[14, 25], [17, 26]], 14, 0.693074),
            ([[2, 2], [4, 29], [6, 6], [18, 27]], 10, 0.75641),
        ],
    )
    def test_max_average_ratio(
        self, classes: list[list[int]], extra_students: int, expected: float
    ):
        result = run_max_average_ratio(Solution, classes, extra_students)
        assert_max_average_ratio(result, expected)

    @pytest.mark.parametrize(
        "classes, extra_students, expected",
        [
            ([[1, 1]] * 100000, 100000, 1.0),
            ([[1, 2]] * 100000, 100000, 2 / 3),
            ([[1, 100000]], 100000, 100001 / 200000),
            ([[100000, 100000]] * 99999 + [[1, 2]], 1, (99999 + 2 / 3) / 100000),
        ],
    )
    def test_max_average_ratio_near_limits(
        self, classes: list[list[int]], extra_students: int, expected: float
    ):
        result = run_max_average_ratio(Solution, classes, extra_students)
        assert_max_average_ratio(result, expected)
