def run_count_collisions(solution_class: type, directions: str):
    implementation = solution_class()
    return implementation.count_collisions(directions)


def assert_count_collisions(result: int, expected: int) -> bool:
    assert result == expected
    return True
