def run_restore_string(solution_class: type, s: str, indices: list[int]):
    implementation = solution_class()
    return implementation.restore_string(s, indices)


def assert_restore_string(result: str, expected: str) -> bool:
    assert result == expected
    return True
