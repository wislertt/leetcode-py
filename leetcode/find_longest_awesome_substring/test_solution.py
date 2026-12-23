import pytest

from leetcode_py import logged_test

from .helpers import assert_longest_awesome, run_longest_awesome
from .solution import Solution


class TestFindLongestAwesomeSubstring:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("3242415", 5),
            ("12345678", 1),
            ("213123", 6),
            ("0", 1),
            ("00", 2),
            ("01", 1),
            ("010", 3),
            ("0123456789", 1),
            ("01234567890123456789", 20),
            ("000111", 5),
            ("1122334455", 10),
            ("9876543219", 1),
            ("5012345678905", 1),
            ("123412", 1),
            ("101000110000001", 15),
            ("1210001020121222112020000", 25),
            ("2013310321132102201021210010103201310000", 40),
            ("287083942951923823194013495660412896610187308143792627722387", 41),
        ],
    )
    def test_longest_awesome(self, s: str, expected: int):
        result = run_longest_awesome(Solution, s)
        assert_longest_awesome(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("7" * 100_000, 100000, id="all-same"),
            pytest.param("0123456789" * 10_000, 100000, id="all-digits-even"),
            pytest.param("1" * 50_000 + "2" * 49_999, 99999, id="two-blocks"),
        ],
    )
    def test_longest_awesome_near_limits(self, s: str, expected: int):
        result = run_longest_awesome(Solution, s)
        assert_longest_awesome(result, expected)
