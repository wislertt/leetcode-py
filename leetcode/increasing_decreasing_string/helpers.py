def run_sort_string(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.sort_string(s)


def assert_sort_string(result: str, expected: str) -> bool:
    assert result == expected
    return True
