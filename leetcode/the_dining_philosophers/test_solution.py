import pytest

from leetcode_py import logged_test

from .helpers import assert_dining_philosophers, run_dining_philosophers
from .solution import DiningPhilosophers


class TestTheDiningPhilosophers:
    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (1, 25),
            (2, 50),
            (3, 75),
            (4, 100),
            (5, 125),
            (7, 175),
            (10, 250),
            (15, 375),
            (20, 500),
            (30, 750),
            (45, 1125),
            (60, 1500),
        ],
    )
    def test_wants_to_eat(self, n: int, expected: int):
        result = run_dining_philosophers(DiningPhilosophers, n)
        assert_dining_philosophers(result, expected)
