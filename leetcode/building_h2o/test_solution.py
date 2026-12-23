import pytest

from leetcode_py import logged_test

from .helpers import assert_h2o, run_h2o
from .solution import H2O


class TestBuildingH2O:
    @logged_test
    @pytest.mark.parametrize(
        "water, expected",
        [
            ("HOH", "HHO"),
            ("OOHHHH", "HHOHHO"),
            ("HHO", "HHO"),
            ("OHH", "HHO"),
            ("HHHHOO", "HHOHHO"),
            ("HOHOHH", "HHOHHO"),
            ("OHHHHO", "HHOHHO"),
            ("OOOHHHHHH", "HHOHHOHHO"),
            ("HHHHHHOOO", "HHOHHOHHO"),
            ("HOHHOHHOH", "HHOHHOHHO"),
            ("HHHHOHOOHHOH", "HHOHHOHHOHHO"),
            ("HHHHHHOHHOHHOHOOHOHOH", "HHOHHOHHOHHOHHOHHOHHO"),
            ("HOOHHOHHHOHHHHHHHOHOOHHOHHHOHOHHOOHH", "HHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHO"),
            (
                "OOOOOOOOOOOOOOOOOOOOHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHH",
                "HHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHO",
            ),
            (
                "HHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHOOOOOOOOOOOOOOOOOOOO",
                "HHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHO",
            ),
            (
                "OHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHH",
                "HHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHOHHO",
            ),
        ],
    )
    def test_h2o(self, water: str, expected: str):
        result = run_h2o(H2O, water)
        assert_h2o(result, expected)
