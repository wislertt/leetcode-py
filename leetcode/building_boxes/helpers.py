def run_minimum_boxes(solution_class: type, n: int):
    implementation = solution_class()
    return implementation.minimum_boxes(n)


def assert_minimum_boxes(result: int, expected: int) -> bool:
    assert result == expected
    return True
