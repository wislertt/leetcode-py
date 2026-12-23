def run_is_escape_possible(
    solution_class: type, blocked: list[list[int]], source: list[int], target: list[int]
):
    implementation = solution_class()
    return implementation.is_escape_possible(blocked, source, target)


def assert_is_escape_possible(result: bool, expected: bool) -> bool:
    assert result == expected
    return True
