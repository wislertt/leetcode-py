import pytest

from leetcode_py import logged_test

from .helpers import assert_count_collisions, run_count_collisions
from .solution import Solution


class TestCountCollisionsOnARoad:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "directions, expected",
        [
            ("RLRSLL", 5),
            ("LLRR", 0),
            ("S", 0),
            ("L", 0),
            ("R", 0),
            ("RL", 2),
            ("LR", 0),
            ("RS", 1),
            ("SL", 1),
            ("SR", 0),
            ("LS", 0),
            ("SSSS", 0),
            ("RRRR", 0),
            ("LLLL", 0),
            ("RRRL", 4),
            ("RLLL", 4),
            ("RRRS", 3),
            ("SLLL", 3),
            ("LLRSLRR", 2),
            ("RSLRSL", 4),
            ("SLSRLSS", 3),
            ("RRRLRLRLR", 8),
            ("LRSSSRRSSRSS", 4),
            ("LSSLLSSLLSLRLLRR", 8),
        ],
    )
    def test_count_collisions(self, directions: str, expected: int):
        result = run_count_collisions(Solution, directions)
        assert_count_collisions(result, expected)

    @pytest.mark.parametrize(
        "directions, expected",
        [
            pytest.param("R" * 50000 + "L" * 50000, 100000, id="near-limit-0"),
            pytest.param("L" * 50000 + "R" * 50000, 0, id="near-limit-1"),
            pytest.param("S" * 100000, 0, id="near-limit-2"),
            pytest.param("R" * 99999 + "S", 99999, id="near-limit-3"),
            pytest.param("S" + "L" * 99999, 99999, id="near-limit-4"),
            pytest.param("RL" * 50000, 100000, id="near-limit-5"),
        ],
    )
    def test_count_collisions_near_limits(self, directions: str, expected: int):
        result = run_count_collisions(Solution, directions)
        assert_count_collisions(result, expected)
