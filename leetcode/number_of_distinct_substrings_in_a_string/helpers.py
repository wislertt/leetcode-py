def run_count_distinct(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.count_distinct(s)


def assert_count_distinct(result: int, expected: int) -> bool:
    assert result == expected
    return True
