def run_count_good_rectangles(solution_class: type, rectangles: list[list[int]]):
    implementation = solution_class()
    return implementation.count_good_rectangles(rectangles)


def assert_count_good_rectangles(result: int, expected: int) -> bool:
    assert result == expected
    return True
