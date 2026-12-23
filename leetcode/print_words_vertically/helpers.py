def run_print_vertically(solution_class: type, s: str):
    implementation = solution_class()
    return implementation.print_vertically(s)


def assert_print_vertically(result: list[str], expected: list[str]) -> bool:
    assert result == expected
    return True
