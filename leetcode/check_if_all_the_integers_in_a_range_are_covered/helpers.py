def run_is_covered(solution_class: type, ranges: list[list[int]], left: int, right: int):
    implementation = solution_class()
    return implementation.is_covered(ranges, left, right)


def assert_is_covered(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
