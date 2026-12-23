import pytest

from leetcode_py import logged_test

from .helpers import assert_num_prime_arrangements, run_num_prime_arrangements
from .solution import Solution


class TestPrimeArrangements:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (5, 12),
            (100, 682289015),
            (1, 1),
            (2, 1),
            (3, 2),
            (4, 4),
            (6, 36),
            (7, 144),
            (8, 576),
            (9, 2880),
            (10, 17280),
            (11, 86400),
            (13, 3628800),
            (20, 344376809),
            (25, 410206413),
            (49, 327193394),
            (50, 451768713),
            (75, 918450925),
            (97, 519081041),
            (99, 75763854),
        ],
    )
    def test_num_prime_arrangements(self, n: int, expected: int):
        result = run_num_prime_arrangements(Solution, n)
        assert_num_prime_arrangements(result, expected)
