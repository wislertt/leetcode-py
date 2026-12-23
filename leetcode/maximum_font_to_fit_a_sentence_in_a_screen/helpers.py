from .solution import FontInfo


def run_max_font(
    solution_class: type,
    text: str,
    w: int,
    h: int,
    fonts: list[int],
    extra_widths: dict[str, int],
    extra_height: int,
):
    font_info = FontInfo(extra_widths, extra_height)
    return solution_class().max_font(text, w, h, fonts, font_info)


def assert_max_font(result: int, expected: int) -> bool:
    assert result == expected
    return True
