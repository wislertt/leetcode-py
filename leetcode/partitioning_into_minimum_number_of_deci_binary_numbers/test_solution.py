import pytest

from leetcode_py import logged_test

from .helpers import assert_min_partitions, run_min_partitions
from .solution import Solution


class TestPartitioningIntoMinimumNumberOfDeciBinaryNumbers:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            ("32", 3),
            ("82734", 8),
            ("27346209830709182346", 9),
            ("1", 1),
            ("9", 9),
            ("10", 1),
            ("101101", 1),
            ("1000000000", 1),
            ("1111111", 1),
            ("2", 2),
            ("123456789", 9),
            ("987654321", 9),
            ("555555", 5),
            ("100200300", 3),
            ("4000004", 4),
            ("556", 6),
            ("5642423", 6),
            ("465421316626134", 6),
            ("560544361141044525620540426355", 6),
        ],
    )
    def test_min_partitions(self, n: str, expected: int):
        result = run_min_partitions(Solution, n)
        assert_min_partitions(result, expected)

    @pytest.mark.parametrize(
        "n, expected",
        [
            pytest.param("1" * 100000, 1, id="all-ones"),
            pytest.param("9" * 100000, 9, id="all-nines"),
            pytest.param("1" + "0" * 99999, 1, id="one-then-zeros"),
            pytest.param("1" * 99999 + "8", 8, id="large-digit-last"),
        ],
    )
    def test_min_partitions_near_limits(self, n: str, expected: int):
        result = run_min_partitions(Solution, n)
        assert_min_partitions(result, expected)
