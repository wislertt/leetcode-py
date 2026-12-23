import pytest

from leetcode_py import logged_test

from .helpers import assert_check_ones_segment, run_check_ones_segment
from .solution import Solution


class TestCheckIfBinaryStringHasAtMostOneSegmentOfOnes:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("1001", False),
            ("110", True),
            ("1", True),
            ("10", True),
            ("11", True),
            ("101", False),
            ("100", True),
            ("111111", True),
            ("100000", True),
            ("1101", False),
            ("101010", False),
            ("1000001", False),
            ("1110111", False),
            ("1111100000", True),
            ("1100110011", False),
            ("10000000001", False),
        ],
    )
    def test_check_ones_segment(self, s: str, expected: bool):
        result = run_check_ones_segment(Solution, s)
        assert_check_ones_segment(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("1" * 100, True, id="all-ones"),
            pytest.param("1" + "0" * 99, True, id="single-leading-one"),
            pytest.param("1" * 50 + "0" * 50, True, id="half-and-half"),
            pytest.param("1" + "0" * 98 + "1", False, id="ones-at-both-ends"),
            pytest.param("10" * 50, False, id="alternating"),
            pytest.param("1" * 98 + "01", False, id="late-second-segment"),
        ],
    )
    def test_check_ones_segment_near_limits(self, s: str, expected: bool):
        result = run_check_ones_segment(Solution, s)
        assert_check_ones_segment(result, expected)
