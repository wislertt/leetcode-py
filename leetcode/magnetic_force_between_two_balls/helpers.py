def run_max_distance(solution_class: type, position: list[int], m: int):
    implementation = solution_class()
    return implementation.max_distance(position, m)


def assert_max_distance(result: int, expected: int) -> bool:
    assert result == expected
    return True
