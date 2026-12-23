import pytest

from leetcode_py import logged_test

from .helpers import assert_is_decomposable, run_is_decomposable
from .solution import Solution


class TestCheckIfStringIsDecomposableIntoValueEqualSubstrings:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "s, expected",
        [
            ("000111000", False),
            ("00011111222", True),
            ("011100022233", False),
            ("1", False),
            ("11", True),
            ("12", False),
            ("111", False),
            ("1111", False),
            ("11111", True),
            ("11111111", True),
            ("1111111111", False),
            ("00111", True),
            ("11100", True),
            ("0011", False),
            ("11122333", True),
            ("22233344", True),
            ("2223334", False),
            ("99999999999999", True),
            ("000111222333", False),
            ("5555566", False),
        ],
    )
    def test_is_decomposable(self, s: str, expected: bool):
        result = run_is_decomposable(Solution, s)
        assert_is_decomposable(result, expected)

    @pytest.mark.parametrize(
        "s, expected",
        [
            pytest.param("7" * 998, True, id="all-same-998"),
            pytest.param("7" * 999, False, id="all-same-999"),
            pytest.param("7" * 1000, False, id="all-same-1000"),
            pytest.param("111222" * 166 + "33", True, id="pair-at-end-998"),
            pytest.param("00" + "111222" * 166, True, id="pair-at-start-998"),
            pytest.param("12" * 500, False, id="alternating-1000"),
        ],
    )
    def test_is_decomposable_near_limits(self, s: str, expected: bool):
        result = run_is_decomposable(Solution, s)
        assert_is_decomposable(result, expected)
