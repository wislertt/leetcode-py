import pytest

from leetcode_py import logged_test

from .helpers import assert_max_font, run_max_font
from .solution import Solution


class TestMaximumFontToFitASentenceInAScreen:
    def setup_method(self):
        self.solution = Solution()

    @logged_test
    @pytest.mark.parametrize(
        "text, w, h, fonts, extra_widths, extra_height, expected",
        [
            ("helloworld", 80, 20, [6, 8, 10, 12, 14, 16, 18, 24, 36], {"w": 1}, 0, 6),
            ("leetcode", 1000, 50, [1, 2, 4], {}, 0, 4),
            ("easyquestion", 100, 100, [10, 15, 20, 25], {}, 0, -1),
            ("a", 1, 1, [1], {}, 0, 1),
            ("a", 1, 1, [2], {}, 0, -1),
            ("abc", 30, 10, [10], {}, 0, 10),
            ("abc", 29, 10, [10], {}, 0, -1),
            ("abc", 100, 9, [8, 9, 10, 11], {}, 0, 9),
            ("abc", 100, 12, [8, 9, 10, 11], {}, 3, 9),
            ("zzzz", 100, 100, [5, 10, 15, 20, 25, 30], {"z": 5}, 0, 20),
            ("mimi", 60, 40, [4, 8, 12, 16], {"m": 6}, 0, 12),
            ("ceda", 347, 32, [5, 23, 24, 46, 48], {"d": 5, "b": 6}, 4, 24),
            ("ddcadc", 353, 46, [11, 44, 58], {"d": 5, "c": 5}, 4, 11),
            ("dadbbccaea", 196, 52, [3, 15, 19, 24, 33, 41, 49, 51], {"c": 6, "b": 2}, 4, 15),
            ("daebaeda", 98, 34, [20, 38, 50, 53], {"b": 2, "c": 1}, 4, -1),
            ("addedb", 224, 43, [20, 25, 26, 32, 45, 46, 55], {"d": 4, "c": 4}, 4, 32),
            ("adcce", 268, 43, [8, 20, 30, 44, 46, 53], {"b": 6, "c": 1}, 3, 30),
            ("ceceb", 115, 21, [2, 5, 14, 22, 23, 37, 41, 43], {"e": 4, "a": 5}, 3, 14),
        ],
    )
    def test_max_font(
        self,
        text: str,
        w: int,
        h: int,
        fonts: list[int],
        extra_widths: dict[str, int],
        extra_height: int,
        expected: int,
    ):
        result = run_max_font(Solution, text, w, h, fonts, extra_widths, extra_height)
        assert_max_font(result, expected)

    @pytest.mark.parametrize(
        "text, w, h, fonts, extra_widths, extra_height, expected",
        [
            pytest.param(
                *("a" * 50000, 10**7, 10**4, list(range(1, 100001)), {}, 0, 200), id="widest-text"
            ),
            pytest.param(
                *("a", 10**7, 10**4, list(range(1, 100001)), {}, 0, 10**4), id="height-bound"
            ),
            pytest.param(
                *("z" * 50000, 1, 1, list(range(1, 100001)), {}, 0, -1), id="nothing-fits"
            ),
        ],
    )
    def test_max_font_near_limits(
        self,
        text: str,
        w: int,
        h: int,
        fonts: list[int],
        extra_widths: dict[str, int],
        extra_height: int,
        expected: int,
    ):
        result = run_max_font(Solution, text, w, h, fonts, extra_widths, extra_height)
        assert_max_font(result, expected)
