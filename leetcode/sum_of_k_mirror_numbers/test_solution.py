import pytest

from leetcode_py import logged_test

from .helpers import assert_k_mirror, run_k_mirror
from .solution import Solution


class TestSumOfKMirrorNumbers:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "k, n, expected",
        [
            (2, 5, 25),
            (3, 7, 499),
            (7, 17, 20379000),
            (2, 1, 1),
            (9, 1, 1),
            (2, 2, 4),
            (4, 3, 6),
            (5, 4, 10),
            (6, 6, 22),
            (8, 9, 158),
            (9, 10, 509),
            (4, 12, 64456),
            (5, 15, 20526195),
            (6, 18, 41849),
            (8, 20, 94182),
            (2, 30, 2609044274),
            (3, 30, 155059889),
            (7, 30, 241030621167),
            (9, 30, 18627530),
        ],
    )
    def test_k_mirror(self, k: int, n: int, expected: int):
        result = run_k_mirror(Solution, k, n)
        assert_k_mirror(result, expected)
