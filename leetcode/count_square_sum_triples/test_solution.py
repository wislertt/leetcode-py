import pytest

from leetcode_py import logged_test

from .helpers import assert_count_triples, run_count_triples
from .solution import Solution


class TestCountSquareSumTriples:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (5, 2),
            (10, 4),
            (1, 0),
            (2, 0),
            (4, 0),
            (9, 2),
            (12, 4),
            (13, 6),
            (15, 8),
            (17, 10),
            (25, 16),
            (50, 40),
            (100, 104),
            (249, 324),
            (250, 330),
        ],
    )
    def test_count_triples(self, n: int, expected: int):
        result = run_count_triples(Solution, n)
        assert_count_triples(result, expected)
