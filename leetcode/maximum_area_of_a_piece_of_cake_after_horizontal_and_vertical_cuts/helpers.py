def run_max_area(
    solution_class: type, h: int, w: int, horizontal_cuts: list[int], vertical_cuts: list[int]
):
    implementation = solution_class()
    return implementation.max_area(h, w, horizontal_cuts, vertical_cuts)


def assert_max_area(result: int, expected: int) -> bool:
    assert result == expected
    return True
