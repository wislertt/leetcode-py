import pytest

from leetcode_py import logged_test

from .helpers import assert_nth_person_gets_nth_seat, run_nth_person_gets_nth_seat
from .solution import Solution


class TestAirplaneSeatAssignmentProbability:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (1, 1.0),
            (2, 0.5),
            (3, 0.5),
            (4, 0.5),
            (5, 0.5),
            (6, 0.5),
            (7, 0.5),
            (10, 0.5),
            (50, 0.5),
            (100, 0.5),
            (1000, 0.5),
            (99999, 0.5),
            (100000, 0.5),
        ],
    )
    def test_nth_person_gets_nth_seat(self, n: int, expected: float):
        result = run_nth_person_gets_nth_seat(Solution, n)
        assert_nth_person_gets_nth_seat(result, expected)
