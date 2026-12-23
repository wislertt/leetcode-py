from bisect import bisect_left
from collections import Counter


class FontInfo:
    # Test-harness API: a character is as wide as the font size plus its extra width
    def __init__(self, extra_widths: dict[str, int], extra_height: int) -> None:
        self.extra_widths = extra_widths
        self.extra_height = extra_height

    def get_width(self, font_size: int, ch: str) -> int:
        return font_size + self.extra_widths.get(ch, 0)

    def get_height(self, font_size: int) -> int:
        return font_size + self.extra_height


class Solution:
    # Time: O(n + log m) for n = len(text), m = len(fonts), with at most 26 distinct letters
    # Space: O(1)
    def max_font(self, text: str, w: int, h: int, fonts: list[int], font_info: FontInfo) -> int:
        counts = Counter(text)

        def too_big(size: int) -> bool:
            if font_info.get_height(size) > h:
                return True
            return sum(font_info.get_width(size, ch) * count for ch, count in counts.items()) > w

        fitting = bisect_left(fonts, True, key=too_big)
        return fonts[fitting - 1] if fitting else -1
