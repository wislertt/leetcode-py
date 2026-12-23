import pytest

from leetcode_py import logged_test

from .helpers import assert_mem_leak, run_mem_leak
from .solution import Solution


class TestIncrementalMemoryLeak:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "memory1, memory2, expected",
        [
            (2, 2, [3, 1, 0]),
            (8, 11, [6, 0, 4]),
            (0, 0, [1, 0, 0]),
            (1, 0, [2, 0, 0]),
            (0, 1, [2, 0, 0]),
            (1, 1, [2, 0, 1]),
            (3, 3, [3, 2, 1]),
            (10, 0, [5, 0, 0]),
            (0, 10, [5, 0, 0]),
            (7, 8, [5, 1, 4]),
            (100, 1, [14, 9, 1]),
            (50, 50, [14, 1, 8]),
            (1000, 999, [63, 7, 39]),
            (123456, 654321, [1247, 552, 344]),
            (2147483647, 0, [65536, 32767, 0]),
            (0, 2147483647, [65536, 0, 32767]),
            (2147483647, 2147483647, [92681, 88047, 41707]),
            (2147483647, 2147483646, [92681, 41706, 88047]),
        ],
    )
    def test_mem_leak(self, memory1: int, memory2: int, expected: list[int]):
        result = run_mem_leak(Solution, memory1, memory2)
        assert_mem_leak(result, expected)
