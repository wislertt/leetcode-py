import pytest

from leetcode_py import logged_test

from .helpers import assert_print_in_order, run_print_in_order
from .solution import Foo


class TestPrintInOrder:
    @logged_test
    @pytest.mark.parametrize(
        "nums, start_gap, print_delay, expected",
        [
            ([1, 2, 3], 0.0, 0.0, "firstsecondthird"),
            ([1, 3, 2], 0.0, 0.0, "firstsecondthird"),
            ([2, 1, 3], 0.0, 0.0, "firstsecondthird"),
            ([2, 3, 1], 0.0, 0.0, "firstsecondthird"),
            ([3, 1, 2], 0.0, 0.0, "firstsecondthird"),
            ([3, 2, 1], 0.0, 0.0, "firstsecondthird"),
            ([1, 2, 3], 0.02, 0.0, "firstsecondthird"),
            ([1, 3, 2], 0.02, 0.0, "firstsecondthird"),
            ([2, 1, 3], 0.02, 0.0, "firstsecondthird"),
            ([2, 3, 1], 0.02, 0.0, "firstsecondthird"),
            ([3, 1, 2], 0.02, 0.0, "firstsecondthird"),
            ([3, 2, 1], 0.02, 0.0, "firstsecondthird"),
            ([1, 2, 3], 0.0, 0.02, "firstsecondthird"),
            ([1, 3, 2], 0.0, 0.02, "firstsecondthird"),
            ([2, 1, 3], 0.0, 0.02, "firstsecondthird"),
            ([2, 3, 1], 0.0, 0.02, "firstsecondthird"),
            ([3, 1, 2], 0.0, 0.02, "firstsecondthird"),
            ([3, 2, 1], 0.0, 0.02, "firstsecondthird"),
        ],
    )
    def test_print_in_order(
        self, nums: list[int], start_gap: float, print_delay: float, expected: str
    ):
        result = run_print_in_order(Foo, nums, start_gap, print_delay)
        assert_print_in_order(result, expected)
