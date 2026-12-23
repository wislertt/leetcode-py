def run_min_wasted_space(solution_class: type, packages: list[int], boxes: list[list[int]]):
    implementation = solution_class()
    return implementation.min_wasted_space(packages, boxes)


def assert_min_wasted_space(result: int, expected: int) -> bool:
    assert result == expected
    return True
