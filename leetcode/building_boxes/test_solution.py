import pytest

from leetcode_py import logged_test

from .helpers import assert_minimum_boxes, run_minimum_boxes
from .solution import Solution


class TestBuildingBoxes:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (1, 1),
            (2, 2),
            (3, 3),
            (4, 3),
            (5, 4),
            (6, 5),
            (7, 5),
            (10, 6),
            (11, 7),
            (20, 10),
            (21, 11),
            (35, 15),
            (100, 34),
            (1000, 161),
            (123456, 4068),
            (999999999, 1650467),
            (1000000000, 1650467),
            (999800615, 1649836),
            (999800616, 1649836),
            (999800617, 1649837),
        ],
    )
    def test_minimum_boxes(self, n: int, expected: int):
        result = run_minimum_boxes(Solution, n)
        assert_minimum_boxes(result, expected)
