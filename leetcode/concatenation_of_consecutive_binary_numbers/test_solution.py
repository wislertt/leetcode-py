import pytest

from leetcode_py import logged_test

from .helpers import assert_concatenated_binary, run_concatenated_binary
from .solution import Solution


class TestConcatenationOfConsecutiveBinaryNumbers:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "n, expected",
        [
            (1, 1),
            (3, 27),
            (12, 505379714),
            (2, 6),
            (4, 220),
            (5, 1765),
            (7, 113015),
            (8, 1808248),
            (15, 35297621),
            (16, 129523881),
            (17, 144764181),
            (31, 144699479),
            (32, 260766625),
            (42, 727837408),
            (100, 310828084),
            (1023, 396016205),
            (1024, 41183187),
            (65535, 183542430),
            (65536, 273282097),
            (99999, 880407397),
            (100000, 757631812),
        ],
    )
    def test_concatenated_binary(self, n: int, expected: int):
        result = run_concatenated_binary(Solution, n)
        assert_concatenated_binary(result, expected)
